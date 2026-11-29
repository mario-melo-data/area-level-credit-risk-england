# Predictive Modelling of Area-Level Credit Risk in England

My 60-credit MSc Data Science dissertation (71%) at City St George’s, University of London, completed in collaboration with Registry Trust. The project predicts which of England’s 33,755 neighbourhoods will have the highest consumer County Court Judgment (CCJ) rates in the following year, using machine learning, walk-forward validation, probability calibration, explainability, a deprivation disparity audit and spatial diagnostics.

**Read the full dissertation:** [*Predictive Modelling of Area-Level Credit Risk in England Using County Court Judgments and IMD 2025: An Explainable, Fairness-Audited Machine Learning Approach*](docs/Melo_2026_Area_Level_Credit_Risk_England.pdf) (PDF, 84 pages).

## Results at a glance

Selected model: calibrated Logistic Regression, mean over four out-of-time test years (2022 to 2025).

| Measure | Result |
|---|---|
| PR-AUC (average precision) | 0.7311, against 0.100 for a random ranking |
| ROC-AUC | 0.9586 (Gini 0.92) |
| KS statistic | 0.7914 |
| F1 at the 3,376-area monitoring capacity | 0.6597 |
| Brier score after calibration | 0.0508 |
| Persistence benchmark | Beaten in all four test years, by a margin widening from 0.0136 to 0.0345 PR-AUC |

## Why it matters

A County Court Judgment is a court order to repay a debt, and consumer CCJs mark problem debt that has escalated to court. Judgment rates rise with deprivation, yet similarly deprived places record very different rates, so where judgments will next concentrate is a neighbourhood-level question. No published study was found predicting consumer CCJ incidence at neighbourhood level in England: the closest work is explanatory, London-focused or firm-level.

The intended use is area-level monitoring. A fixed-capacity list of the areas most likely to enter next year’s top decile can support Registry Trust’s monitoring of judgment concentration, give credit-information users aggregate geographic risk context, and give policymakers and researchers an auditable evidence base. The outputs are area-level probabilities of top-decile membership; they are not borrower-level probabilities of default, credit scores or inputs to any individual lending decision.

## Data

* **Registry Trust consumer CCJ extract, 2020 to 2025:** 486,313 rows of judgment counts by area, year and amount band, covering 4,431,501 judgments in 33,634 of the 33,755 English LSOA21 areas. The 121 absent areas are kept at zero.
* **Population denominators:** adult (18 and over) population per area and year from ONS single-year-of-age estimates; 2025 carries forward the 2024 figures.
* **English Indices of Deprivation 2025:** the seven domain scores as features, and the IMD 2025 decile for the disparity audit only.
* **ONS LSOA21 British National Grid centroids:** for the spatial diagnostics only.

Registry Trust suppresses any area, year and band cell below three judgments. The extract was reconciled to Registry Trust’s aggregated totals: it holds 4,431,501 of 4,747,549 judgments, a suppression gap of 316,048 (6.7%), confirmed with Registry Trust.

**The input datasets and intermediate data files are not included in this repository;** the research outputs (figures, tables and notebook results) are. The Registry Trust extract was supplied for this study and is not publicly available. [`data/README.md`](data/README.md) lists the nine input files, their sources and their checksums.

## Method

![Expanding walk-forward validation over the feature-label pairs](outputs/figures/fig_folds.png)

