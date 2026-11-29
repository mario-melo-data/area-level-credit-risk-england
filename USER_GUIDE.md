# User guide

The full pipeline needs the Registry Trust extract, which is not public. These steps assume you hold all nine input files listed in `data/README.md`.

## 1. Set up

1. Clone the repository. Any folder name works.
2. Build the environment and register the `ccj-env` kernel as described in `INSTALL.md`.
3. Create the folder `data/raw` and place the nine input files in it. Check them against the SHA-256 values in `data/README.md`.

The notebooks find the project root through the `.git` folder, so run them inside the cloned repository.

## 2. Do not run nb00 in a cloned copy

nb00 is the original one-time setup step, kept as part of the submitted code. It checks that the folder is named `ccj-dissertation` and rewrites `.gitignore`, `README.md`, `INSTALL.md`, `RUN_ORDER.md`, `USER_GUIDE.md` and `src/config.py` with their first templates. A cloned copy already has everything nb00 creates: `src/config.py` is committed, `outputs/` exists, and nb01 and nb03 create `data/interim` and `data/processed`. Start from nb01.

If nb00 is run by mistake, restore the committed files with:

```
git restore .gitignore README.md INSTALL.md RUN_ORDER.md USER_GUIDE.md src/config.py
```

## 3. Run

A full run takes about 24 minutes on a two-core machine, most of it in nb05. Open each notebook from nb01 to nb11 in order, select the `ccj-env` kernel and use Restart Kernel and Run All Cells. Every notebook stops at the first failed check, and the cells print a confirmation such as “Setup checks passed” when their checks succeed.

| Notebook | Checkpoint to look for |
|---|---|
| nb01 | 486,313 rows, 4,431,501 judgments, 33,634 observed areas, 121 absent |
| nb02 | Count gap 316,048 (6.66% of aggregated); “Pack equality confirmed” |
| nb03 | Panel of 202,530 rows; 3,376 positives in every cohort; leakage checks passed |
| nb04 | Logistic Regression PR-AUC 0.7244, 0.7219, 0.7306 and 0.7477 by fold |
| nb05 | Mean PR-AUC: LR 0.7311, Random Forest 0.7295, XGBoost 0.7307, LightGBM 0.6999 |
| nb06 | Eligibility band 0.0522; “Selected model: LR” |
| nb07 | Mean PR-AUC change under the ceiling +0.0079 |
| nb08 | Additivity residual near 1e-15; chosen k = 2; 24 counterfactual scenarios |
| nb09 | Decile 1 flag rate 0.7265 |
| nb10 | Moran’s I at k = 10: 0.1161, 0.1135, 0.0750, 0.0776 |
| nb11 | 3,376 forecast flags at threshold 0.5515; continuity with 2025 77.3% |

## 4. Outputs

* `outputs/figures` and `outputs/tables`: the committed figures and tables, rewritten on every run.
* `data/interim` and `data/processed`: intermediate datasets, predictions, flag lists and attributions at area level, never committed.

Running the notebooks rewrites the committed outputs and stores new cell outputs in the notebooks. To keep the repository exactly as published, discard those changes afterwards with `git restore .`.

## 5. Reproducibility

The seed is fixed at 42 and every stochastic step is seeded. A fixed seed does not by itself guarantee identical results on every operating system and library build, so use the recorded versions in `env/`. On 29 November 2026 a fresh clone run on Linux with the pinned pip versions reproduced all 13 tables and all 8 figures exactly; the only printed difference was a floating-point residual at machine precision in nb08.
