"""Extra study: lowest heat source temperature for a wanted outlet pressure."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_temperature():
    g, m = pd.read_csv(H/'results/gams_min_temperature.csv'), pd.read_csv(H/'results/matlab_min_temperature.csv')
    assert np.allclose(g.t_min, m.t_min, atol=1e-3)
    for r in m.itertuples():                         # just above the temperature the target is reached, just below it is not
        assert screen(r.t_min + .01)[0]['p_out'] >= r.p_target - 1e-6 and max([x['p_out'] for x in screen(r.t_min - .01)] + [0]) < r.p_target