1. **Validation and reconciliation.** Schema, key, range and total checks on every input, and reconciliation of the extract to the supplier’s totals by year and amount band.
2. **Panel and target.** A full 33,755-area by six-year panel. The label marks top-decile membership in year T plus one: the 3,376 areas with the highest adult per-capita CCJ rate, ties broken by area code. Automated assertions check that labels come only from year T plus one and the lagged rate only from year T.
3. **Features.** The lagged CCJ rate, observed in year T, and the seven IoD 2025 domain scores. The domain scores are a fixed 2025 vintage attached to every cohort, because no earlier release exists on 2021 boundaries.
4. **Walk-forward validation.** Five feature-label pairs and four expanding folds, each training only on earlier years and testing on 2022, 2023, 2024 and 2025 in turn.
5. **Models and tuning.** Logistic Regression, Random Forest, XGBoost and LightGBM with class weights rather than resampling. Each was tuned over a pre-specified grid on an inner temporal holdout (the most recent training pair); the first fold, which has a single training pair, used a seeded stratified split within that pair.
6. **Calibration.** Cross-fitted Platt scaling inside each fold. Out-of-fold training scores came from five stratified splits in the first fold and from year-preserving splits in later folds, where each training pair is scored by models fitted on the other pairs, including later ones. The fitted sigmoid was then applied once to the strictly future test year.
7. **Selection rule, fixed before any test result was seen.** Models within 5% of the lowest mean Brier score are eligible; among them, the highest mean PR-AUC wins; ties go to the simpler model.
8. **Benchmark.** Persistence: areas ranked by last year’s CCJ rate, flagging last year’s top decile at the same capacity.
9. **Uncertainty.** Bootstrap 95% intervals from 1,000 area resamples per test year.
10. **Sensitivity.** A suppression ceiling that sets every missing cell to its maximum possible two judgments, and alternative 5% and 20% targets.
11. **Explainability.** Exact linear SHAP with an additivity check, KernelSHAP agreement on stratified samples, K-means explanation profiles and DiCE counterfactual scenarios.
12. **Disparity audit.** Statistical Parity Difference and Equal Opportunity Difference across IMD deciles, with bootstrap intervals and calibration by decile.
13. **Spatial diagnostics.** Global and local Moran’s I on the out-of-fold residuals.
14. **2026 forecast.** The selected pipeline refitted on all years to score every area for 2026.

PR-AUC is computed as average precision and cross-checked against scikit-learn in every fold.

## Results

### Model comparison

Mean over the four test years; 95% bootstrap intervals in brackets.

| Model | PR-AUC | ROC-AUC | F1 at capacity | Brier score |
|---|---|---|---|---|
| Logistic Regression | 0.7311 (0.7236 to 0.7387) | 0.9586 | 0.6597 | 0.0508 (0.0500 to 0.0516) |
| XGBoost | 0.7307 (0.7231 to 0.7385) | 0.9593 | 0.6659 | 0.0528 (0.0521 to 0.0534) |
| Random Forest | 0.7295 (0.7223 to 0.7369) | 0.9593 | 0.6672 | 0.0497 (0.0490 to 0.0505) |
| LightGBM | 0.6999 (0.6926 to 0.7079) | 0.9576 | 0.6551 | 0.0539 (0.0533 to 0.0546) |

The Brier eligibility band was 0.0522, leaving Logistic Regression and Random Forest eligible; Logistic Regression had the higher mean PR-AUC and was selected. XGBoost missed the band by 0.0005. The intervals overlap, so the substantive finding is a near tie between Logistic Regression, Random Forest and XGBoost: added model complexity did not pay off on this task, and the simplest, most interpretable model met the pre-set rule.

### Against the persistence benchmark

| Test year | Logistic Regression PR-AUC | Persistence PR-AUC | Logistic Regression F1 at capacity | Persistence F1 at capacity |
|---|---|---|---|---|
| 2022 | 0.7244 | 0.7108 | 0.6629 | 0.6508 |
| 2023 | 0.7219 | 0.6982 | 0.6484 | 0.6371 |
| 2024 | 0.7306 | 0.7031 | 0.6567 | 0.6407 |
| 2025 | 0.7477 | 0.7132 | 0.6709 | 0.6493 |

The model beat persistence in every test year on both measures, and its PR-AUC advantage widened over time.

### Calibration

![Reliability of the logistic regression before and after Platt calibration](outputs/figures/fig_reliability.png)

On the untuned Logistic Regression built in nb04, Platt calibration cut the Brier score by 45% to 58% in every fold, for example from 0.1459 to 0.0617 in 2022 and from 0.1003 to 0.0448 in 2025. The comparison tables above use the tuned models from nb05 and nb06.

### What drives the predictions

![Exact linear SHAP for the selected model, test year 2025](outputs/figures/fig_shap.png)

* **SHAP.** Predictions rest mainly on the previous year’s CCJ rate (mean absolute attribution 1.299), followed by Income (0.716) and Crime (0.474) deprivation. Exact linear SHAP attributions reconstructed the base model’s linear scores (before calibration) to within 3.55e-15, and KernelSHAP agreed with them on two disjoint 1,000-area samples.
* **Explanation profiles.** K-means on the attribution vectors chose two profiles (silhouette 0.376, adjusted Rand index 0.999 across 20 seeded runs).
* **Counterfactual scenarios.** DiCE produced 24 verified scenarios that cross the flag boundary, after an independent check rejected 18 candidates. They show how far the boundary sits from each area in feature space; they are not achievable or causal interventions.

