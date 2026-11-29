"""Disparity-audit helpers: per-decile counts and difference metrics."""

import numpy as np
import pandas as pd


def group_counts(frame):
    """Per-decile counts from a frame with imd_decile, label and flag columns.

    Returns one row per decile with the group size, the observed positives,
    the flagged count and the true positives, flagged areas that are positive.
    """
    # True positives are computed row-wise before grouping, keeping the
    # aggregation a plain sum with no per-group callables.
    tp = ((frame["flag"] == 1) & (frame["label"] == 1)).astype(int)
    out = (frame.assign(true_pos=tp)
           .groupby("imd_decile", sort=True)
           .agg(size=("label", "size"), positives=("label", "sum"),
                flagged=("flag", "sum"), true_pos=("true_pos", "sum"))
           .reset_index())
    return out


def disparity_table(counts, reference=10):
    """Flag rates, true positive rates and differences against the reference decile.

    Statistical Parity Difference is the decile flag rate minus the reference
    flag rate; Equal Opportunity Difference is the decile true positive rate
    minus the reference true positive rate. Rates with empty support are NaN.
    """
    t = counts.copy()
    # Flag rate: share of the decile's areas that the model flags.
    t["flag_rate"] = t["flagged"] / t["size"]
    # True positive rate: share of the decile's actual positives that are flagged.
    t["tpr"] = np.where(t["positives"] > 0, t["true_pos"] / np.maximum(t["positives"], 1), np.nan)
    ref = t.loc[t["imd_decile"] == reference]
    assert len(ref) == 1, "Reference decile missing from the counts"
    ref_fr = float(ref["flag_rate"].iloc[0])
    ref_tpr = float(ref["tpr"].iloc[0])
    # Differences against the fixed reference decile.
    t["spd"] = t["flag_rate"] - ref_fr
    t["eod"] = t["tpr"] - ref_tpr
    return t