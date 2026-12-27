# Which metal hydride pair compresses hydrogen best with low-grade heat?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb)

The question comes from the public thesis topics of the Chair of Thermal Energy Technology at BTU Cottbus-Senftenberg: *Entwicklung von Modellen (COMSOL) und Simulation eines auf Metallhydriden basierenden Wasserstoffverdichtungssystems* ([list of topics](https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Results

- Best two-stage outlet pressure from 10 bar: 61 bar at 80 °C, 122 bar at 100 °C, 261 bar at 150 °C
- It needs about 9 to 11 kWh heat per kg, so it only pays with waste heat
- A 1 % error in the alloy data moves the 100 °C result between 103 and 149 bar

![Main result](figures/fig2_outlet.png)

## The same model in three programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy with HiGHS, pandas) | [python/model.py](python/model.py) | main model, all figures |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation, own figure |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |

The tests compare the results of all three programs.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python -m pytest tests
```

In MATLAB run `matlab/model.m`. In GAMS open the folder `gams` and run `model.gms`; the free demo licence is enough.

## Work from BTU Cottbus-Senftenberg that this study builds on or relates to

- S. Jana and L. Röntzsch, "Sequentially coupled lumped-parameter modelling of a double-stage metal hydride hydrogen compressor," *International Journal of Hydrogen Energy*, vol. 291, Art. no. 158499, 2026, doi: 10.1016/j.ijhydene.2026.158499. https://doi.org/10.1016/j.ijhydene.2026.158499
- S. Jana, N. Chauhan, P. Muthukumar, and L. Röntzsch, "Transient Analysis and Performance Prediction of a Metal Hydride Based Thermal Energy Storage System with Integrated Cooling and Heat Upgradation," *Heat Transfer Engineering*, vol. 47, pp. 1218–1230, 2025, doi: 10.1080/01457632.2025.2521599. https://doi.org/10.1080/01457632.2025.2521599

## Other sources

- BTU Cottbus-Senftenberg, Chair of Thermal Energy Technology (2026). Topics for theses (in German), page dated 26.03.2026. https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten
- P. Modi and K.-F. Aguey-Zinsou, "Room Temperature Metal Hydrides for Stationary and Heat Storage Applications: A Review," *Frontiers in Energy Research*, vol. 9, Art. no. 616115, 2021, doi: 10.3389/fenrg.2021.616115. https://doi.org/10.3389/fenrg.2021.616115
- G. Sandrock, "A panoramic overview of hydrogen storage alloys from a gas reaction point of view," *Journal of Alloys and Compounds*, vol. 293-295, pp. 877–888, 1999, doi: 10.1016/s0925-8388(99)00384-9. https://doi.org/10.1016/s0925-8388(99)00384-9
- M. Lototskyy, V. Yartys, B. Pollet, and R. Bowman, "Metal hydride hydrogen compressors: A review," *International Journal of Hydrogen Energy*, vol. 39, pp. 5818–5851, 2014, doi: 10.1016/j.ijhydene.2014.01.158. https://doi.org/10.1016/j.ijhydene.2014.01.158
- M. V. Lototskyy, V. A. Yartys, B. P. Tarasov, R. V. Denys, J. Eriksen, M. S. Bocharnikov, S. Tai, and V. Linkov, "Modelling of metal hydride hydrogen compressors from thermodynamics of hydrogen – Metal interactions viewpoint: Part II. Assessment of the performance of metal hydride compressors," *International Journal of Hydrogen Energy*, vol. 46, pp. 2339–2350, 2021, doi: 10.1016/j.ijhydene.2020.10.080. https://doi.org/10.1016/j.ijhydene.2020.10.080
- A. Parida, P. Muthukumar, and A. Dalal, "Experimental evaluation of hydrogen transfer dynamics in a multistage metal hydride hydrogen compressor," *Journal of Alloys and Compounds*, vol. 1045, Art. no. 184482, 2025, doi: 10.1016/j.jallcom.2025.184482. https://doi.org/10.1016/j.jallcom.2025.184482
- L. Fleming, M. Passing, J. Puszkiel, T. Klassen, and J. Jepsen, "A Metal Hydride Compressor Concept using Hydrogen as a Heat Transfer Fluid," *Communications Engineering*, vol. 5, Art. no. 49, 2026, doi: 10.1038/s44172-026-00615-6. https://doi.org/10.1038/s44172-026-00615-6

## Limits

See the section *Limitations* in the paper. Assumed inputs are marked as assumed in its tables.

## Licence

Code, text and figures: [MIT](LICENSE).
