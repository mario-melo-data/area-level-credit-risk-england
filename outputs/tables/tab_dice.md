# DiCE aggregate counterfactual scenarios

Scenarios describe area-level sensitivity only: which structural conditions would move an area across the capacity flag boundary for the fitted model. They are not individual recourse, and ecological inference to residents is not supported. Rows are labelled by role; area identifiers stay with the working file outside version control. Features vary within the observed ranges of the modelling data; population and geography are immutable by design of the feature set. Change magnitudes are large relative to plausible real-world movement: the scenarios measure how far the capacity boundary sits from each area in feature space, not achievable interventions. Counterfactual probabilities landing well past the boundary reflect the random generator, which returns satisfying points rather than minimal ones.

| Role | Direction | Current probability | Counterfactual probability | Principal changes |
|---|---|---|---|---|
| Cluster 1 medoid | enters the flagged set | 0.200 | 0.999 | crime_score +1.38; rate_t +0.0701 |
| Cluster 1 medoid | enters the flagged set | 0.200 | 0.999 | health_score +0.831; rate_t +0.0701 |
| Cluster 2 medoid | enters the flagged set | 0.005 | 0.988 | employment_score +0.652; rate_t +0.0889 |
| Cluster 2 medoid | enters the flagged set | 0.005 | 0.992 | education_score +25.2; rate_t +0.0889 |
| IMD decile 1 exemplar | leaves the flagged set | 0.636 | 0.291 | crime_score -2.46 |
| IMD decile 1 exemplar | leaves the flagged set | 0.636 | 0.072 | income_score +0.155; rate_t -0.0342 |
| IMD decile 2 exemplar | enters the flagged set | 0.218 | 0.999 | barriers_score +38.5; rate_t +0.0717 |
| IMD decile 2 exemplar | enters the flagged set | 0.218 | 0.999 | employment_score +0.336; rate_t +0.0717 |
| IMD decile 3 exemplar | enters the flagged set | 0.080 | 0.998 | employment_score +0.351; rate_t +0.0782 |
| IMD decile 3 exemplar | enters the flagged set | 0.080 | 0.998 | health_score -0.122; rate_t +0.0782 |
| IMD decile 4 exemplar | enters the flagged set | 0.033 | 0.997 | employment_score +0.491; rate_t +0.0821 |
| IMD decile 4 exemplar | enters the flagged set | 0.033 | 0.998 | rate_t +0.0821; income_score +0.031 |
| IMD decile 5 exemplar | enters the flagged set | 0.015 | 0.995 | barriers_score -4.21; rate_t +0.084 |
| IMD decile 5 exemplar | enters the flagged set | 0.015 | 0.993 | crime_score -0.579; rate_t +0.084 |
| IMD decile 6 exemplar | enters the flagged set | 0.008 | 0.995 | health_score -2.02; rate_t +0.0896 |
| IMD decile 6 exemplar | enters the flagged set | 0.008 | 0.994 | employment_score +0.293; rate_t +0.0896 |
| IMD decile 7 exemplar | enters the flagged set | 0.005 | 0.996 | education_score +63.4; rate_t +0.0936 |
| IMD decile 7 exemplar | enters the flagged set | 0.005 | 0.995 | barriers_score +8.24; rate_t +0.0936 |
| IMD decile 8 exemplar | enters the flagged set | 0.003 | 0.989 | living_env_score +41.2; rate_t +0.091 |
| IMD decile 8 exemplar | enters the flagged set | 0.003 | 0.992 | rate_t +0.091; income_score +0.061 |
| IMD decile 9 exemplar | enters the flagged set | 0.002 | 0.989 | barriers_score +8.04; rate_t +0.0949 |
| IMD decile 9 exemplar | enters the flagged set | 0.002 | 0.989 | rate_t +0.0949 |
| IMD decile 10 exemplar | enters the flagged set | 0.001 | 0.994 | crime_score +2.17; rate_t +0.0963 |
| IMD decile 10 exemplar | enters the flagged set | 0.001 | 0.980 | rate_t +0.0963; employment_score -0.022 |

## Aggregate change pattern

| Feature | Scenarios altering it | Median absolute change |
|---|---|---|
| rate_t | 23 | 0.0889 |
| income_score | 3 | 0.061 |
| employment_score | 6 | 0.343 |
| education_score | 2 | 44.3 |
| health_score | 3 | 0.831 |
| crime_score | 4 | 1.77 |
| barriers_score | 4 | 8.14 |
| living_env_score | 1 | 41.2 |
