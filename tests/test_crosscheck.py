import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_matlab_and_gams():
    m = pd.read_csv(H/'results/matlab_best_pairs.csv'); g = pd.read_csv(H/'results/gams_best_pairs.csv')
    for a, b in zip(m.itertuples(), g.itertuples()):
        p = screen(a.t_hot)[0]['p_out']; assert np.isclose(p, a.p_out, rtol=1e-6) and np.isclose(p, b.p_out, rtol=1e-6)
def test_pressure_equation():
    p = pressure(100.0, 80.0); assert np.isclose(np.log(p) + B_H2*p*1e5/(R*353.15), np.log(100.0))
