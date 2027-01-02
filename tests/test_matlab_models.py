"""Saved results of the MATLAB model against Python."""
import csv
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
cycle = pytest.importorskip("cycle")
model = pytest.importorskip("model")
SAVED = json.loads((ROOT / "results" / "cycle.json").read_text(encoding="utf-8"))
if not (ROOT / "results" / "simscape.csv").exists():
    pytest.skip("the MATLAB model has not run yet", allow_module_level=True)


def simscape():
    with open(ROOT / "results" / "simscape.csv", encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def test_simscape_matches_python():
    rows = simscape()
    assert len(rows) == len(SAVED) == 28
    python = {({"plain": 2.4, "graphite": 19}[r["bed"]], r["minutes"], r["outlet_bar"]): r for r in SAVED}
    for r in rows:
        p = python[r["conduction"], r["minutes"], r["outlet_bar"]]
        assert r["kg_per_h"] == pytest.approx(p["kg_per_h"], rel=0.01, abs=0.001)
        assert r["kWh_per_kg"] == pytest.approx(p["kWh_per_kg"], rel=0.02)
