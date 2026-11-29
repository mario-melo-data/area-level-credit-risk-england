# Spatial diagnostics: Moran's I on out-of-fold residuals

Global Moran's I on the selected model's out-of-fold residuals, observed label minus calibrated probability, per test year: row-standardised k-nearest-neighbour weights on British National Grid centroids, permutation inference with 999 permutations, k = 10 with sensitivity at 5 and 20. The diagnostics sit beside a temporal validation design; they test residual spatial dependence, not spatial transfer. Local Moran clusters are reported conditional on the significant global statistics, with false discovery rate control at 0.05 across the local tests, and localise residual dependence without establishing spatial regimes. Permutation p-values floor at 0.001 under 999 permutations, so the significant-cluster counts are sensitive to the permutation resolution and are read as diagnostic localisation rather than exact prevalence. Positive residual autocorrelation at every year and k means area-resampling bootstrap intervals reported earlier may be optimistic, and this is recorded as a limitation.

## Global Moran's I

| k | Test year | Moran's I | Expected I | Permutation p |
|---|---|---|---|---|
| 5 | 2022 | 0.1284 | -0.00003 | 0.001 |
| 5 | 2023 | 0.1324 | -0.00003 | 0.001 |
| 5 | 2024 | 0.0869 | -0.00003 | 0.001 |
| 5 | 2025 | 0.0872 | -0.00003 | 0.001 |
| 10 | 2022 | 0.1161 | -0.00003 | 0.001 |
| 10 | 2023 | 0.1135 | -0.00003 | 0.001 |
| 10 | 2024 | 0.0750 | -0.00003 | 0.001 |
| 10 | 2025 | 0.0776 | -0.00003 | 0.001 |
| 20 | 2022 | 0.0980 | -0.00003 | 0.001 |
| 20 | 2023 | 0.0998 | -0.00003 | 0.001 |
| 20 | 2024 | 0.0603 | -0.00003 | 0.001 |
| 20 | 2025 | 0.0685 | -0.00003 | 0.001 |

## Local Moran cluster counts, k = 10, FDR 0.05

| Test year | High-high | Low-high | Low-low | High-low |
|---|---|---|---|---|
| 2022 | 276 | 82 | 644 | 478 |
| 2023 | 597 | 558 | 340 | 65 |
| 2024 | 307 | 178 | 454 | 156 |
| 2025 | 260 | 147 | 238 | 104 |

