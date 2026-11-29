# Challenger model comparison

## Walk-forward results

| Fold | Test year | Model | PR-AUC | ROC-AUC | KS | F1 at 3,376 flags | Brier |
|---|---|---|---|---|---|---|---|
| F1 | 2022 | LR | 0.7244 | 0.9570 | 0.7826 | 0.6629 | 0.0616 |
| F1 | 2022 | Random Forest | 0.6906 | 0.9549 | 0.7874 | 0.6534 | 0.0576 |
| F1 | 2022 | XGBoost | 0.7159 | 0.9571 | 0.7853 | 0.6656 | 0.0622 |
| F1 | 2022 | LightGBM | 0.6471 | 0.9532 | 0.7893 | 0.6348 | 0.0647 |
| F2 | 2023 | LR | 0.7219 | 0.9565 | 0.7873 | 0.6484 | 0.0498 |
| F2 | 2023 | Random Forest | 0.7169 | 0.9560 | 0.7912 | 0.6517 | 0.0492 |
| F2 | 2023 | XGBoost | 0.7237 | 0.9574 | 0.7898 | 0.6567 | 0.0499 |
| F2 | 2023 | LightGBM | 0.7074 | 0.9557 | 0.7857 | 0.6549 | 0.0508 |
| F3 | 2024 | LR | 0.7306 | 0.9586 | 0.7938 | 0.6567 | 0.0472 |
| F3 | 2024 | Random Forest | 0.7358 | 0.9605 | 0.7958 | 0.6700 | 0.0478 |
| F3 | 2024 | XGBoost | 0.7296 | 0.9594 | 0.7967 | 0.6629 | 0.0512 |
| F3 | 2024 | LightGBM | 0.7074 | 0.9586 | 0.7953 | 0.6608 | 0.0523 |
| F4 | 2025 | LR | 0.7477 | 0.9622 | 0.8018 | 0.6709 | 0.0448 |
| F4 | 2025 | Random Forest | 0.7747 | 0.9660 | 0.8125 | 0.6937 | 0.0443 |
| F4 | 2025 | XGBoost | 0.7535 | 0.9634 | 0.8043 | 0.6783 | 0.0477 |
| F4 | 2025 | LightGBM | 0.7376 | 0.9627 | 0.8067 | 0.6700 | 0.0481 |

## Mean across folds

| Model | Mean PR-AUC | Mean ROC-AUC | Mean KS | Mean F1 at 3,376 flags | Mean Brier |
|---|---|---|---|---|---|
| LR | 0.7311 | 0.9586 | 0.7914 | 0.6597 | 0.0508 |
| Random Forest | 0.7295 | 0.9593 | 0.7967 | 0.6672 | 0.0497 |
| XGBoost | 0.7307 | 0.9593 | 0.7940 | 0.6659 | 0.0528 |
| LightGBM | 0.6999 | 0.9576 | 0.7942 | 0.6551 | 0.0539 |

Selection, with bootstrap uncertainty on these means, follows at the selection stage; the per-fold rows carry the full metric set.
