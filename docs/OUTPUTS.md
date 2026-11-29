# Outputs index

Every figure and table the notebooks write, in run order. All are committed exactly as produced for the dissertation; [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) records a full rerun that regenerated them identically.

## Figures

| Figure | Notebook | What it shows |
|---|---|---|
| [`fig_folds.png`](../outputs/figures/fig_folds.png) | nb03 | Expanding walk-forward design: four folds over five feature-label pairs, testing 2022 to 2025 |
| [`fig_reliability.png`](../outputs/figures/fig_reliability.png) | nb04 | Reliability curves of the Logistic Regression before and after Platt calibration, one panel per fold |
| [`fig_shap.png`](../outputs/figures/fig_shap.png) | nb08 | Exact linear SHAP for the selected model in 2025: global importance and signed attributions |
| [`fig_clusters.png`](../outputs/figures/fig_clusters.png) | nb08 | K-means explanation profiles: choice of k by silhouette and stability, and mean attribution by cluster |
| [`fig_fairness.png`](../outputs/figures/fig_fairness.png) | nb09 | Statistical Parity and Equal Opportunity Differences by IMD decile, with bootstrap intervals, under both suppression treatments |
| [`fig_calib_decile.png`](../outputs/figures/fig_calib_decile.png) | nb09 | Calibration in the large by IMD decile, and the observed-minus-predicted gap |
| [`fig_lisa.png`](../outputs/figures/fig_lisa.png) | nb10 | Local Moran residual clusters for each test year, k = 10, false discovery rate 0.05 |
| [`fig_forecast.png`](../outputs/figures/fig_forecast.png) | nb11 | Map of the 3,376 areas flagged for 2026, and their composition by IMD decile |

## Tables

| Table | Notebook | What it shows |
|---|---|---|
| [`nb01_data_dictionary.md`](../outputs/tables/nb01_data_dictionary.md) | nb01 | Columns and types of the four interim datasets |
| [`nb02_reconciliation.md`](../outputs/tables/nb02_reconciliation.md) | nb02 | Extract against supplier totals by year and amount band: suppression and winsorisation gaps |
| [`nb03_target_construction.md`](../outputs/tables/nb03_target_construction.md) | nb03 | Top-decile cohorts by label year: positives, prevalence and boundary rate |
| [`nb04_baseline_lr_metrics.md`](../outputs/tables/nb04_baseline_lr_metrics.md) | nb04 | Persistence benchmark and untuned calibrated Logistic Regression by fold, and the calibration effect on the Brier score |
| [`nb05_grid_log.md`](../outputs/tables/nb05_grid_log.md) | nb05 | Every tuning configuration with its inner-holdout PR-AUC, chosen settings marked |
| [`nb05_model_comparison.md`](../outputs/tables/nb05_model_comparison.md) | nb05 | Four tuned and calibrated models by fold, with means |
| [`tab_models.md`](../outputs/tables/tab_models.md) | nb06 | Final model comparison with bootstrap intervals, and the selection memo |
| [`tab_suppression.md`](../outputs/tables/tab_suppression.md) | nb07 | Suppression ceiling and 5%, 10% and 20% target sensitivity for the selected model |
| [`tab_dice.md`](../outputs/tables/tab_dice.md) | nb08 | The 24 verified counterfactual scenarios and the aggregate change pattern |
| [`nb09_fairness_audit.md`](../outputs/tables/nb09_fairness_audit.md) | nb09 | Pooled and per-year disparity audit by IMD decile under both suppression treatments |
| [`tab_moran.md`](../outputs/tables/tab_moran.md) | nb10 | Global Moran’s I by year and k, and local cluster counts |
| [`tab_forecast.md`](../outputs/tables/tab_forecast.md) | nb11 | Final tuning, 2026 forecast summary, flags by IMD decile and top local authorities |
| [`tab_flags_by_lad.md`](../outputs/tables/tab_flags_by_lad.md) | nb11 | Flagged areas by local authority, 2022 to 2025 and the 2026 forecast |
