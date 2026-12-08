import numpy as np
import pytest

from calibration import bootstrap_metric_ci, ece as pipeline_ece
from analysis.ece_bins import bin_index, bootstrap_ece_ci, ece, reliability_curve
from analysis.posthoc_v16 import ece_consistent


def test_decimal_confidences_fall_in_their_own_bin():
    values = [0.0, 0.1, 0.29, 0.3, 0.31, 0.6, 0.7, 0.99, 1.0]
    assert bin_index(values).tolist() == [0, 1, 2, 3, 3, 6, 7, 9, 9]


def test_matches_posthoc_v16_check():
    rng = np.random.default_rng(0)
    conf = np.round(rng.uniform(0, 1, 300), 1)  # many values sit exactly on an edge
    y = rng.integers(0, 2, 300)
    assert abs(ece(conf, y) - ece_consistent(conf, y)) < 1e-12


def test_matches_pipeline_away_from_edges():
    conf = [0.05, 0.15, 0.25, 0.35, 0.85, 0.95]
    y = [0, 0, 1, 0, 1, 1]
    assert abs(ece(conf, y) - pipeline_ece(conf, y)) < 1e-12


def test_edge_mass_is_not_merged_into_the_bin_below():
    conf = [0.3] * 4 + [0.25] * 4
    y = [1, 1, 1, 1, 0, 0, 0, 0]
    assert abs(pipeline_ece(conf, y) - 0.225) < 1e-9
    assert abs(ece(conf, y) - 0.475) < 1e-9


def test_reliability_curve_uses_the_same_bins():
    conf = [0.3, 0.3, 0.25, 1.0]
    y = [1, 0, 0, 1]
    bins = reliability_curve(conf, y)["bins"]
    assert [b["count"] for b in bins] == [0, 0, 1, 2, 0, 0, 0, 0, 0, 1]
    assert bins[3]["accuracy"] == 0.5


def test_bootstrap_resamples_like_the_pipeline():
    # Away from the edges both conventions agree, so identical resampling gives identical intervals.
    rng = np.random.default_rng(1)
    conf = rng.uniform(0.01, 0.09, 50).tolist() + rng.uniform(0.81, 0.89, 50).tolist()
    y = rng.integers(0, 2, 100)
    assert np.allclose(bootstrap_ece_ci(conf, y, n_boot=200), bootstrap_metric_ci(conf, y, "ece", n_boot=200))


def test_rejects_out_of_range_confidence():
    with pytest.raises(ValueError):
        bin_index([1.2])
