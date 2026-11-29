# Model comparison with confidence intervals

## Walk-forward results, 95 percent bootstrap intervals from 1,000 area resamples per test year

| Fold | Test year | Model | PR-AUC | ROC-AUC | KS | F1 at 3,376 flags | Brier |
|---|---|---|---|---|---|---|---|
| F1 | 2022 | LR | 0.7244 (0.7103 to 0.7392) | 0.9570 (0.9545 to 0.9594) | 0.7826 | 0.6629 | 0.0616 (0.0599 to 0.0635) |
| F1 | 2022 | Random Forest | 0.6906 (0.6739 to 0.7060) | 0.9549 (0.9524 to 0.9573) | 0.7874 | 0.6534 | 0.0576 (0.0560 to 0.0592) |
| F1 | 2022 | XGBoost | 0.7159 (0.6999 to 0.7313) | 0.9571 (0.9547 to 0.9595) | 0.7853 | 0.6656 | 0.0622 (0.0607 to 0.0636) |
| F1 | 2022 | LightGBM | 0.6471 (0.6308 to 0.6632) | 0.9532 (0.9506 to 0.9556) | 0.7893 | 0.6348 | 0.0647 (0.0632 to 0.0662) |
| F2 | 2023 | LR | 0.7219 (0.7066 to 0.7375) | 0.9565 (0.9539 to 0.9590) | 0.7873 | 0.6484 | 0.0498 (0.0482 to 0.0513) |
| F2 | 2023 | Random Forest | 0.7169 (0.7025 to 0.7318) | 0.9560 (0.9535 to 0.9584) | 0.7912 | 0.6517 | 0.0492 (0.0476 to 0.0508) |
| F2 | 2023 | XGBoost | 0.7237 (0.7080 to 0.7390) | 0.9574 (0.9550 to 0.9598) | 0.7898 | 0.6567 | 0.0499 (0.0486 to 0.0513) |
| F2 | 2023 | LightGBM | 0.7074 (0.6915 to 0.7251) | 0.9557 (0.9531 to 0.9582) | 0.7857 | 0.6549 | 0.0508 (0.0494 to 0.0521) |
| F3 | 2024 | LR | 0.7306 (0.7157 to 0.7456) | 0.9586 (0.9565 to 0.9610) | 0.7938 | 0.6567 | 0.0472 (0.0457 to 0.0485) |
| F3 | 2024 | Random Forest | 0.7358 (0.7207 to 0.7511) | 0.9605 (0.9582 to 0.9627) | 0.7958 | 0.6700 | 0.0478 (0.0464 to 0.0492) |
| F3 | 2024 | XGBoost | 0.7296 (0.7158 to 0.7440) | 0.9594 (0.9572 to 0.9614) | 0.7967 | 0.6629 | 0.0512 (0.0500 to 0.0525) |
| F3 | 2024 | LightGBM | 0.7074 (0.6912 to 0.7234) | 0.9586 (0.9562 to 0.9608) | 0.7953 | 0.6608 | 0.0523 (0.0510 to 0.0536) |
| F4 | 2025 | LR | 0.7477 (0.7345 to 0.7609) | 0.9622 (0.9601 to 0.9642) | 0.8018 | 0.6709 | 0.0448 (0.0434 to 0.0462) |
| F4 | 2025 | Random Forest | 0.7747 (0.7620 to 0.7873) | 0.9660 (0.9640 to 0.9682) | 0.8125 | 0.6937 | 0.0443 (0.0429 to 0.0456) |
| F4 | 2025 | XGBoost | 0.7535 (0.7395 to 0.7683) | 0.9634 (0.9612 to 0.9655) | 0.8043 | 0.6783 | 0.0477 (0.0465 to 0.0490) |
| F4 | 2025 | LightGBM | 0.7376 (0.7222 to 0.7523) | 0.9627 (0.9606 to 0.9649) | 0.8067 | 0.6700 | 0.0481 (0.0468 to 0.0494) |

## Mean across folds

| Model | Mean PR-AUC | Mean ROC-AUC | Mean KS | Mean F1 at 3,376 flags | Mean Brier |
|---|---|---|---|---|---|
| LR | 0.7311 (0.7236 to 0.7387) | 0.9586 (0.9574 to 0.9598) | 0.7914 | 0.6597 | 0.0508 (0.0500 to 0.0516) |
| Random Forest | 0.7295 (0.7223 to 0.7369) | 0.9593 (0.9582 to 0.9606) | 0.7967 | 0.6672 | 0.0497 (0.0490 to 0.0505) |
| XGBoost | 0.7307 (0.7231 to 0.7385) | 0.9593 (0.9581 to 0.9604) | 0.7940 | 0.6659 | 0.0528 (0.0521 to 0.0534) |
| LightGBM | 0.6999 (0.6926 to 0.7079) | 0.9576 (0.9564 to 0.9587) | 0.7942 | 0.6551 | 0.0539 (0.0533 to 0.0546) |

Intervals cover PR-AUC, ROC-AUC and Brier; KS and F1 are reported as points. Mean intervals pair the same replicate across the four folds.

## Selection

Selection rule: candidates within 5 percent of the lowest mean Brier are eligible; among the eligible, the highest mean walk-forward PR-AUC is selected; ties resolve to fewer tuned settings, then the simpler model class.

Lowest mean Brier 0.0497; eligibility band 0.0522. Eligible: LR, Random Forest. Excluded: XGBoost by 0.0005; LightGBM by 0.0017.

Selected: LR, mean PR-AUC 0.7311 against 0.7295 (Random Forest).

Chosen settings carried forward: F1 C 0.1; F2 C 10.0; F3 C 10.0; F4 C 0.01.

Operating threshold: the top 3,376 areas per test year by calibrated probability; the flag lists are saved for the audit stages.
