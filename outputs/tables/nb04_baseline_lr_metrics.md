# Baseline and logistic regression metrics

## Walk-forward results

| Fold | Test year | Model | PR-AUC | ROC-AUC | KS | F1 at 3,376 flags | Brier |
|---|---|---|---|---|---|---|---|
| F1 | 2022 | Persistence | 0.7108 | 0.9540 | 0.7783 | 0.6508 | - |
| F1 | 2022 | LR calibrated | 0.7244 | 0.9570 | 0.7828 | 0.6623 | 0.0617 |
| F2 | 2023 | Persistence | 0.6982 | 0.9513 | 0.7691 | 0.6371 | - |
| F2 | 2023 | LR calibrated | 0.7219 | 0.9565 | 0.7873 | 0.6484 | 0.0497 |
| F3 | 2024 | Persistence | 0.7031 | 0.9522 | 0.7718 | 0.6407 | - |
| F3 | 2024 | LR calibrated | 0.7306 | 0.9586 | 0.7937 | 0.6567 | 0.0472 |
| F4 | 2025 | Persistence | 0.7132 | 0.9549 | 0.7761 | 0.6493 | - |
| F4 | 2025 | LR calibrated | 0.7477 | 0.9623 | 0.8023 | 0.6700 | 0.0448 |

PR-AUC baseline at the 10 percent prevalence is 0.100. The persistence score is a rate, not a probability, so the Brier score applies to the model only.

## Calibration effect

| Fold | Brier before | Brier after | Reduction |
|---|---|---|---|
| F1 | 0.1459 | 0.0617 | 0.0842 |
| F2 | 0.0907 | 0.0497 | 0.0409 |
| F3 | 0.1132 | 0.0472 | 0.0661 |
| F4 | 0.1003 | 0.0448 | 0.0556 |
