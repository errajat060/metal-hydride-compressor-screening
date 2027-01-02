"""How much hydrogen per hour does the two-stage compressor deliver?

The screening in model.py knows only the equilibrium. At the highest pressure, nothing flows any more. Here both beds follow
their temperature, filling and pressure over time while hot and cold water are swapped. Three check valves do the rest.
Bed 1 is TiFe and bed 2 is MmNi5. All values are in python/cycle_parameters.csv.
Run: python python/cycle.py
"""

import csv
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent.parent
with open(HERE / "python" / "cycle_parameters.csv", encoding="utf-8") as f:
    P = {r["name"]: float(r["value"]) for r in csv.DictReader(f)}
R, M, B = 8.314462, 2.01588e-3, 15.84e-6  # J/mol/K, kg/mol, m3/mol as in model.py
PLAIN, GRAPHITE = 2.4, 19.0  # W/(m K)
MINUTES = (5, 10, 15, 20, 30, 45, 60)  # until hot and cold water are swapped
PRESSURES = (50, 60, 70, 80, 90, 100, 110, 120)  # bar at the outlet


def bed(T, x, p, dH, dS, a):
    """Change of the filled share per second: above 0 the alloy takes up hydrogen."""
    ln_f = np.log(p) + B * p * 1e5 / (R * T)  # real gas
    ln_d = -dH / (R * T) + dS / R
    up = (
        a["Ca"] * np.exp(-a["Ea"] / (R * T)) * max(ln_f - ln_d - a["hyst"], 0) * (1 - x)
    )
    down = a["Cd"] * np.exp(-a["Ed"] / (R * T)) * min(np.exp(ln_f - ln_d) - 1, 0) * x
    return up + down


def water(t, a, first):
    """Water temperature. Bed 1 starts cold and bed 2 starts hot. Every swap is a ramp."""
    k, s = divmod(t, a["half"])
    now = first if k % 2 == 0 else 1 - first
    share = now if k == 0 else 1 - now + (2 * now - 1) * min(s / a["ramp"], 1)
    return a["cold"] + (a["hot"] - a["cold"]) * share


def simulate(cycles, **changes):
    """Run full cycles and return the last one: hydrogen, heat and the curves."""
    a = P | changes
    volume = a["area"] * a["thickness"]
    alloy, gas_volume = volume * a["density"], volume * a["pores"]
    resistance = (1 / a["transfer"] + a["thickness"] / (3 * a["conduction"])) / a[
        "area"
    ]
    data = ((a["dH1"], a["dS1"], 0), (a["dH2"], a["dS2"], 1))

    def pressure(gas, T):
        rho = gas / gas_volume
        return rho * R * T / (M - B * rho) / 1e5

    def rates(t, y):
        T, x, p = y[0:2], y[2:4], [pressure(y[4], y[0]), pressure(y[5], y[1])]
        flow = [
            a["opening"] * max(q, 0)
            for q in (a["supply"] - p[0], p[0] - p[1], p[1] - a["outlet"])
        ]
        out = np.zeros(9)
        for i, (dH, dS, first) in enumerate(data):
            r = bed(T[i], x[i], p[i], dH, dS, a)
            heat = (water(t, a, first) - T[i]) / resistance
            out[i] = (heat + alloy * a["capacity"] * dH / M * r) / (
                alloy * a["heat_capacity"]
            )
            out[2 + i] = r
            out[4 + i] = flow[i] - flow[i + 1] - alloy * a["capacity"] * r
            out[7] += max(heat, 0)
        out[6], out[8] = flow[2], flow[0]
        return out

    def gas(p, T):
        return gas_volume * p * 1e5 * M / (R * T + B * p * 1e5)

    y = np.array(
        [
            a["cold"],
            a["hot"],
            0.5,
            0.5,
            gas(a["supply"], a["cold"]),
            gas(a["outlet"], a["hot"]),
            0,
            0,
            0,
        ]
    )
    steps, curve = [], []
    for k in range(2 * cycles):
        start = k * a["half"]
        for lo, hi in (
            (start, start + a["ramp"]),
            (start + a["ramp"], start + a["half"]),
        ):
            last = k >= 2 * cycles - 2
            s = solve_ivp(
                rates,
                (lo, hi - 1e-9),
                y,
                method="BDF",
                rtol=1e-6,
                atol=[1e-4] * 2 + [1e-7] * 4 + [1e-8, 1, 1e-8],
                t_eval=np.linspace(lo, hi - 1e-9, 40) if last else [hi - 1e-9],
            )
            if not s.success:
                raise RuntimeError(s.message)
            y = s.y[:, -1]
            if last:
                curve += [
                    [t, *z[:4], pressure(z[4], z[0]), pressure(z[5], z[1])]
                    for t, z in zip(s.t, s.y.T)
                ]
        steps.append(y[6:].copy())
    steps = np.array(steps)
    before = steps[-3] if cycles > 1 else np.zeros(3)
    out, heat, taken = steps[-1] - before
    hours = 2 * a["half"] / 3600
    return {
        "kg_per_cycle": out,
        "kg_per_h": out / hours,
        "g_per_h_per_kg_alloy": 1000 * out / hours / (2 * alloy),
        "kWh_per_kg": heat / 3.6e6 / out if out > 1e-6 else None,
        "taken_kg": taken,
    }, np.array(curve)


