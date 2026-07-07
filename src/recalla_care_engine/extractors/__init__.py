"""Feature extractor plugin layer.

The CARE Engine treats feature extraction as a pluggable stage behind a
stable interface. This public preview ships *illustrative* extractors that
operate on pre-computed synthetic feature rows.

Recalla's production extractors — which derive acoustic and linguistic
features from real audio and transcripts — are proprietary and are NOT
included in this repository. They implement the same interface defined in
``base.py`` and can be dropped in without changing the scoring pipeline.
"""

from .base import ExtractionContext, FeatureExtractor, FeatureVector
from .illustrative import (
    IllustrativeEngagementExtractor,
    IllustrativeLanguageExtractor,
    IllustrativeMemoryExtractor,
    IllustrativeSpeechExtractor,
    default_illustrative_extractors,
)

__all__ = [
    "ExtractionContext",
    "FeatureExtractor",
    "FeatureVector",
    "IllustrativeSpeechExtractor",
    "IllustrativeLanguageExtractor",
    "IllustrativeMemoryExtractor",
    "IllustrativeEngagementExtractor",
    "default_illustrative_extractors",
]
