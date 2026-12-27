"""Animation: a warmer heat source gives more pressure, and the best alloy pair changes on the way."""
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from model import *; from style import *
from pathlib import Path
H = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 11, "legend.fontsize": 9, "lines.linewidth": 2})
def save(fig, draw, frames, fps=15): FuncAnimation(fig, draw, frames=frames, blit=False).save(H/"figures/animation.gif", writer=PillowWriter(fps=fps), dpi=90)
T = np.linspace(60, 160, 101); s = [screen(t)[0] for t in T]; q = np.array([z['p_out'] for z in s]); path = np.r_[np.arange(101), np.full(20, 100)]
short = lambda z: 'Ti-Zr-V-Fe-Cr-Mn' if z.startswith('Ti0.98') else z
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), gridspec_kw=dict(width_ratios=[1, 1.3]))
def draw(f):
    k = path[f]; z = s[k]; a.clear(); b.clear(); v = [10, z['p_mid'], z['p_out']]
    a.bar(['Feed', 'After stage 1', 'After stage 2'], v, color=[GREY, ORANGE, RED], width=.6)
    for i, u in enumerate(v): a.text(i, u + 5, f'{u:.0f}', ha='center')
    a.set(ylim=(0, 330), ylabel='Pressure, bar', title=f'Alloys: {short(z["first"])} and {short(z["second"])}')
    b.plot(T, q, color='#e6cfc9'); b.plot(T[:k + 1], q[:k + 1], color=RED); b.plot(T[k], q[k], 'o', color=RED, ms=10)
    b.set(ylim=(0, 330), xlabel='Heat source temperature, °C', ylabel='Outlet pressure, bar', title=f'{T[k]:.0f} °C gives {q[k]:.0f} bar'); fig.tight_layout()
save(fig, draw, len(path))
