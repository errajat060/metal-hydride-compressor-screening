# Lesson: A compressor without moving parts

By Rajat Kumar. For readers who know school physics and a little Python. About 20 minutes.

Open a terminal in the folder `python`, start `python` and type the blocks one after the other. The outputs below come from running exactly this code.

**What you will be able to do:** calculate the hydrogen pressure of a metal hydride and choose two alloys that work together.

## 1. One equation

For every alloy, the equilibrium pressure follows van 't Hoff's equation: ln p = -H/(RT) + S/R. H is the heat needed to release the hydrogen, S the gain in disorder. By hand for TiFe at 20 °C: -28 100/(8.314 x 293.15) + 106/8.314 = 1.22, so p is about 3.4 bar.

```python
from model import *

for t in (20, 80, 150):
    print(f'TiFe at {t:3} °C: {p_des("TiFe", t):6.1f} bar')
```

Output:

```text
TiFe at  20 °C:    3.4 bar
TiFe at  80 °C:   23.7 bar
TiFe at 150 °C:  111.3 bar
```

Temperature stands in the exponent. This is why moderate heat gives so much pressure, and also why small errors in H matter so much.

## 2. Two rules for a working pair

1. The first alloy must absorb at the feed pressure when it is cold.
2. The hot first alloy must reach a higher pressure than the cold second alloy needs.

```python
z = pair('TiFe', 'MmNi5', 100)
print('after stage 1:', round(z['p_mid'], 1), 'bar; needed by stage 2:', round(1.2*p_abs('MmNi5', 20), 1), 'bar')
print('after stage 2:', round(z['p_out'], 1), 'bar; works:', z['feasible'])
```

Output:

```text
after stage 1: 39.3 bar; needed by stage 2: 29.3 bar
after stage 2: 121.9 bar; works: True
```

## 3. Let the computer try all pairs

Eleven alloys give 11 x 10 = 110 ordered pairs. That is few enough to test every one, so the answer is certain within the model.

```python
s = screen(100)
print(len(s), 'pairs work; the best three:')
for x in s[:3]: print('  ', x['first'], '+', x['second'], round(x['p_out']), 'bar')
```

Output:

```text
49 pairs work; the best three:
   TiFe + MmNi5 122 bar
   ZrFe1.5Cr0.5 + MmNi5 122 bar
   TiFe + Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5 98 bar
```

## 4. The bill

Heat is the price of having no moving parts. Compare it with the electricity of a mechanical compressor.

```python
print('heat', round(s[0]['q_kwh_kg'], 1), 'kWh/kg; electricity of a mechanical compressor', round(w_mechanical(10, s[0]['p_out']), 1), 'kWh/kg')
```

Output:

```text
heat 8.6 kWh/kg; electricity of a mechanical compressor 1.8 kWh/kg
```

## Exercise

Why does MmNi5 not work as the second alloy at 80 °C, although it would give the highest pressure? Use rule 2 and check with `pair('TiFe', 'MmNi5', 80)`.

## Continue

The full story with sources is in the [paper](paper/paper.pdf). To install the programs see the [setup guide](SETUP.md). Text and code: [MIT licence](LICENSE).
