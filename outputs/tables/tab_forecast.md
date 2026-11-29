# 2026 forecast artefact

A deployment illustration of the selected pipeline, explicitly not part of the evaluation: the 2026 outcome is unobservable within the submission window and no accuracy claim is possible or made. The tuning protocol was re-run on all pairs with P5 as the inner holdout and the chosen setting carried the highest holdout PR-AUC; out-of-fold scores were generated across all five pairs by training-only cross-fitting, the Platt sigmoid was fitted on those scores, the base model was refit on all pairs at the chosen setting, and the sigmoid was applied to the 2025-feature scores to produce the calibrated 2026 probabilities. The area-level forecast file stays outside version control; this table is aggregate only. The four tuning candidates are separated only beyond the fourth decimal on the holdout, with C = 0.01 the strict maximum; the operating capacity equals one decile's size, so the share-of-flags and share-of-decile columns coincide at the printed precision.

## Inner-holdout tuning

| C | Holdout PR-AUC on P5 | Chosen |
|---|---|---|
| 0.01 | 0.7477 | yes |
| 0.1 | 0.7477 |  |
| 1.0 | 0.7477 |  |
| 10.0 | 0.7477 |  |

## Forecast summary

| Areas scored | Flags | Threshold probability | Mean probability | Median probability |
|---|---|---|---|---|
| 33,755 | 3,376 | 0.5515 | 0.1352 | 0.0121 |

## 2026 flags by IMD decile

| Decile | Flags | Share of flags | Share of decile |
|---|---|---|---|
| 1 | 2,411 | 71.4% | 71.4% |
| 2 | 760 | 22.5% | 22.5% |
| 3 | 159 | 4.7% | 4.7% |
| 4 | 40 | 1.2% | 1.2% |
| 5 | 5 | 0.1% | 0.1% |
| 6 | 1 | 0.0% | 0.0% |
| 7 | 0 | 0.0% | 0.0% |
| 8 | 0 | 0.0% | 0.0% |
| 9 | 0 | 0.0% | 0.0% |
| 10 | 0 | 0.0% | 0.0% |

## Top local authorities by 2026 forecast flags

| Local authority | Flags |
|---|---|
| Birmingham | 250 |
| Manchester | 114 |
| Leeds | 88 |
| Liverpool | 85 |
| Enfield | 82 |
| Bradford | 71 |
| Kingston upon Hull, City of | 63 |
| Barking and Dagenham | 55 |
| Doncaster | 55 |
| Sheffield | 54 |

Continuity with the 2025 flags: 2,611 of 3,376 areas are flagged in both years, a descriptive overlap of 77.3%; the 2026 set is a forecast and the overlap carries no accuracy meaning.