def study(cycles=12):
    rows = []
    for name, k in (("plain", PLAIN), ("graphite", GRAPHITE)):
        cases = [(m, 80) for m in MINUTES] + [(20, p) for p in PRESSURES if p != 80]
        for minutes, outlet in cases:
            r, _ = simulate(
                cycles, conduction=k, half=60.0 * minutes, outlet=float(outlet)
            )
            rows.append(
                {"bed": name, "minutes": minutes, "outlet_bar": outlet}
                | {a: None if b is None else float(b) for a, b in r.items()}
            )
    return rows


def figure(rows):
    from model import p_des
    from style import BLUE, GREY, ORANGE, plt

    fig, (a, b, c) = plt.subplots(1, 3, figsize=(10, 3.1), layout="constrained")
    _, y = simulate(6, half=900.0)
    t = (y[:, 0] - y[0, 0]) / 60
    a.semilogy(t, y[:, 5], color=BLUE, label="bed 1, TiFe")
    a.semilogy(t, y[:, 6], color=ORANGE, label="bed 2, MmNi5")
    a.axhline(P["supply"], color=GREY, ls=":", lw=1)
    a.axhline(P["outlet"], color=GREY, ls=":", lw=1)
    a.set(xlabel="Time in one cycle, min", ylabel="Pressure, bar", ylim=(5, 200), xlim=(0, 30))
    a.set_yticks([10, 20, 50, 80], ["10", "20", "50", "80"])
    a.legend(loc="upper center", ncols=2)
    saved = HERE / "results" / "simscape.csv"
    sim = []
    if saved.exists():
        with open(saved, encoding="utf-8") as file:
            sim = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(file)]
    for name, k, colour in (("graphite", GRAPHITE, ORANGE), ("plain", PLAIN, BLUE)):
        for ax, key, fixed, at in ((b, "minutes", "outlet_bar", 80), (c, "outlet_bar", "minutes", 20)):
            pick = sorted((r[key], r["kg_per_h"]) for r in rows if r["bed"] == name and r[fixed] == at)
            ax.plot(*zip(*pick), color=colour, label={"graphite": "with graphite", "plain": "plain bed"}[name])
            dots = [(r[key], r["kg_per_h"]) for r in sim if r["conduction"] == k and r[fixed] == at]
            if dots:
                ax.plot(*zip(*dots), "o", color=colour, mfc="w", label="Simscape" if name == "plain" else None)
    c.axvline(p_des("MmNi5", 100), color=GREY, ls="--", lw=1)
    c.text(p_des("MmNi5", 100) - 1.5, 0.42, "equilibrium, 122 bar", rotation=90, ha="right", fontsize=7, color=GREY)
    b.set(xlabel="Minutes until hot and cold are swapped", ylabel="Hydrogen, kg per hour and m²", ylim=(0, 0.8), xlim=(0, 62))
    c.set(xlabel="Pressure at the outlet, bar", ylabel="Hydrogen, kg per hour and m²", ylim=(0, 0.8), xlim=(48, 126))
    b.legend()
    c.legend()
    fig.savefig(HERE / "figures" / "cycle.png", dpi=200)


if __name__ == "__main__":
    table = study()
    (HERE / "results" / "cycle.json").write_text(json.dumps(table, indent=1) + "\n", encoding="utf-8")
    figure(table)
    for row in table:
        print({k: round(v, 4) if isinstance(v, float) else v for k, v in row.items()})
