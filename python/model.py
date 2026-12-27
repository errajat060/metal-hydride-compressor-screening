"""Thermodynamic screening of metal hydride pairs for a two-stage hydrogen compressor.

Alloy data: enthalpy and entropy magnitudes of room temperature hydrides from Table 4 of
Modi and Aguey-Zinsou (2021), doi:10.3389/fenrg.2021.616115, values after Sandrock (1999).
Equilibrium only: no kinetics, no plateau slope. For a dynamic model with kinetics see
Jana and Roentzsch (2026), doi:10.1016/j.ijhydene.2026.158499.
"""
import itertools
import numpy as np

R, B_H2 = 8.314462, 15.84e-6            # J/mol/K, m3/mol (co-volume of hydrogen, hard-sphere gas)
ALLOYS = {"TiFe": (28.1, 106), "TiFe0.85Mn0.15": (29.5, 107), "TiFe0.8Ni0.2": (41.2, 119),
          "TiMn1.5": (28.7, 114), "ZrFe1.5Cr0.5": (25.6, 97),
          "Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5": (27.4, 112), "Ti1.1CrMn": (22.0, 94),
          "MmNi5": (21.1, 97), "LaNi5": (30.8, 108), "LaNi4.25Al0.75": (44.1, 117), "CaNi5": (31.9, 101)}
A = dict(p_in=10.0, t_cool=20.0, hyst=0.2, margin=1.2, cp=500.0, w_rev=0.012, eta_mech=0.55, t0=25.0)
# supply pressure bar, cooling C, ln(p_abs/p_des), driving pressure ratio, alloy heat capacity J/kg/K,
# usable capacity kg/kg, isentropic x motor efficiency of a mechanical compressor, ambient C  (all assumed)

def fugacity_des(alloy, t):
    h, s = ALLOYS[alloy]; return np.exp(-h*1e3/(R*(t + 273.15)) + s/R)

def pressure(f, t):
    """Pressure (bar) for fugacity f (bar) with ln f = ln p + B p/(R T)."""
    f = np.asarray(f, float); k = B_H2*1e5/(R*(t + 273.15)); p = f.copy()
    for _ in range(12): p -= (np.log(p) + k*p - np.log(f))/(1/p + k)
    return p

def p_des(alloy, t): return float(pressure(fugacity_des(alloy, t), t))
def p_abs(alloy, t, a=A): return float(pressure(fugacity_des(alloy, t)*np.exp(a['hyst']), t))

def pair(first, second, t_hot, a=A, pa=None, pd=None):
    """Two-stage cycle: both alloys absorb at t_cool and desorb at t_hot. pa, pd: optional pressure tables."""
    pa = pa or {x: p_abs(x, a['t_cool'], a) for x in (first, second)}
    pd = pd or {x: p_des(x, t_hot) for x in (first, second)}
    ok = pa[first]*a['margin'] <= a['p_in'] and pa[second]*a['margin'] <= pd[first]
    h = ALLOYS[first][0] + ALLOYS[second][0]                                   # kJ/mol H2
    sens = 2*a['cp']*(t_hot - a['t_cool'])/a['w_rev']*2.01588e-3/1e3           # kJ/mol H2
    return dict(first=first, second=second, t_hot=t_hot, feasible=ok, p_mid=pd[first], p_out=pd[second],
                ratio=pd[second]/a['p_in'], q_kwh_kg=(h + sens)/2.01588e-3/3600, q_reaction=h/2.01588e-3/3600)

def single(alloy, t_hot, a=A):
    return dict(alloy=alloy, feasible=p_abs(alloy, a['t_cool'], a)*a['margin'] <= a['p_in'], p_out=p_des(alloy, t_hot))

def screen(t_hot, a=A):
    pa = {x: p_abs(x, a['t_cool'], a) for x in ALLOYS}; pd = {x: p_des(x, t_hot) for x in ALLOYS}
    r = [pair(x, y, t_hot, a, pa, pd) for x, y in itertools.product(ALLOYS, ALLOYS) if x != y]
    return sorted([x for x in r if x['feasible']], key=lambda x: -x['p_out'])

def w_isothermal(p1, p2, t=25.0):
    k = t + 273.15; return (R*k*np.log(p2/p1) + B_H2*(p2 - p1)*1e5)/2.01588e-3/3.6e6     # kWh/kg

def w_mechanical(p1, p2, stages=3, a=A):
    """Intercooled adiabatic compressor, ideal gas with cp/cv = 1.405, divided by total efficiency."""
    g, k = 1.405, a['t0'] + 273.15
    return stages*g/(g - 1)*R*k*((p2/p1)**((g - 1)/(g*stages)) - 1)/2.01588e-3/3.6e6/a['eta_mech']
