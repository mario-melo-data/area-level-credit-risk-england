"""Evaluation metrics shared by the modelling notebooks."""

import numpy as np


def brier_score(y_true, prob) -> float:
    """Mean squared difference between outcomes and predicted probabilities."""
    # Cast both inputs to float arrays so the arithmetic is exact and vectorised.
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(prob, dtype=float)
    # Lower is better; zero is a perfect probability forecast.
    return float(np.mean((p - y) ** 2))


def _block_rates(y_true, scores):
    """Cumulative true and false positives at each distinct descending score."""
    y = np.asarray(y_true, dtype=float)
    s = np.asarray(scores, dtype=float)
    # A stable descending sort keeps tied scores adjacent in a single block.
    order = np.argsort(-s, kind="mergesort")
    y_sorted, s_sorted = y[order], s[order]
    # Tied scores share a threshold, so evaluate at the last index of each block.
    idx = np.r_[np.where(np.diff(s_sorted))[0], y.size - 1]
    # Cumulative positives up to each threshold give the confusion counts.
    tp = np.cumsum(y_sorted)[idx]
    fp = (idx + 1) - tp
    # Totals are returned as well, so callers can form rates.
    return tp, fp, y.sum(), y.size - y.sum()


def pr_auc(y_true, scores) -> float:
    """Average precision over descending score thresholds, ties respected."""
    tp, fp, n_pos, _ = _block_rates(y_true, scores)
    # Precision and recall at each threshold block.
    precision = tp / (tp + fp)
    recall = tp / n_pos
    # Average precision: precision weighted by the recall gained at each block.
    return float(np.sum(np.diff(np.r_[0.0, recall]) * precision))


def ks_statistic(y_true, scores) -> float:
    """Maximum separation of the true and false positive rates."""
    tp, fp, n_pos, n_neg = _block_rates(y_true, scores)
    # The largest vertical gap between the two cumulative rates.
    return float(np.max(tp / n_pos - fp / n_neg))


def capacity_flag(codes, scores, k) -> np.ndarray:
    """Flag the k highest scores, ties broken by ascending area code."""
    # Fixed-width unicode codes sort lexicographically, matching the label rule.
    codes_arr = np.asarray(codes, dtype="U")
    scores_arr = np.asarray(scores, dtype=float)
    # The last lexsort key is primary: score descending, then code ascending.
    order = np.lexsort((codes_arr, -scores_arr))
    # Exactly k areas receive the flag; all others stay zero.
    flag = np.zeros(scores_arr.size, dtype="int64")
    flag[order[:k]] = 1
    return flag


def f1_at_flag(y_true, flag) -> float:
    """F1 score of a binary flag against the outcome labels."""
    y = np.asarray(y_true, dtype=int)
    f = np.asarray(flag, dtype=int)
    # Confusion counts of the flag against the labels.
    tp = int(((y == 1) & (f == 1)).sum())
    fp = int(((y == 0) & (f == 1)).sum())
    fn = int(((y == 1) & (f == 0)).sum())
    # Harmonic mean of precision and recall in a single expression.
    return float(2 * tp / (2 * tp + fp + fn))