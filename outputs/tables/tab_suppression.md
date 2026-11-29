# Sensitivity grid: suppression ceiling and target thresholds

## Target ranking under the suppression ceiling

The ceiling adds 2 judgments to each of the 323,807 missing band-year cells in the 810,120-cell universe, injecting 647,614 judgments against the computed residual of 316,048: an exact upper bound by construction of the suppression rule, not an estimate of hidden counts, and deliberately conservative at roughly twice the observed residual.

| Label year | Rate rank correlation | Top-decile overlap (Jaccard) | Shared areas of 3,376 |
|---|---|---|---|
| 2021 | 0.9892 | 0.9336 | 3,260 |
| 2022 | 0.9858 | 0.9336 | 3,260 |
| 2023 | 0.9898 | 0.9341 | 3,261 |
| 2024 | 0.9892 | 0.9182 | 3,232 |
| 2025 | 0.9919 | 0.9280 | 3,250 |

## Selected model under the suppression ceiling

The selected model is retrained and re-evaluated on the rebuilt ceiling panel, with features and labels both reconstructed from ceiling counts; deltas are ceiling minus primary. Deltas compare each scenario against its own labels; the overlap and correlation columns carry the robustness conclusion.

| Fold | Test year | Scenario | PR-AUC | ROC-AUC | KS | F1 at 3,376 flags | Brier |
|---|---|---|---|---|---|---|---|
| F1 | 2022 | Primary | 0.7244 | 0.9570 | 0.7826 | 0.6629 | 0.0616 |
| F1 | 2022 | Ceiling | 0.7314 | 0.9587 | 0.7918 | 0.6671 | 0.0616 |
| F2 | 2023 | Primary | 0.7219 | 0.9565 | 0.7873 | 0.6484 | 0.0498 |
| F2 | 2023 | Ceiling | 0.7310 | 0.9583 | 0.7896 | 0.6608 | 0.0491 |
| F3 | 2024 | Primary | 0.7306 | 0.9586 | 0.7938 | 0.6567 | 0.0472 |
| F3 | 2024 | Ceiling | 0.7409 | 0.9607 | 0.8029 | 0.6629 | 0.0462 |
| F4 | 2025 | Primary | 0.7477 | 0.9622 | 0.8018 | 0.6709 | 0.0448 |
| F4 | 2025 | Ceiling | 0.7529 | 0.9631 | 0.8047 | 0.6771 | 0.0442 |

| Fold | Flag overlap (Jaccard) | Score rank correlation |
|---|---|---|
| F1 | 0.9481 | 0.9959 |
| F2 | 0.9526 | 0.9969 |
| F3 | 0.9509 | 0.9970 |
| F4 | 0.9374 | 0.9968 |

Mean deltas, ceiling minus primary: PR-AUC +0.0079; ROC-AUC +0.0016; KS +0.0059; F1 at capacity +0.0073; Brier -0.0006.

## Threshold sensitivity for the selected model

Labels rebuilt on the primary data at the pinned counts: 1,688 areas, the ceiling of 5 percent of 33,755; 3,376 areas, approximately 10 percent; 6,751 areas, exactly 20 percent. The capacity flag matches each variant's count, so precision-based metrics share the variant's prevalence baseline.

| Fold | Test year | Threshold | Positives per cohort | PR-AUC | ROC-AUC | KS | F1 at capacity | Brier |
|---|---|---|---|---|---|---|---|---|
| F1 | 2022 | top 5 percent | 1,688 | 0.5979 | 0.9624 | 0.8129 | 0.5634 | 0.0420 |
| F1 | 2022 | top 10 percent | 3,376 | 0.7244 | 0.9570 | 0.7826 | 0.6629 | 0.0616 |
| F1 | 2022 | top 20 percent | 6,751 | 0.8386 | 0.9523 | 0.7633 | 0.7517 | 0.0841 |
| F2 | 2023 | top 5 percent | 1,688 | 0.6137 | 0.9641 | 0.8129 | 0.5829 | 0.0315 |
| F2 | 2023 | top 10 percent | 3,376 | 0.7219 | 0.9565 | 0.7873 | 0.6484 | 0.0498 |
| F2 | 2023 | top 20 percent | 6,751 | 0.8469 | 0.9562 | 0.7768 | 0.7612 | 0.0684 |
| F3 | 2024 | top 5 percent | 1,688 | 0.6273 | 0.9651 | 0.8194 | 0.5889 | 0.0282 |
| F3 | 2024 | top 10 percent | 3,376 | 0.7306 | 0.9586 | 0.7938 | 0.6567 | 0.0472 |
| F3 | 2024 | top 20 percent | 6,751 | 0.8525 | 0.9581 | 0.7852 | 0.7676 | 0.0669 |
| F4 | 2025 | top 5 percent | 1,688 | 0.6183 | 0.9663 | 0.8217 | 0.5812 | 0.0283 |
| F4 | 2025 | top 10 percent | 3,376 | 0.7477 | 0.9622 | 0.8018 | 0.6709 | 0.0448 |
| F4 | 2025 | top 20 percent | 6,751 | 0.8556 | 0.9588 | 0.7846 | 0.7692 | 0.0651 |