### Robustness

* **Suppression ceiling.** Adding the maximum possible 647,614 hidden judgments left the rate ranking almost unchanged (Spearman 0.986 to 0.992 by year), and the selected model’s flagged areas overlapped the primary flags by 0.937 to 0.953 (Jaccard).
* **Other targets.** At a 5% target, PR-AUC was 0.598 to 0.627 by fold (random ranking 0.050); at a 20% target, 0.839 to 0.856 (random ranking 0.200).

### Deprivation disparity

![Disparity audit at the capacity threshold, pooled 2022 to 2025](outputs/figures/fig_fairness.png)

Pooled over the four test years, the model flagged 72.65% of areas in the most deprived IMD decile (95% interval 71.86% to 73.40%) and none in the least deprived. The gradient was stable across years and under the suppression ceiling. Mean predicted probabilities of top-decile membership exceeded the observed membership rates in every deprivation decile, most in the two most deprived, so the flags are never a neutral risk map. This is a disparity audit of the fitted system, not a legal fairness test: deprivation is not a protected characteristic, and the audit played no part in model selection.

### Spatial diagnostics

Global Moran’s I on the out-of-fold residuals was positive and significant in every test year (0.1161, 0.1135, 0.0750 and 0.0776 at k = 10, permutation p = 0.001), and between 0.0603 and 0.1324 across k = 5, 10 and 20. The residuals keep some geographic structure that the predictors do not capture.

### 2026 forecast

![2026 forecast flags and their composition by deprivation decile](outputs/figures/fig_forecast.png)

The final pipeline scored all 33,755 areas for 2026 and flagged 3,376 of them; 71.4% of the flags sit in the most deprived decile. 77.3% of the flagged areas were also flagged in 2025, which describes continuity only. The 2026 outcome cannot yet be observed, so no accuracy claim is made for the forecast.

All eight figures and thirteen tables are indexed in [`docs/OUTPUTS.md`](docs/OUTPUTS.md).

## Limitations

* **Fixed deprivation vintage.** Only the lagged CCJ rate is genuinely observed in year T. The IoD 2025 domain scores are attached to every cohort and draw on data that may post-date earlier feature years, so the historical evaluation may carry look-ahead optimism that cannot be quantified.
* **Suppression.** Cells under three judgments are hidden. The ceiling scenario bounds the effect but cannot recover the true counts.
* **Denominators.** The 2025 adult population carries forward the 2024 figures.
* **Calibration design.** In folds two to four, each training pair is calibrated with models that saw later training years. The outer test year is always strictly held out. The first fold, with a single training pair, rests on within-pair splits and warrants extra caution. Isotonic regression was not compared.
* **Rule-dependent selection.** The winner depends on the pre-set Brier band; the evidence is a near tie, not proof that Logistic Regression is superior.
* **Selection and reporting on the same folds.** The same four out-of-time folds informed the final choice of model family and the reported performance. The selected pipeline was not then evaluated on an additional untouched test year.
* **Explanations.** SHAP values are predictive contributions, not causal effects, and the deprivation domains are correlated, so individual attributions are not independent effects.
* **Disparity measures.** The least deprived reference decile held a single positive area across the four years, so Equal Opportunity Difference against it is undefined in later years and fragile under resampling; the reference-free range carries the robust comparison.
* **Spatial dependence.** Residual spatial autocorrelation means the area-resampling bootstrap intervals may be optimistic, and transfer to unseen regions was not tested.
* **What a judgment records.** Counts are judgment events, not unique people, and few judgments are ever marked satisfied, so the data measure registered incidence, not repayment behaviour.
* **Scope.** Results are properties of English LSOA21 areas from 2020 to 2025 and describe areas, never their residents.

## Repository contents

