"""Tests for the illustrative trend classification logic."""

from recalla_care_engine.trend import calculate_baseline, classify_trend


def test_baseline_uses_earliest_window():
    assert calculate_baseline([80, 80, 80, 70], n=3) == 80.0


def test_stable_when_close_to_baseline():
    status, flag = classify_trend([75, 76, 74, 75])
    assert status == "stable"
    assert flag is False


def test_watch_when_score_drops_5_to_9():
    status, flag = classify_trend([80, 80, 80, 73])  # 7-point drop
    assert status == "watch"
    assert flag is False


def test_review_suggested_when_score_drops_10_plus():
    status, flag = classify_trend([80, 80, 80, 68])  # 12-point drop
    assert status == "review suggested"
    assert flag is True


def test_empty_history_does_not_crash():
    assert classify_trend([]) == ("stable", False)


def test_single_score_does_not_crash():
    assert classify_trend([80]) == ("stable", False)
