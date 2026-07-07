"""Tests for the illustrative scoring logic."""

from recalla_care_engine.schema import BiomarkerSubscores
from recalla_care_engine.scoring import (
    average_scores,
    clamp_score,
    compute_care_score,
)


def test_clamp_below_zero_returns_zero():
    assert clamp_score(-25) == 0.0


def test_clamp_above_hundred_returns_hundred():
    assert clamp_score(150) == 100.0


def test_clamp_within_range_unchanged():
    assert clamp_score(73.4) == 73.4


def test_average_scores():
    assert average_scores([70, 80, 90]) == 80.0
    assert average_scores([]) == 0.0  # empty list does not crash


def test_compute_care_score_in_range():
    subs = BiomarkerSubscores(speech=76, language=73, memory=72, engagement=75)
    score = compute_care_score(subs)
    assert 0.0 <= score <= 100.0


def test_compute_care_score_weighted_value():
    subs = BiomarkerSubscores(speech=76, language=73, memory=72, engagement=75)
    # 76*.25 + 73*.25 + 72*.30 + 75*.20 = 73.85
    assert abs(compute_care_score(subs) - 73.85) < 1e-6


def test_memory_weight_influences_final_score():
    base = BiomarkerSubscores(speech=70, language=70, memory=70, engagement=70)
    higher_memory = BiomarkerSubscores(speech=70, language=70, memory=100, engagement=70)
    base_score = compute_care_score(base)
    raised = compute_care_score(higher_memory)
    # raising memory by 30 points at a 0.30 weight adds exactly 9 points
    assert raised > base_score
    assert abs((raised - base_score) - 9.0) < 1e-6
