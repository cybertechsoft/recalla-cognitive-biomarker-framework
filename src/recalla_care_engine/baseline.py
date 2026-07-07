"""Within-person baseline statistics.

Recalla's core measurement question is longitudinal: *is this person
drifting from their own baseline?* That is a statistical question about an
individual's history, not a population classification task.

This module implements a transparent, standard-statistics reference for
that idea: a personal baseline window, dispersion estimation, and z-score
style deviation of the latest observation from the individual's own norm.

Everything here is textbook statistics and is published deliberately: the
method's value comes from the accumulated per-person longitudinal data and
the task protocol that generates comparable observations — not from the
arithmetic. Production thresholds, normalization tables, and adaptive
baseline logic are proprietary and not included.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class BaselineStats:
    """A personal baseline estimated from early observations."""

    mean: float
    std: float
    n: int


def estimate_baseline(scores: list[float], window: int = 3, min_std: float = 1.0) -> BaselineStats:
    """Estimate a personal baseline from the earliest ``window`` scores.

    Parameters
    ----------
    scores:
        Chronologically ordered scores (oldest first).
    window:
        Number of earliest observations used as the baseline period.
    min_std:
        Floor for the standard deviation, so that a near-constant baseline
        does not produce explosive z-scores from trivial variation.
    """
    if not scores:
        return BaselineStats(mean=0.0, std=min_std, n=0)
    base = scores[: max(1, window)]
    n = len(base)
    mean = sum(base) / n
    if n > 1:
        var = sum((s - mean) ** 2 for s in base) / (n - 1)
        std = math.sqrt(var)
    else:
        std = 0.0
    return BaselineStats(mean=mean, std=max(std, min_std), n=n)


def deviation_from_baseline(latest: float, baseline: BaselineStats) -> float:
    """Signed z-style deviation of the latest score from the personal baseline.

    Negative values indicate the latest score sits *below* baseline.
    """
    return (latest - baseline.mean) / baseline.std


def is_meaningful_decline(latest: float, baseline: BaselineStats, z_threshold: float = 2.0) -> bool:
    """Illustrative decline check: latest sits ``z_threshold`` SDs below baseline.

    The 2.0 default is a conventional illustrative value, not a clinical
    threshold. Production thresholds are derived from accumulated
    longitudinal data and expert review, and are not part of this preview.
    """
    return deviation_from_baseline(latest, baseline) <= -abs(z_threshold)
