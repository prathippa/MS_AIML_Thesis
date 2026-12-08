"""
ece_bins.py
-----------
Expected calibration error and reliability diagrams with consistent bin edges. This is the
convention used for every ECE value and reliability diagram reported in the thesis.

Why this module exists. The frozen pipeline module `calibration.py` builds its ten bin edges
with numpy.linspace. Three of those edges (0.3, 0.6 and 0.7) come out one ulp above their
decimal values, so a stated confidence of exactly 0.30, 0.60 or 0.70 is counted in the bin
below. Here every bin is [lo, hi), and a confidence of 1.0 joins the top bin. The check was
first reported in `analysis/posthoc_v16.py`, whose `ece_consistent` gives the same values.

`calibration.py` is hashed into each study's code freeze, so it is not edited. Its values stay
in the sealed stage files `results/<study>/calibration.json` and in
`results/<study>/report/study_report.md`, which are kept as the audit trail of the original
run. The analysis scripts that produce the thesis tables and figures (`analysis/posthoc.py`,
`analysis/supplementary.py`, `analysis/thesis_claims.py`) use this module instead.
Brier scores do not depend on binning and still come from `calibration.py`.
"""
from __future__ import annotations

import os

import numpy as np


def bin_index(conf, n_bins: int = 10) -> np.ndarray:
    """Bin of each confidence; every bin is closed below and open above, and 1.0 joins the top bin."""
    c = np.asarray(conf, dtype=float)
    if not isinstance(n_bins, int) or n_bins < 1:
        raise ValueError("Positive n_bins required")
    if c.ndim != 1 or not np.isfinite(c).all() or ((c < 0) | (c > 1)).any():
        raise ValueError("Finite probabilities in [0,1] required")
    return np.minimum(np.floor(np.round(c * n_bins, 9)).astype(int), n_bins - 1)


def _arrays(conf, correct):
    c = np.asarray(conf, dtype=float)
    y = np.asarray(correct, dtype=float)
    if c.shape != y.shape or c.ndim != 1:
        raise ValueError("Aligned one-dimensional inputs required")
    return c, y


def ece(conf, correct, n_bins: int = 10) -> float:
    """Expected calibration error over equal-width bins with consistent edges."""
    c, y = _arrays(conf, correct)
    if len(c) == 0:
        return float("nan")
    idx = bin_index(c, n_bins)
    total = 0.0
    for b in range(n_bins):
        m = idx == b
        if m.any():
            total += m.mean() * abs(y[m].mean() - c[m].mean())
    return float(total)


def reliability_curve(conf, correct, n_bins: int = 10) -> dict:
    """Per-bin mean confidence, accuracy and count, with the same edges as `ece`."""
    c, y = _arrays(conf, correct)
    idx = bin_index(c, n_bins)
    bins = []
    for b in range(n_bins):
        m = idx == b
        bins.append({
            "bin_lo": b / n_bins,
            "bin_hi": (b + 1) / n_bins,
            "count": int(m.sum()),
            "mean_confidence": float(c[m].mean()) if m.any() else None,
            "accuracy": float(y[m].mean()) if m.any() else None,
        })
    return {"n_bins": n_bins, "bins": bins}


def bootstrap_ece_ci(conf, correct, n_boot=2000, alpha=0.05, seed=7, n_bins=10):
    """(point, lo, hi) for ECE, resampling (confidence, label) pairs exactly as
    calibration.bootstrap_metric_ci does, so only the binning differs."""
    c, y = _arrays(conf, correct)
    n = len(c)
    if n == 0:
        return 0.0, 0.0, 0.0
    rng = np.random.default_rng(seed)
    point = ece(c, y, n_bins)
    boots = np.empty(n_boot)
    for b in range(n_boot):
        i = rng.integers(0, n, n)
        boots[b] = ece(c[i], y[i], n_bins)
    lo, hi = np.percentile(boots, [100 * alpha / 2, 100 * (1 - alpha / 2)])
    return float(point), float(lo), float(hi)


def plot_reliability(conf, correct, path, calibrated=None, nbins=10):
    """Reliability diagram, raw and (optionally) calibrated. Same layout as
    reporting.plot_reliability, with consistent bin edges."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fig, ax = plt.subplots(figsize=(5.5, 5.5))
    ax.plot([0, 1], [0, 1], "--", color="gray", label="perfect calibration")

    def pts(c):
        rc = reliability_curve(c, correct, nbins)["bins"]
        return ([b["mean_confidence"] for b in rc if b["count"]],
                [b["accuracy"] for b in rc if b["count"]])

    xr, yr = pts(conf)
    ax.plot(xr, yr, "o-", label=f"raw (ECE={ece(conf, correct, nbins):.3f})")
    if calibrated is not None:
        xc, yc = pts(calibrated)
        ax.plot(xc, yc, "s-", label=f"calibrated (ECE={ece(calibrated, correct, nbins):.3f})")
    ax.set_xlabel("Mean predicted confidence")
    ax.set_ylabel("Empirical accuracy")
    ax.set_title("Reliability diagram (RQ2)")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path
