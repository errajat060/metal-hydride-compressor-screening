"""Creates every number and figure of the paper."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from model import *; from style import *
H = Path(__file__).resolve().parent.parent
T = (80, 100, 120, 150)
out = dict(best={str(t): screen(t)[:3] for t in T}, count={str(t): len(screen(t)) for t in T})
out['single'] = {str(t): max((single(a, t) for a in ALLOYS if single(a, t)['feasible']), key=lambda x: x['p_out']) for t in T}
out['p_table'] = {a: [p_abs(a, 20), p_des(a, 80), p_des(a, 120), p_des(a, 150)] for a in ALLOYS}
out['mech'] = {str(t): w_mechanical(10, out['best'][str(t)][0]['p_out']) for t in T}
out['iso'] = {str(t): w_isothermal(10, out['best'][str(t)][0]['p_out']) for t in T}
rng = np.random.default_rng(1); n = 2000; base = dict(ALLOYS); mc = {}
import model
for t in (100, 150):                                  # 1 % (1 sigma) error of enthalpy and entropy, assumed
    ps = []; win = {}
    for _ in range(n):
        for a, (h, s) in base.items(): model.ALLOYS[a] = (h*(1 + .01*rng.standard_normal()), s*(1 + .01*rng.standard_normal()))
        r = model.screen(t)
        if r: ps.append(r[0]['p_out']); win[r[0]['second']] = win.get(r[0]['second'], 0) + 1
    mc[str(t)] = dict(p5=float(np.percentile(ps, 5)), p50=float(np.percentile(ps, 50)), p95=float(np.percentile(ps, 95)), win={k: v/n for k, v in sorted(win.items(), key=lambda x: -x[1])[:4]})
model.ALLOYS.update(base); out['monte_carlo'] = mc
json.dump(out, open(H/'results/results.json', 'w'), indent=1); print(json.dumps(out))
pd.DataFrame([x for t in T for x in screen(t)]).to_csv(H/'results/python_pairs.csv', index=False)
fig, ax = plt.subplots(); t = np.linspace(10, 160, 200)
for a, c in (('MmNi5', ORANGE), ('Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5', RED), ('TiFe', BLUE), ('LaNi5', GREEN), ('LaNi4.25Al0.75', GREY)): ax.semilogy(t, [p_des(a, k) for k in t], color=c, label=a.replace('Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5', 'Ti-Zr-V-Fe-Cr-Mn'))
ax.set(xlabel='Temperature, °C', ylabel='Desorption pressure, bar'); ax.legend(fontsize=6.5); fig.tight_layout(); fig.savefig(H/'figures/fig1_pressure.png')
fig, ax = plt.subplots(); tt = np.arange(60, 161, 5); ax.plot(tt, [screen(k)[0]['p_out'] for k in tt], 'o-', color=BLUE, label='Best two-stage pair')
ax.plot(tt, [max(single(a, k)['p_out'] for a in ALLOYS if single(a, k)['feasible']) for k in tt], 's-', color=ORANGE, label='Best single stage')
ax.set(xlabel='Heat source temperature, °C', ylabel='Outlet pressure, bar (inlet 10 bar)'); ax.legend(); fig.tight_layout(); fig.savefig(H/'figures/fig2_outlet.png')
