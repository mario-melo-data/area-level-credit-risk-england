"""Panel and target construction shared by the modelling notebooks."""

import pandas as pd

# Panel years: the six delivered judgment years.
YEARS = list(range(2020, 2026))

# Positive count per cohort: ceiling of 33,755 times 0.1, so prevalence is approximately 10 percent.
N_POSITIVE = 3_376

# The seven deprivation domain scores used as model features.
SCORE_COLS = [
    "income_score", "employment_score", "education_score", "health_score",
    "crime_score", "barriers_score", "living_env_score",
]


# Model features observed at year T: the per-capita rate and the domain scores.
FEATURE_COLS = ["rate_t", *SCORE_COLS]

# Feature-label pairs: each maps its feature year to its label year.
PAIRS = {
    "P1": (2020, 2021), "P2": (2021, 2022), "P3": (2022, 2023),
    "P4": (2023, 2024), "P5": (2024, 2025),
}

# Expanding walk-forward folds: the training pairs and the single test pair.
FOLDS = {
    "F1": (["P1"], "P2"),
    "F2": (["P1", "P2"], "P3"),
    "F3": (["P1", "P2", "P3"], "P4"),
    "F4": (["P1", "P2", "P3", "P4"], "P5"),
}

def area_year_counts(band_rows: pd.DataFrame) -> pd.DataFrame:
    """Sum band-level judgment counts to one count per area and year."""
    # Collapse the four amount bands so each area-year holds a single judgment count.
    return (band_rows.groupby(["lsoa21cd", "insertedDate"], as_index=False)["ccjCount"].sum()
            .rename(columns={"insertedDate": "year", "ccjCount": "ccj_count"}))


def build_panel(counts: pd.DataFrame, pop: pd.DataFrame, scores: pd.DataFrame) -> pd.DataFrame:
    """Build the full-universe area-year panel with per-capita rates and features."""
    # Expand to every area in every year, so area-years absent from the extract hold zero.
    universe = sorted(pop["lsoa21cd"])
    full = pd.MultiIndex.from_product([universe, YEARS], names=["lsoa21cd", "year"]).to_frame(index=False)
    # A left merge keeps all area-years; absences arrive as missing counts.
    panel = full.merge(counts, on=["lsoa21cd", "year"], how="left")
    # Missing counts are observed zeros under the delivered extract.
    panel["ccj_count"] = panel["ccj_count"].fillna(0).astype("int64")

    # Reshape the wide population file to one adult count per area and year.
    adult = pop.melt(id_vars="lsoa21cd", value_vars=[f"adult_pop_{y}" for y in YEARS],
                     var_name="year", value_name="adult_pop")
    # Recover the year from the column name suffix.
    adult["year"] = adult["year"].str.slice(-4).astype(int)
    # Attach the year-matched adult denominator.
    panel = panel.merge(adult, on=["lsoa21cd", "year"], how="left")

    # Per-capita rate: judgments per adult in the same year.
    panel["rate"] = panel["ccj_count"] / panel["adult_pop"]

    # Attach the seven deprivation domain scores as static structural context.
    panel = panel.merge(scores, on="lsoa21cd", how="left")
    # Fixed ordering keeps every later selection and save deterministic.
    return panel.sort_values(["year", "lsoa21cd"], ignore_index=True)


def label_top_decile(panel: pd.DataFrame, label_year: int, n_positive: int = N_POSITIVE) -> pd.DataFrame:
    """Label top-decile membership of the within-year rate distribution."""
    # Restrict to the label year, since labels may use outcome-year data.
    year_slice = panel.loc[panel["year"] == label_year, ["lsoa21cd", "rate"]]
    # Deterministic decile boundary: rank by rate, ties broken by area code.
    ordered = year_slice.sort_values(["rate", "lsoa21cd"], ascending=[False, True])
    # The top set holds exactly the fixed positive count.
    top = set(ordered["lsoa21cd"].head(n_positive))
    # Return one binary label per area, sorted by code for stable joins.
    return (year_slice.assign(label=year_slice["lsoa21cd"].isin(top).astype("int64"))
            [["lsoa21cd", "label"]].sort_values("lsoa21cd", ignore_index=True))


def build_pair(panel: pd.DataFrame, feature_year: int) -> pd.DataFrame:
    """Join features observed at year T to the label at year T plus one."""
    # Features come from year T only: the per-capita rate and the domain scores.
    feats = (panel.loc[panel["year"] == feature_year, ["lsoa21cd", "rate", *SCORE_COLS]]
             .rename(columns={"rate": "rate_t"}))
    # The label comes from year T plus one only, so the pair is leakage safe.
    pair = feats.merge(label_top_decile(panel, feature_year + 1), on="lsoa21cd", how="left")
    # Record both years so every pair is self-describing.
    pair.insert(1, "feature_year", feature_year)
    pair.insert(2, "label_year", feature_year + 1)
    return pair.sort_values("lsoa21cd", ignore_index=True)