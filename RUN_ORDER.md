# Run order

Run the notebooks in `notebooks/` in this order, each with Restart Kernel and Run All Cells in the `ccj-env` kernel.

| Order | Notebook | Stage |
|---|---|---|
| 0 | `nb00_p0_environment_scaffold.ipynb` | Environment and scaffold (original one-time setup; skip in a cloned copy, see USER_GUIDE.md) |
| 1 | `nb01_p1_ingestion_provenance.ipynb` | Ingestion and provenance |
| 2 | `nb02_p2_validation_reconciliation.ipynb` | Validation and reconciliation |
| 3 | `nb03_p3_panel_target_features.ipynb` | Panel, target and features |
| 4 | `nb04_p4_folds_baselines_lr.ipynb` | Folds, baselines and Logistic Regression |
| 5 | `nb05_p5_challengers_tuning.ipynb` | Challenger models and tuning |
| 6 | `nb06_p6_selection_bootstrap.ipynb` | Selection and bootstrap intervals |
| 7 | `nb07_p7_sensitivity_suite.ipynb` | Sensitivity suite |
| 8 | `nb08_p8_explainability.ipynb` | Explainability |
| 9 | `nb09_p9_fairness_audit.ipynb` | Fairness and disparity audit |
| 10 | `nb10_p10_spatial_diagnostics.ipynb` | Spatial diagnostics |
| 11 | `nb11_p11_forecast.ipynb` | 2026 forecast |

Each notebook reads only what the earlier ones wrote, so the order matters.

For the original submission, `python -m src.appendix_builder` was then run from the repository root to build the code appendix and the manifest of derived files. It needs the derived files in `data/interim` and `data/processed`, so it only works after a full run.
