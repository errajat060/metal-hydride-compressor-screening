# Which metal hydride pair compresses hydrogen best with low-grade heat?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

<a href="https://errajat060.github.io/energy-modelling-projects/#watch-metal-hydride-compressor-screening"><img src="https://errajat060.github.io/energy-modelling-projects/scenes/metal-hydride-compressor-screening.svg" width="560" alt="Moving drawing. Cold metal powder takes hydrogen in at 10 bar. Heat of 100 °C drives the hydrogen out again. It leaves at up to 122 bar on paper, without a piston. The project uses two such stages."></a>

**[Watch how it works in three steps](https://errajat060.github.io/energy-modelling-projects/#watch-metal-hydride-compressor-screening)** · [Interactive hub with all projects and case studies](https://errajat060.github.io/energy-modelling-projects/hub/)

**Read this study on one page:** [English](https://errajat060.github.io/metal-hydride-compressor-screening/) · [Deutsch](https://errajat060.github.io/metal-hydride-compressor-screening/de/) · [Italiano](https://errajat060.github.io/metal-hydride-compressor-screening/it/). The page can also read itself aloud.

**Solver check:** on 31 December 2026 I solved `gams/model.gms` again with CPLEX, HiGHS and CBC. The optimum was the same each time. [Check report](https://github.com/errajat060/energy-modelling-projects/blob/main/CHECKS.md)

[![Tests](https://github.com/errajat060/metal-hydride-compressor-screening/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/metal-hydride-compressor-screening/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/metal-hydride-compressor-screening/)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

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

## How much hydrogen per hour?

At the highest pressure of the table above, nothing flows any more. So I followed two beds over time: TiFe and MmNi5, hot water at 100 °C, cold water at 20 °C, and three check valves.

![Pressure in both beds, and flow for different swap times and outlet pressures](figures/cycle.png)

| Minutes until hot and cold are swapped | Plain bed, kg/h per m² | Heat, kWh/kg | With graphite, kg/h per m² | Heat, kWh/kg |
|---:|---:|---:|---:|---:|
| 5 | 0.29 | 21.7 | 0.62 | 14.0 |
| 10 | 0.37 | 12.9 | 0.66 | 10.3 |
| 15 | 0.39 | 10.7 | 0.62 | 9.3 |
| 20 | 0.39 | 9.7 | 0.55 | 9.0 |
| 30 | 0.36 | 9.0 | 0.41 | 8.8 |
| 60 | 0.21 | 8.8 | 0.21 | 8.8 |

- **The flow stays almost constant up to 100 bar and nearly stops at 120 bar.** The 122 bar from the screening are a limit, not an operating point.
- **Graphite saves alloy:** 1 kg of hydrogen per hour needs about 106 kg of alloy instead of 179 kg.
- Swapping too fast wastes heat, swapping too slowly wastes time.

The speed constants were measured for LaNi5 and are assumed to hold for both alloys. This part was solved in Python only ([python/cycle.py](python/cycle.py)). All 24 values with their sources are in [python/cycle_parameters.csv](python/cycle_parameters.csv).

## One question, several programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy, pandas) | [python/model.py](python/model.py) | main model |
| Python (SciPy) | [python/cycle.py](python/cycle.py) | both beds over time: flow per hour |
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

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, and GitHub runs them on Linux and Windows.

## Knowledge used in this project

**Engineering and economics:** thermodynamics of metal hydrides, real-gas behaviour, material screening, Monte Carlo uncertainty analysis, integer programming, heat and mass balances over time, use of waste heat.

**Software:** Python, NumPy, SciPy, pandas, Matplotlib, Jupyter, MATLAB, GAMS, Excel, LaTeX, Git and GitHub Actions.

## Data

The CSV and JSON files in `results/` were produced by the programs in this repository and may be reused under the MIT licence. Input values taken from other people are cited where they are used; my own assumptions are marked as assumed in the tables of the paper.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python python/cycle.py
python python/animate.py
python python/reading_page.py
python -m pytest tests
```

In MATLAB run `matlab/model.m` and `matlab/explore.m`; no toolbox is needed. In GAMS open the folder `gams` and run the two `.gms` files; the free demo licence is enough. New to these programs? The [setup guide](SETUP.md) explains every step.

## Where the question comes from

It is based on the public list of topics of the Chair of Thermal Energy Technology at BTU Cottbus-Senftenberg: *Entwicklung von Modellen (COMSOL) und Simulation eines auf Metallhydriden basierenden Wasserstoffverdichtungssystems* ([list of topics](https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

The [paper](paper/paper.pdf) names the authors, with DOIs, whose data and ideas I use. Thank you for making them available.

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [How much pressure should an AEM electrolysis stack deliver?](https://github.com/errajat060/high-pressure-aem-stack-design)
- [Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [What is a flexible electrolyzer worth on the German electricity market of 2025?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)

<!-- related -->
## Related projects

- [Does a metal hydride tank need a heater?](https://github.com/errajat060/metal-hydride-tank-heat-transfer)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)
<!-- /related -->

## Questions and thanks

- **A question or a mistake?** [Open an issue](https://github.com/errajat060/metal-hydride-compressor-screening/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write).
- **Was it useful?** A star helps other people find it. If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

Code, text and figures: [MIT](LICENSE).
