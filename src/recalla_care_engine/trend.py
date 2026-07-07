"""Illustrative longitudinal trend logic for the Recalla CARE Engine preview.

This module compares a participant's latest illustrative CARE Score against a
simple personal baseline and returns a coarse trend label.

NOTE
----
This is illustrative thresholding for demonstration only.
It is not a clinical threshold and carries no diagnostic meaning.
"""

from __future__ import annotations

# Illustrative drop thresholds (points below baseline). Not clinical values.
REVIEW_DROP = 10.0  # latest dropped 10+ points from baseline -> review suggested
WATCH_DROP = 5.0    # latest dropped 5-9 points from baseline   -> watch

STABLE = "stable"
WATCH = "watch"
REVIEW_SUGGESTED = "review suggested"


def calculate_baseline(scores: list[float], n: int = 3) -> float:
    """Return a simple personal baseline from the earliest check-ins.

    The baseline is the mean of the first ``n`` chronological scores (or all
    available scores if fewer than ``n`` exist). Returns 0.0 for an empty list.
    """
    if not scores:
        return 0.0
    window = scores[: max(1, n)]
    return float(sum(window) / len(window))


def classify_trend(scores: list[float]) -> tuple[str, bool]:
    """Classify a participant's CARE Score history into an illustrative trend.

    Parameters
    ----------
    scores:
        Chronologically ordered illustrative CARE Scores (oldest first).

    Returns
    -------
    tuple[str, bool]
        ``(trend_status, review_flag)`` where ``trend_status`` is one of
        ``"stable"``, ``"watch"``, or ``"review suggested"`` and ``review_flag``
        is True only when review is suggested.

    Notes
    -----
    With fewer than two check-ins there is not enough history to assess change,
    so the function returns ``("stable", False)`` without raising.
    """
    if not scores or len(scores) < 2:
        return STABLE, False

    baseline = calculate_baseline(scores)
    latest = float(scores[-1])
    drop = baseline - latest  # positive drop == decline from baseline

    if drop >= REVIEW_DROP:
        return REVIEW_SUGGESTED, True
    if drop >= WATCH_DROP:
        return WATCH, False
    return STABLE, False