| Notebook | Stage |
|---|---|
| [`nb00_p0_environment_scaffold`](notebooks/nb00_p0_environment_scaffold.ipynb) | Environment and project scaffold (original setup step; see USER_GUIDE.md) |
| [`nb01_p1_ingestion_provenance`](notebooks/nb01_p1_ingestion_provenance.ipynb) | Ingestion, schema checks and data dictionary |
| [`nb02_p2_validation_reconciliation`](notebooks/nb02_p2_validation_reconciliation.ipynb) | Reconciliation to the supplier’s totals |
| [`nb03_p3_panel_target_features`](notebooks/nb03_p3_panel_target_features.ipynb) | Panel, target, features and leakage checks |
| [`nb04_p4_folds_baselines_lr`](notebooks/nb04_p4_folds_baselines_lr.ipynb) | Folds, persistence benchmark and calibrated Logistic Regression |
| [`nb05_p5_challengers_tuning`](notebooks/nb05_p5_challengers_tuning.ipynb) | Tuning and calibration of all four models |
| [`nb06_p6_selection_bootstrap`](notebooks/nb06_p6_selection_bootstrap.ipynb) | Selection rule and bootstrap intervals |
| [`nb07_p7_sensitivity_suite`](notebooks/nb07_p7_sensitivity_suite.ipynb) | Suppression ceiling and alternative targets |
| [`nb08_p8_explainability`](notebooks/nb08_p8_explainability.ipynb) | SHAP, explanation profiles and counterfactuals |
| [`nb09_p9_fairness_audit`](notebooks/nb09_p9_fairness_audit.ipynb) | Deprivation disparity audit |
| [`nb10_p10_spatial_diagnostics`](notebooks/nb10_p10_spatial_diagnostics.ipynb) | Moran’s I on the residuals |
| [`nb11_p11_forecast`](notebooks/nb11_p11_forecast.ipynb) | 2026 forecast |

* **`src/`:** the eight supporting modules: `__init__.py`, `config.py` (paths and seed), `folds.py` (panel, labels, pairs and folds), `metrics.py` (PR-AUC, KS, Brier, capacity flag and F1), `calibration.py` (cross-fitted Platt scaling), `fairness.py` (disparity tables), `spatial.py` (spatial weights and Moran’s I) and `appendix_builder.py` (the submission’s code appendix and manifest).
* **`outputs/`:** the eight figures and thirteen tables, indexed in [`docs/OUTPUTS.md`](docs/OUTPUTS.md).
* **`docs/`:** the full dissertation report as submitted, the outputs index and the reproducibility record.
* **`env/`:** the exact recorded environment (`environment_freeze.yml`, `pip_freeze.txt`) and a portable fallback (`environment.yml`).

The notebooks, modules, figures and tables are exactly as submitted for assessment, with their recorded outputs. The documentation files were written for this public release.

## Reproducing the analysis

The full pipeline needs the Registry Trust extract, which is not public. With the data, see [`INSTALL.md`](INSTALL.md) for the environment and [`USER_GUIDE.md`](USER_GUIDE.md) for the steps. Every notebook checks its inputs and outputs with assertions, and the seed is fixed at 42.

**Reproducibility check (29 November 2026).** A fresh clone, run from nb01 to nb11 on Linux with the nine input files and the pinned package versions in `INSTALL.md`, reproduced all 13 tables and all 8 figures exactly, and every printed result except one floating-point residual at machine precision (5.33e-15 against 3.55e-15). The full run took about 24 minutes on a two-core machine. Details are in [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).

## Tech stack

Python 3.11, pandas, NumPy, SciPy, scikit-learn, XGBoost, LightGBM, SHAP, DiCE, libpysal, esda, matplotlib, PyArrow (Parquet), Jupyter.

## About this project

This was the 60-credit dissertation (INM363, 71%) of my MSc Data Science at City St George’s, University of London, awarded with Distinction (72.03%) in November 2026. It was carried out in collaboration with Registry Trust, which supplied a bespoke extract for the study. I developed the research scope from Registry Trust’s initial brief; every join, panel, fold, model and output in this repository is my own work.

To cite this work, use the details in [`CITATION.cff`](CITATION.cff).

## Data sources

* Registry Trust, bespoke consumer CCJ extract for England, 2020 to 2025 (not publicly available).
* Ministry of Housing, Communities and Local Government (2025), [English indices of deprivation 2025](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025).
* Office for National Statistics, [Lower layer Super Output Area population estimates](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/datasets/lowersuperoutputareamidyearpopulationestimates).
* Office for National Statistics, LSOA (2021) to Rural Urban Classification lookup with British National Grid centroids, [Open Geography Portal](https://geoportal.statistics.gov.uk/).

## Licence

The code is released under the MIT licence (see [`LICENSE`](LICENSE)). The licence covers my own code only. Registry Trust data and any other third-party data remain subject to their owners’ terms and are not included.
