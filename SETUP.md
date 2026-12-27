# Setup, step by step

Written for a Mac. On Windows and Linux only the way to open a terminal differs. You can start with Excel alone; every other program is optional.

## 1. Get the files

On the project page click **Code**, then **Download ZIP**, and unpack it. Or in a terminal:

```bash
git clone https://github.com/errajat060/metal-hydride-compressor-screening.git
cd metal-hydride-compressor-screening
```

## 2. Excel, no code

Open `results/calculator.xlsx` and change a blue number. The second sheet compares the results of two programs.

To import a result table into your own workbook:

1. In Excel for Mac choose **File > Import > CSV file** and pick a file from `results/`, for example `python_pairs.csv`.
2. Choose **Delimited**, then **Comma** as the delimiter.
3. If your Mac uses a decimal comma (Germany, for example), click **Advanced** in the last step and set the decimal separator to a point. Without this step Excel reads 5.34 as text or as a date.

## 3. Python

Install [Anaconda](https://www.anaconda.com/download) or any Python from version 3.10, open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
python python/run_all.py
python python/animate.py
python -m pytest tests
```

The last line checks that Python, MATLAB and GAMS agree. For the guided tour type `jupyter lab notebook.ipynb`. To read the animated page, download the repository and open `docs/index.html` in a browser; it needs the internet to load Plotly. In VS Code open the folder, choose your Python interpreter and use **Terminal > Run Task** to start Python, GAMS, MATLAB or the comparison.

## 4. MATLAB

Open `matlab/model.m` or `matlab/explore.m` and press **Run**. The scripts need no toolbox. They were tested with R2026b.

## 5. GAMS

Install [GAMS](https://www.gams.com/download/) and request the free demo licence; both models fit its size limits. In GAMS Studio open `gams/model.gms` and press F9. In a terminal:

```bash
cd gams
gams model.gms
gams explore.gms
```

## If something does not work

| Message | Reason | Fix |
|---|---|---|
| `ModuleNotFoundError` | a Python package is missing | run `pip install -r requirements.txt` again |
| `gams: command not found` | GAMS is not on the search path | use GAMS Studio, or call it with its full path |
| GAMS cannot open a file | wrong working folder | start it inside `gams` |
| Numbers look wrong in Excel | decimal comma and point mixed up | see step 2, point 3 |

Still stuck? Open an issue on the project page.
