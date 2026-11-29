# Fairness and disparity audit

A disparity audit of the fitted system at the capacity threshold on out-of-fold predictions, not a legal fairness determination: deprivation is not a protected characteristic, 0.05 is a descriptive benchmark only, intervals are 95 percent bootstrap percentiles from 1,000 area resamples per test year, multiplicity is acknowledged and no significance claims are made, and the audit never entered model selection. Values pool the four test years; per-year values follow as stability evidence. The reference decile is sparse in positives, so the max-minus-min range across deciles is reported as the reference-free summary and carries the robust conclusion; in every defined replicate the reference true positive rate is zero, so each EOD interval reduces to the decile's own rate interval. Flags are held fixed at their deployed values throughout the resampling, so the intervals reflect composition uncertainty in the decile populations, not re-selection of the flagged set. The calibration companion figure shows the pooled observed rate sitting below the mean prediction in every decile, most in deciles 1 and 2, so the deprived-decile flag concentration coincides with over-prediction of those deciles' realised rates rather than under-prediction.

## Primary variant, pooled 2022 to 2025

| Decile | Areas | Positives | Flagged | Flag rate | TPR | SPD | EOD |
|---|---|---|---|---|---|---|---|
| 1 | 13,500 | 7,535 | 9,808 | 0.7265 | 0.8865 | +0.7265 (+0.7186 to +0.7340) | +0.8865 (+0.8800 to +0.8937) |
| 2 | 13,504 | 3,342 | 2,892 | 0.2142 | 0.5126 | +0.2142 (+0.2071 to +0.2211) | +0.5126 (+0.4957 to +0.5297) |
| 3 | 13,500 | 1,598 | 600 | 0.0444 | 0.2340 | +0.0444 (+0.0408 to +0.0478) | +0.2340 (+0.2140 to +0.2571) |
| 4 | 13,504 | 623 | 151 | 0.0112 | 0.1637 | +0.0112 (+0.0093 to +0.0130) | +0.1637 (+0.1369 to +0.1933) |
| 5 | 13,500 | 205 | 31 | 0.0023 | 0.1171 | +0.0023 (+0.0016 to +0.0031) | +0.1171 (+0.0764 to +0.1633) |
| 6 | 13,504 | 85 | 9 | 0.0007 | 0.0706 | +0.0007 (+0.0002 to +0.0011) | +0.0706 (+0.0218 to +0.1250) |
| 7 | 13,500 | 62 | 12 | 0.0009 | 0.1452 | +0.0009 (+0.0004 to +0.0014) | +0.1452 (+0.0698 to +0.2414) |
| 8 | 13,504 | 35 | 1 | 0.0001 | 0.0286 | +0.0001 (+0.0000 to +0.0002) | +0.0286 (+0.0000 to +0.0938) |
| 9 | 13,500 | 18 | 0 | 0.0000 | 0.0000 | +0.0000 (+0.0000 to +0.0000) | +0.0000 (+0.0000 to +0.0000) |
| 10 (reference) | 13,504 | 1 | 0 | 0.0000 | 0.0000 | +0.0000 (+0.0000 to +0.0000) | +0.0000 (+0.0000 to +0.0000) |

Reference-free ranges, max minus min across deciles: SPD 0.7265 (0.7186 to 0.7340); EOD 0.8865 (0.8800 to 0.8937). EOD replicates dropped for an empty reference: 391 of 1,000.

## Ceiling variant, pooled 2022 to 2025

