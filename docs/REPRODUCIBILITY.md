# Reproducibility check

A full rerun of the pipeline from a fresh copy, carried out on 29 November 2026 after the dissertation was submitted, to test whether the committed results can be regenerated.

## Set-up

| Item | Detail |
|---|---|
| Date | 29 November 2026 |
| Machine | Linux (kernel 6.18), 2 CPU cores (Intel Xeon, 2.10 GHz), 8 GB RAM |
| Python | 3.11.18, in a fresh virtual environment |
| Packages | Installed with pip at the versions in `env/environment_freeze.yml`: numpy 2.4.6, pandas 3.0.3, scikit-learn 1.9.0, xgboost 3.2.0, lightgbm 4.6.0, shap 0.51.0, dice-ml 0.12, libpysal 4.14.1, esda 2.9.0, scipy 1.17.1, matplotlib 3.11.0, pyarrow 25.0.0, openpyxl 3.1.5, threadpoolctl 3.6.0; notebooks executed with nbclient |
| Inputs | The nine files in `data/README.md`, matching the published SHA-256 checksums |
| Starting state | A new Git repository holding only `notebooks/`, `src/`, `outputs/` and `data/raw/`; no `data/interim` or `data/processed`; nb00 not run |

## Execution

Each notebook was executed top to bottom in a fresh kernel, in run order. All eleven completed without errors and every assertion passed.

| Notebook | Run time |
|---|---|
| nb01 | 10 s |
| nb02 | 2 s |
| nb03 | 5 s |
| nb04 | 5 s |
| nb05 | 1,026 s |
| nb06 | 233 s |
| nb07 | 9 s |
| nb08 | 89 s |
| nb09 | 10 s |
| nb10 | 45 s |
| nb11 | 7 s |
| Total | 1,441 s (about 24 minutes) |

`python -m src.appendix_builder` was then run and reported 12 notebooks, 116 cells and 8 modules, with every derived file in the manifest at the same row and column counts as in the submission.

## Comparison with the committed results

| Output | Method | Result |
|---|---|---|
| 13 tables in `outputs/tables` | Text comparison, ignoring Windows and Linux line endings | All 13 identical |
| 8 figures in `outputs/figures` | Pixel-by-pixel image comparison | All 8 identical |
| Printed cell outputs | Standard output of each code cell compared with the committed notebooks | 56 of 57 cells identical |

The one difference is in nb08, cell 2: the maximum SHAP additivity residual printed as 5.33e-15 against 3.55e-15 in the committed notebook. Both are at floating-point machine precision, and the additivity check passed in both runs.

The derived data files had the same shapes as in the submission. Their byte sizes differed slightly, as expected for files written on a different operating system.

## Scope

This check shows that the committed results regenerate from the nine inputs under the recorded package versions on a second operating system. The original results were produced on Windows with the environment in `env/environment_freeze.yml`. A fixed seed alone does not guarantee identical results under other package versions.
