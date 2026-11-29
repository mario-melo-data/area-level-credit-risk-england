"""Spatial diagnostic helpers: nearest-neighbour weights and Moran's I."""

import numpy as np
from libpysal.weights import KNN


def knn_row_standardised(coords, k):
    """Row-standardised k-nearest-neighbour weights on projected coordinates.

    Neighbours are found by Euclidean distance on the supplied coordinate
    array, self-neighbours are excluded by construction, and every row of
    the weights matrix is standardised to sum to one.
    """
    w = KNN.from_array(coords, k=k)
    # Row-standardisation: each area's weights sum to one.
    w.transform = "R"
    return w


def moran_i(z, w):
    """Global Moran's I computed directly from the sparse weights matrix.

    Uses the standard formula on mean-centred values, so the result can be
    checked against library output without sharing any code path with it.
    """
    zc = np.asarray(z, dtype=float)
    zc = zc - zc.mean()
    W = w.sparse
    # The spatial cross-product against the plain sum of squares.
    num = float(zc @ (W @ zc))
    den = float((zc * zc).sum())
    s0 = float(W.sum())
    return (len(zc) / s0) * (num / den)