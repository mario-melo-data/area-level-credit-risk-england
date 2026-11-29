# Data

The input datasets and intermediate data files are not stored in this repository. To run the pipeline, create the folder `data/raw` and place the nine input files below in it. The notebooks create `data/interim` and `data/processed` as they run; neither is ever committed.

## Registry Trust files (not publicly available)

Registry Trust supplied a bespoke extract of English consumer County Court Judgments for this study. It is aggregated to area, year and amount band, suppressed below three judgments per cell, with judgment values winsorised at the 99th percentile (a cap of £14,954), and it contains no personal data. It is not publicly available and is not redistributed here; anyone wishing to use comparable data should contact Registry Trust.

| File | Contents |
|---|---|
| `2020-2025-RTL-Inserted.csv` | Judgment counts and values by LSOA21 area, year and amount band (486,313 rows) |
| `2020-2025-RTL-Inserted_MetaData.csv` | Supplier description of the extract fields and filters |
| `2020-2025-RTL-Inserted_aggregatedData.csv` | Supplier totals by year and amount band, used for reconciliation |
| `2020-2025-RTL-Inserted_winsorisation.csv` | Supplier note on the value cap |
| `RT_Reconciliation_Pack.xlsx` | Reconciliation figures confirmed with Registry Trust |

## Public files

| File | Source |
|---|---|
| `File_1_IoD2025_Index_of_Multiple_Deprivation.xlsx` | Ministry of Housing, Communities and Local Government, [English indices of deprivation 2025](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025) |
| `File_5_IoD2025_Scores_for_the_Indices_of_Deprivation.xlsx` | Ministry of Housing, Communities and Local Government, [English indices of deprivation 2025](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025) |
| `LSOA_(2021)_EW_BSC_V4_to_Rural_Urban_Classification.csv` | Office for National Statistics, [Open Geography Portal](https://geoportal.statistics.gov.uk/): LSOA 2021 to Rural Urban Classification lookup with British National Grid centroids (`BNG_E`, `BNG_N`) |
| `lsoa_adult_population_2020_2025.csv` | Prepared by the author from ONS [Lower layer Super Output Area population estimates](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/datasets/lowersuperoutputareamidyearpopulationestimates) (see below) |

## Adult population file

`lsoa_adult_population_2020_2025.csv` holds one row for each of the 33,755 English LSOA21 areas and 13 columns: `lsoa21cd`, then `total_pop_YYYY` and `adult_pop_YYYY` for each year from 2020 to 2025, where adult means aged 18 and over. The 2020 and 2021 figures come from the Census 2021-rebased ONS single-year-of-age series, 2022 (revised) to 2024 from the November 2025 ONS edition, and 2025 carries forward the 2024 figures. The file was prepared before the notebook pipeline and verified on 25 June 2026 by exact recomputation from the ONS workbooks.

## Checksums

SHA-256 of the exact files used for the dissertation. A file with a different checksum is a different version, and results may differ.

| File | SHA-256 |
|---|---|
| `2020-2025-RTL-Inserted.csv` | `f46e2d4c8484958f76195b6311120ee4c044d526e85a13bb64c44f45514bcc7a` |
| `2020-2025-RTL-Inserted_MetaData.csv` | `b9b07d6f00a21368d4fb7f23e4cad2848a9a6ea923fe251a8e61fc1bd8281d6c` |
| `2020-2025-RTL-Inserted_aggregatedData.csv` | `406b07bcae7a0ee6d1955b83f740dd17f36f4fdc93d45a7d1c01498fe8c0048e` |
| `2020-2025-RTL-Inserted_winsorisation.csv` | `143cb51320c940f116a6dace9ffc89d1adf2063979bbf5cd56788003d57a450d` |
| `RT_Reconciliation_Pack.xlsx` | `dc7db695a2d39ef2ae5f3edd98ce9713d7adf0cdfe3b76669e92f517b7572915` |
| `File_1_IoD2025_Index_of_Multiple_Deprivation.xlsx` | `e2b10ed1b4d00c02cba12770a0d854b53f7ba7a103df8125744bedad4779866b` |
| `File_5_IoD2025_Scores_for_the_Indices_of_Deprivation.xlsx` | `b3bac2c344fb5392823b8daec21e55302102b172feab944f0d0ae3b1a54610a3` |
| `LSOA_(2021)_EW_BSC_V4_to_Rural_Urban_Classification.csv` | `c5c3f8188e45e439ee636af6a5e45d5407e5d1403890f64a9f3c7aa5272227fa` |
| `lsoa_adult_population_2020_2025.csv` | `8bf18051fb173c7d978b01042e2af11a76a3c2a12d4eca8a418f3daf662de175` |

## What the committed outputs contain

No data file is committed. The tables and figures in `outputs/` are aggregates or model outputs, with three kinds of area-level content: `fig_lisa.png` and `fig_forecast.png` plot individual areas as points on a map (residual clusters and 2026 forecast flags), the nb03 spot-check prints recorded yearly counts for five areas to show the panel matches the extract, and `tab_forecast.md` and `tab_flags_by_lad.md` count flagged areas by named local authority. Area-level predictions, flag lists and attributions are written only to `data/processed`, which is never committed.