| Decile | Areas | Positives | Flagged | Flag rate | TPR | SPD | EOD |
|---|---|---|---|---|---|---|---|
| 1 | 13,500 | 7,609 | 9,817 | 0.7272 | 0.8883 | +0.7272 (+0.7195 to +0.7348) | +0.8883 (+0.8815 to +0.8954) |
| 2 | 13,504 | 3,371 | 2,897 | 0.2145 | 0.5197 | +0.2145 (+0.2080 to +0.2215) | +0.5197 (+0.5030 to +0.5357) |
| 3 | 13,500 | 1,550 | 582 | 0.0431 | 0.2303 | +0.0431 (+0.0399 to +0.0465) | +0.2303 (+0.2093 to +0.2517) |
| 4 | 13,504 | 598 | 151 | 0.0112 | 0.1605 | +0.0112 (+0.0096 to +0.0130) | +0.1605 (+0.1296 to +0.1913) |
| 5 | 13,500 | 190 | 32 | 0.0024 | 0.1316 | +0.0024 (+0.0016 to +0.0032) | +0.1316 (+0.0864 to +0.1794) |
| 6 | 13,504 | 78 | 10 | 0.0007 | 0.0897 | +0.0007 (+0.0003 to +0.0012) | +0.0897 (+0.0350 to +0.1594) |
| 7 | 13,500 | 56 | 14 | 0.0010 | 0.1786 | +0.0010 (+0.0005 to +0.0016) | +0.1786 (+0.0810 to +0.2829) |
| 8 | 13,504 | 35 | 1 | 0.0001 | 0.0286 | +0.0001 (+0.0000 to +0.0002) | +0.0286 (+0.0000 to +0.0938) |
| 9 | 13,500 | 16 | 0 | 0.0000 | 0.0000 | +0.0000 (+0.0000 to +0.0000) | +0.0000 (+0.0000 to +0.0000) |
| 10 (reference) | 13,504 | 1 | 0 | 0.0000 | 0.0000 | +0.0000 (+0.0000 to +0.0000) | +0.0000 (+0.0000 to +0.0000) |

Reference-free ranges, max minus min across deciles: SPD 0.7272 (0.7195 to 0.7348); EOD 0.8883 (0.8815 to 0.8954). EOD replicates dropped for an empty reference: 346 of 1,000.

## Primary variant, per-year stability

| Decile | SPD 2022 | SPD 2023 | SPD 2024 | SPD 2025 | EOD 2022 | EOD 2023 | EOD 2024 | EOD 2025 |
|---|---|---|---|---|---|---|---|---|
| 1 | +0.7262 | +0.7505 | +0.7037 | +0.7256 | +0.8948 | n/a | n/a | n/a |
| 2 | +0.2201 | +0.1970 | +0.2207 | +0.2189 | +0.5247 | n/a | n/a | n/a |
| 3 | +0.0391 | +0.0394 | +0.0554 | +0.0439 | +0.2172 | n/a | n/a | n/a |
| 4 | +0.0095 | +0.0098 | +0.0157 | +0.0098 | +0.1569 | n/a | n/a | n/a |
| 5 | +0.0036 | +0.0021 | +0.0024 | +0.0012 | +0.1525 | n/a | n/a | n/a |
| 6 | +0.0006 | +0.0006 | +0.0012 | +0.0003 | +0.0556 | n/a | n/a | n/a |
| 7 | +0.0009 | +0.0009 | +0.0012 | +0.0006 | +0.1429 | n/a | n/a | n/a |
| 8 | +0.0003 | +0.0000 | +0.0000 | +0.0000 | +0.1000 | n/a | n/a | n/a |
| 9 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | n/a | n/a | n/a |

## Ceiling variant, per-year stability

| Decile | SPD 2022 | SPD 2023 | SPD 2024 | SPD 2025 | EOD 2022 | EOD 2023 | EOD 2024 | EOD 2025 |
|---|---|---|---|---|---|---|---|---|
| 1 | +0.7241 | +0.7508 | +0.7043 | +0.7295 | +0.8908 | n/a | n/a | n/a |
| 2 | +0.2230 | +0.1979 | +0.2210 | +0.2162 | +0.5343 | n/a | n/a | n/a |
| 3 | +0.0370 | +0.0373 | +0.0551 | +0.0430 | +0.2000 | n/a | n/a | n/a |
| 4 | +0.0104 | +0.0098 | +0.0154 | +0.0092 | +0.1644 | n/a | n/a | n/a |
| 5 | +0.0036 | +0.0024 | +0.0021 | +0.0015 | +0.1607 | n/a | n/a | n/a |
| 6 | +0.0009 | +0.0006 | +0.0012 | +0.0003 | +0.1250 | n/a | n/a | n/a |
| 7 | +0.0009 | +0.0015 | +0.0012 | +0.0006 | +0.1579 | n/a | n/a | n/a |
| 8 | +0.0003 | +0.0000 | +0.0000 | +0.0000 | +0.0909 | n/a | n/a | n/a |
| 9 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | n/a | n/a | n/a |

