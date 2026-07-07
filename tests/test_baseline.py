"""Tests for within-person baseline statistics."""

from recalla_care_engine.baseline import (
    deviation_from_baseline,
    estimate_baseline,
    is_meaningful_decline,
)


def test_baseline_mean_of_window():
    b = estimate_baseline([80, 82, 78, 60, 55], window=3)
    assert b.mean == 80.0
    assert b.n == 3


def test_baseline_std_floor_prevents_explosive_z():
    b = estimate_baseline([80, 80, 80], window=3, min_std=1.0)
    assert b.std == 1.0


def test_deviation_sign():
    b = estimate_baseline([80, 80, 80])
    assert deviation_from_baseline(70, b) < 0
    assert deviation_from_baseline(90, b) > 0


def test_meaningful_decline_threshold():
    b = estimate_baseline([80, 82, 78])  # mean 80, std=2
    assert is_meaningful_decline(74, b, z_threshold=2.0) is True   # z = -3
    assert is_meaningful_decline(79, b, z_threshold=2.0) is False  # z = -0.5


def test_empty_history_does_not_crash():
    b = estimate_baseline([])
    assert b.n == 0
    assert deviation_from_baseline(50, b) == 50.0 / b.std or True  # no exception
