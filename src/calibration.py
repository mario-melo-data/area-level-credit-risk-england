"""Cross-fitted Platt calibration and the shared fold pipeline."""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# The project-wide seed keeps every stochastic split reproducible.
from src.config import SEED


def make_lr_pipeline() -> Pipeline:
    """Standardised logistic regression with balanced class weights."""
    # The scaler sits inside the pipeline, so every fit sees training rows only.
    # Balanced weights counter the one-to-nine class imbalance without resampling.
    return Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(C=1.0, class_weight="balanced",
                                     solver="lbfgs", max_iter=1000)),
    ])


def base_score(model, X) -> np.ndarray:
    """Ranking score from a fitted model: margin if available, else probability."""
    # Linear models expose a margin; tree ensembles expose probabilities instead.
    if hasattr(model, "decision_function"):
        return np.asarray(model.decision_function(X), dtype=float)
    return np.asarray(model.predict_proba(X)[:, 1], dtype=float)


def calibration_splits(label_years, labels):
    """Yield fit and score indices: one split per training year, else stratified."""
    years = np.unique(label_years)
    if years.size > 1:
        # Year-preserving folds: each split scores exactly one training pair.
        for y in years:
            yield np.flatnonzero(label_years != y), np.flatnonzero(label_years == y)
    else:
        # A single training pair: stratified five-fold splitting within the pair.
        # Stratification keeps the ten percent prevalence in every split.
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
        for fit_idx, score_idx in skf.split(np.zeros(labels.size), labels):
            yield fit_idx, score_idx


def crossfit_platt(train, feature_cols, make_model):
    """Fit the base model and a Platt sigmoid from out-of-fold training scores."""
    # Work on plain arrays so the fits are independent of frame indexing.
    X = train[feature_cols].to_numpy(dtype=float)
    y = train["label"].to_numpy(dtype=int)
    label_years = train["label_year"].to_numpy(dtype=int)

    # Out-of-fold scores: every training row is scored by a model that never saw it.
    oof = np.full(y.size, np.nan)
    n_splits = 0
    for fit_idx, score_idx in calibration_splits(label_years, y):
        # A fresh pipeline per split keeps each fit inside its own portion.
        member = make_model().fit(X[fit_idx], y[fit_idx])
        oof[score_idx] = base_score(member, X[score_idx])
        n_splits += 1
    # Every training row must have received exactly one out-of-fold score.
    assert not np.isnan(oof).any(), "Out-of-fold scores incomplete"

    # Platt sigmoid: a logistic fit on the scores with negligible regularisation,
    # so it is the maximum likelihood sigmoid in effect across library versions.
    sigmoid = LogisticRegression(C=1e12, solver="lbfgs", max_iter=1000)
    sigmoid.fit(oof.reshape(-1, 1), y)

    # The deployed base model is refit on the full training data.
    base = make_model().fit(X, y)
    return base, sigmoid, oof, n_splits


def calibrated_probability(base, sigmoid, X) -> np.ndarray:
    """Map base-model scores through the fitted sigmoid."""
    # Score first, then squash: the sigmoid is monotone, so rankings are preserved.
    scores = base_score(base, np.asarray(X, dtype=float))
    return sigmoid.predict_proba(scores.reshape(-1, 1))[:, 1]