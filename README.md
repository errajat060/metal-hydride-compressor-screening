# Which metal hydride pair compresses hydrogen best with low-grade heat?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/metal-hydride-compressor-screening/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/metal-hydride-compressor-screening/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/metal-hydride-compressor-screening/)
[![Cite this work](https://img.shields.io/badge/cite-CITATION.cff-blue)](CITATION.cff)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://img.shields.io/badge/portfolio-12%20projects-1f5fa8)](https://github.com/errajat060/energy-modelling-projects)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](python)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](python)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](python)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c)](python)
[![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](matlab)
[![GAMS](https://img.shields.io/badge/GAMS-1f4e79)](gams)
[![Solver: CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](gams)
[![Excel](https://img.shields.io/badge/Excel-217346)](results/calculator.xlsx)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](notebook.ipynb)

**Run it in your browser and move the sliders:**
[![Launch on Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/errajat060/metal-hydride-compressor-screening/main?urlpath=lab/tree/notebook.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/errajat060/metal-hydride-compressor-screening/blob/main/notebook.ipynb)

Binder needs no account; the first start can take a few minutes. Colab needs a Google account.

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb) · [Excel calculator](results/calculator.xlsx) · [All results in Excel](results/all_results.xlsx) · [Setup guide](SETUP.md) · [Lesson](LESSON.md) · [Slides on all five studies](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/raw/main/docs/overview.pptx)

![Animation of the main result](figures/animation.gif)

## New to the topic? Start here

Some metals soak up hydrogen like a sponge when they are cold and push it out again at a much higher pressure when they are warm. Two such metals in a row make a compressor without moving parts that runs on heat. This study tests all 110 ordered pairs of eleven known alloys.

**[Open the animated page](https://errajat060.github.io/metal-hydride-compressor-screening/)**: charts, sliders and a 3D view in the browser, no installation.

**Guess first:** Can hot water at 100 °C compress hydrogen from 10 bar to more than 100 bar?

<details>
<summary>Show the answer</summary>

Yes, on paper to 122 bar with TiFe and MmNi5. It needs about 9 kWh of heat per kilogram, so it only makes sense with heat that would otherwise be wasted.

</details>

Want to understand the calculation? The [lesson](LESSON.md) builds it up step by step.

## Results

- Best two-stage outlet pressure from 10 bar: 61 bar at 80 °C, 122 bar at 100 °C, 261 bar at 150 °C
- It needs about 9 to 11 kWh heat per kg, so it only pays with waste heat
- A 1 % error in the alloy data moves the 100 °C result between 103 and 149 bar

![Main result](figures/fig2_outlet.png)

## One question, several programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy, pandas) | [python/model.py](python/model.py) | main model |
| Python (Matplotlib) | [python/run_all.py](python/run_all.py), [python/animate.py](python/animate.py) | figures and animation |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation |
| MATLAB R2026b | [matlab/explore.m](matlab/explore.m) | lowest heat source temperature, solved with fzero |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| GAMS 55 | [gams/explore.gms](gams/explore.gms) | the same question as a mixed-integer program |
| Excel | [results/calculator.xlsx](results/calculator.xlsx) | change an input, see the result, no code needed |
| Python and JavaScript (Plotly) | [python/reading_page.py](python/reading_page.py), [open the page](https://errajat060.github.io/metal-hydride-compressor-screening/) | animated reading page with sliders |
| Excel | [results/all_results.xlsx](results/all_results.xlsx) | all result tables in one file |
| VS Code | [.vscode/tasks.json](.vscode/tasks.json) | **Terminal > Run Task** starts Python, GAMS, MATLAB or the comparison |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |
| Input values | [INPUTS.md](INPUTS.md) | every input with its source |
| Run logs | [logs](logs) | what Python, GAMS and MATLAB printed in the last run |
| Lesson | [LESSON.md](LESSON.md) | the idea explained step by step, with code and an exercise |
| LaTeX | [paper/paper.tex](paper/paper.tex) | paper |

### Same question, same answer

| Result | Python | MATLAB | GAMS | Excel |
|---|---|---|---|---|
| Outlet pressure at 100 °C, bar | 121.91 | 121.91 | 121.91 |  |
| Outlet pressure at 150 °C, bar | 261.13 | 261.13 | 261.13 |  |
| Lowest temperature for 100 bar, °C |  | 88.939 | 88.939 | 88.939 |

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, GitHub runs them on Linux and Windows, and I ran them on a Mac.

## Knowledge used in this project

**Engineering and economics:** thermodynamics of metal hydrides, real-gas behaviour, material screening, Monte Carlo uncertainty analysis, integer programming, use of waste heat.

**Software:** Python, NumPy, SciPy, pandas, Matplotlib, Jupyter, MATLAB, GAMS, Excel, LaTeX, Git and GitHub Actions.

## Data

The CSV and JSON files in `results/` were produced by the programs in this repository and may be reused under the MIT licence. Input values taken from other people are cited where they are used; my own assumptions are marked as assumed in the tables of the paper.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python python/animate.py
python python/reading_page.py
python -m pytest tests
```

In MATLAB run `matlab/model.m` and `matlab/explore.m`; no toolbox is needed. In GAMS open the folder `gams` and run the two `.gms` files; the free demo licence is enough. New to these programs? The [setup guide](SETUP.md) explains every step.

## Where the question comes from

It is based on the public thesis topics of the Chair of Thermal Energy Technology at BTU Cottbus-Senftenberg: *Entwicklung von Modellen (COMSOL) und Simulation eines auf Metallhydriden basierenden Wasserstoffverdichtungssystems* ([list of topics](https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

### BTU Cottbus-Senftenberg

- S. Jana and L. Röntzsch, "Sequentially coupled lumped-parameter modelling of a double-stage metal hydride hydrogen compressor," *International Journal of Hydrogen Energy*, vol. 291, Art. no. 158499, 2026, doi: 10.1016/j.ijhydene.2026.158499. https://doi.org/10.1016/j.ijhydene.2026.158499
- S. Jana, N. Chauhan, P. Muthukumar, and L. Röntzsch, "Transient Analysis and Performance Prediction of a Metal Hydride Based Thermal Energy Storage System with Integrated Cooling and Heat Upgradation," *Heat Transfer Engineering*, vol. 47, pp. 1218–1230, 2025, doi: 10.1080/01457632.2025.2521599. https://doi.org/10.1080/01457632.2025.2521599

### Other sources

- BTU Cottbus-Senftenberg, Chair of Thermal Energy Technology (2026). Topics for theses (in German), page dated 26.03.2026. https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten
- P. Modi and K.-F. Aguey-Zinsou, "Room Temperature Metal Hydrides for Stationary and Heat Storage Applications: A Review," *Frontiers in Energy Research*, vol. 9, Art. no. 616115, 2021, doi: 10.3389/fenrg.2021.616115. https://doi.org/10.3389/fenrg.2021.616115
- G. Sandrock, "A panoramic overview of hydrogen storage alloys from a gas reaction point of view," *Journal of Alloys and Compounds*, vol. 293-295, pp. 877–888, 1999, doi: 10.1016/s0925-8388(99)00384-9. https://doi.org/10.1016/s0925-8388(99)00384-9
- M. Lototskyy, V. Yartys, B. Pollet, and R. Bowman, "Metal hydride hydrogen compressors: A review," *International Journal of Hydrogen Energy*, vol. 39, pp. 5818–5851, 2014, doi: 10.1016/j.ijhydene.2014.01.158. https://doi.org/10.1016/j.ijhydene.2014.01.158
- M. V. Lototskyy, V. A. Yartys, B. P. Tarasov, R. V. Denys, J. Eriksen, M. S. Bocharnikov, S. Tai, and V. Linkov, "Modelling of metal hydride hydrogen compressors from thermodynamics of hydrogen – Metal interactions viewpoint: Part II. Assessment of the performance of metal hydride compressors," *International Journal of Hydrogen Energy*, vol. 46, pp. 2339–2350, 2021, doi: 10.1016/j.ijhydene.2020.10.080. https://doi.org/10.1016/j.ijhydene.2020.10.080
- A. Parida, P. Muthukumar, and A. Dalal, "Experimental evaluation of hydrogen transfer dynamics in a multistage metal hydride hydrogen compressor," *Journal of Alloys and Compounds*, vol. 1045, Art. no. 184482, 2025, doi: 10.1016/j.jallcom.2025.184482. https://doi.org/10.1016/j.jallcom.2025.184482
- L. Fleming, M. Passing, J. Puszkiel, T. Klassen, and J. Jepsen, "A Metal Hydride Compressor Concept using Hydrogen as a Heat Transfer Fluid," *Communications Engineering*, vol. 5, Art. no. 49, 2026, doi: 10.1038/s44172-026-00615-6. https://doi.org/10.1038/s44172-026-00615-6

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [How much pressure should an AEM electrolysis stack deliver?](https://github.com/errajat060/high-pressure-aem-stack-design)
- [Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [What is a flexible electrolyzer worth on the German electricity market of 2025?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)

## Licence

Code, text and figures: [MIT](LICENSE).
