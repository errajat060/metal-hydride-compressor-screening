"""The compressor over time: inputs, equilibrium, balances and saved results."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
cycle = pytest.importorskip("cycle")
model = pytest.importorskip("model")
SAVED = json.loads((ROOT / "results" / "cycle.json").read_text(encoding="utf-8"))



def test_the_inputs_are_those_of_the_screening():
    for n, alloy in (("1", "TiFe"), ("2", "MmNi5")):
        h, s = model.ALLOYS[alloy]
        assert (cycle.P["dH" + n], cycle.P["dS" + n]) == (1000 * h, s)
    for mine, theirs in (("heat_capacity", "cp"), ("capacity", "w_rev"), ("hyst", "hyst"), ("supply", "p_in")):
        assert cycle.P[mine] == model.A[theirs]


@pytest.mark.parametrize("alloy, n, celsius", [("TiFe", "1", 20), ("MmNi5", "2", 100)])
def test_nothing_happens_at_the_equilibrium_pressure(alloy, n, celsius):
    def speed(p):
        return cycle.bed(celsius + 273.15, 0.5, p, cycle.P["dH" + n], cycle.P["dS" + n], cycle.P)

    release, uptake = model.p_des(alloy, celsius), model.p_abs(alloy, celsius)
    assert speed(release * 0.99) < 0 < speed(uptake * 1.01)
    assert speed((release + uptake) / 2) == 0


def test_hydrogen_in_is_hydrogen_out():
    r, _ = cycle.simulate(8, half=1200.0)
    assert r["taken_kg"] == pytest.approx(r["kg_per_cycle"], rel=1e-3)


def test_heat_is_never_below_the_reaction_heat():
    reaction = (28.1 + 21.1) / 2.01588e-3 / 3600
    assert all(r["kWh_per_kg"] > reaction for r in SAVED)


def test_saved_results_are_current():
    row = next(r for r in SAVED if (r["bed"], r["minutes"], r["outlet_bar"]) == ("graphite", 10, 80))
    now, _ = cycle.simulate(12, conduction=cycle.GRAPHITE, half=600.0)
    assert now["kg_per_h"] == pytest.approx(row["kg_per_h"], rel=1e-3)
