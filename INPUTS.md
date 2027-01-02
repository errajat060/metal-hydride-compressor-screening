# Input values and where they come from

The values stand in [python/model.py](python/model.py). "Own assumption" means that I chose the value and no source proves it.

| Input | Value | Source |
|---|---|---|
| Enthalpy and entropy of eleven alloys | listed in python/model.py | [Modi and Aguey-Zinsou (2021), table 4, after Sandrock (1999)](https://doi.org/10.3389/fenrg.2021.616115) |
| Feed pressure and cooling | 10 bar, 20 °C | own assumption |
| Gap between absorbing and releasing | 0.2 in the logarithm of the pressure | own assumption |
| Driving pressure | 1.2 times the needed pressure | own assumption |
| Heat capacity of the alloys | 500 J/(kg K) | own assumption |
| Usable capacity | 1.2 % of the alloy mass | own assumption |
| Mechanical compressor | 3 stages, 55 % efficiency | own assumption |
| Beds over time: heat conduction, speed constants, sizes | listed with source or as assumed | [python/cycle_parameters.csv](python/cycle_parameters.csv) |

All references of the study are in the [README](README.md#thanks-to-the-authors-this-work-relies-on) and in the [paper](paper/paper.pdf).
