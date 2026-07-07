"""Illustrative scoring logic for the Recalla CARE Engine public preview.

WARNING
-------
Everything in this module is ILLUSTRATIVE and built for synthetic data only.
The sub-score groupings, the CARE Score weights, and the 0–100 ranges are a
demonstration of *structure*, not a clinically validated measurement. This
code does not detect, diagnose, or predict any medical condition.
"""

from __future__ import annotations

from typing import Dict

from .schema import BiomarkerSubscores

# Columns that make up each biomarker family in the synthetic dataset.
# Higher input values always mean a healthier synthetic signal.
SPEECH_FEATURES = [
    "speech_pace_score",
    "pause_frequency_score",
    "hesitation_score",
    "response_timing_score",
]
LANGUAGE_FEATURES = [
    "vocabulary_richness_score",
    "language_coherence_score",
    "repetition_score",
]
MEMORY_FEATURES = [
    "recall_consistency_score",
    "missed_detail_score",
    "answer_stability_score",
]
ENGAGEMENT_FEATURES = [
    "participation_score",
    "completion_score",
    "interaction_consistency_score",
]

# These weights are illustrative for the public preview and are not
# clinically validated.
CARE_SCORE_WEIGHTS: Dict[str, float] = {
    "speech": 0.25,
    "language": 0.25,
    "memory": 0.30,
    "engagement": 0.20,
}


def clamp_score(value: float) -> float:
    """Clamp a numeric score to the inclusive range [0, 100]."""
    return float(max(0.0, min(100.0, float(value))))


def average_scores(values: list[float]) -> float:
    """Return the arithmetic mean of a list of scores.

    Returns 0.0 for an empty list so the pipeline never crashes on
    missing synthetic columns.
    """
    if not values:
        return 0.0
    return float(sum(float(v) for v in values) / len(values))


def _family_average(row: dict, features: list[str]) -> float:
    """Average the clamped values of the given feature columns from a row."""
    values = [clamp_score(row[f]) for f in features if f in row and row[f] is not None]
    return clamp_score(average_scores(values))


def compute_subscores(row: dict) -> BiomarkerSubscores:
    """Compute illustrative biomarker family sub-scores from one check-in row.

    Parameters
    ----------
    row:
        A mapping of feature column names to synthetic 0–100 values.

    Returns
    -------
    BiomarkerSubscores
        Illustrative speech / language / memory / engagement sub-scores.
    """
    return BiomarkerSubscores(
        speech=_family_average(row, SPEECH_FEATURES),
        language=_family_average(row, LANGUAGE_FEATURES),
        memory=_family_average(row, MEMORY_FEATURES),
        engagement=_family_average(row, ENGAGEMENT_FEATURES),
    )


def compute_care_score(subscores: BiomarkerSubscores) -> float:
    """Combine family sub-scores into a single illustrative CARE Score.

    The CARE Score is a weighted average of the four family sub-scores using
    illustrative (non-validated) weights, clamped to [0, 100].
    """
    score = (
        clamp_score(subscores.speech) * CARE_SCORE_WEIGHTS["speech"]
        + clamp_score(subscores.language) * CARE_SCORE_WEIGHTS["language"]
        + clamp_score(subscores.memory) * CARE_SCORE_WEIGHTS["memory"]
        + clamp_score(subscores.engagement) * CARE_SCORE_WEIGHTS["engagement"]
    )
    return clamp_score(score)
