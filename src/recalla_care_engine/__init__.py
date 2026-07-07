"""
Recalla CARE Engine — Public Technical Preview.

A prototype-stage, illustrative cognitive-biomarker framework: pluggable
feature extractors, family sub-scores, an illustrative CARE Score,
within-person baseline statistics, and longitudinal trend classification.

IMPORTANT
---------
This package is a public technical preview built on synthetic data only.
It is not a diagnostic system, is not clinically validated, and must not be
used for clinical decision-making. Production feature extractors, weights,
thresholds, and the check-in task protocol are proprietary and are not
included. See DISCLAIMER.md and docs/whats_public_vs_private.md.
"""

from .schema import BiomarkerSubscores, CareScoreResult
from .scoring import (
    clamp_score,
    average_scores,
    compute_subscores,
    compute_care_score,
)
from .baseline import (
    BaselineStats,
    estimate_baseline,
    deviation_from_baseline,
    is_meaningful_decline,
)
from .trend import calculate_baseline, classify_trend
from .report import generate_summary
from .registry import ENGINE_VERSION, FEATURE_SET_VERSION, Provenance
from .extractors import (
    ExtractionContext,
    FeatureExtractor,
    FeatureVector,
    default_illustrative_extractors,
)

__all__ = [
    "BiomarkerSubscores",
    "CareScoreResult",
    "clamp_score",
    "average_scores",
    "compute_subscores",
    "compute_care_score",
    "BaselineStats",
    "estimate_baseline",
    "deviation_from_baseline",
    "is_meaningful_decline",
    "calculate_baseline",
    "classify_trend",
    "generate_summary",
    "ENGINE_VERSION",
    "FEATURE_SET_VERSION",
    "Provenance",
    "ExtractionContext",
    "FeatureExtractor",
    "FeatureVector",
    "default_illustrative_extractors",
]

__version__ = "0.2.0"
