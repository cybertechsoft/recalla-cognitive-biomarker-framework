"""Illustrative extractors for the public preview.

These read pre-computed synthetic feature values from the extraction
context and pass them through, bounded to [0, 100]. They exist to make the
pipeline runnable end-to-end and to document the extractor contract.

They contain none of Recalla's production feature logic. Production
extractors (proprietary, not included) derive these families from real
audio and transcripts.
"""

from __future__ import annotations

from .base import ExtractionContext, FeatureExtractor, FeatureVector


class IllustrativeSpeechExtractor(FeatureExtractor):
    """Speech family: pace, pauses, hesitation, response timing."""

    family = "speech"
    version = "0.1.0"
    FEATURES = (
        "speech_pace_score",
        "pause_frequency_score",
        "hesitation_score",
        "response_timing_score",
    )

    def extract(self, ctx: ExtractionContext) -> FeatureVector:
        return self._vector({f: ctx.precomputed.get(f, 0.0) for f in self.FEATURES})


class IllustrativeLanguageExtractor(FeatureExtractor):
    """Language family: vocabulary richness, coherence, repetition."""

    family = "language"
    version = "0.1.0"
    FEATURES = (
        "vocabulary_richness_score",
        "language_coherence_score",
        "repetition_score",
    )

    def extract(self, ctx: ExtractionContext) -> FeatureVector:
        return self._vector({f: ctx.precomputed.get(f, 0.0) for f in self.FEATURES})


class IllustrativeMemoryExtractor(FeatureExtractor):
    """Memory family: recall consistency, missed details, answer stability."""

    family = "memory"
    version = "0.1.0"
    FEATURES = (
        "recall_consistency_score",
        "missed_detail_score",
        "answer_stability_score",
    )

    def extract(self, ctx: ExtractionContext) -> FeatureVector:
        return self._vector({f: ctx.precomputed.get(f, 0.0) for f in self.FEATURES})


class IllustrativeEngagementExtractor(FeatureExtractor):
    """Engagement family: participation, completion, interaction consistency."""

    family = "engagement"
    version = "0.1.0"
    FEATURES = (
        "participation_score",
        "completion_score",
        "interaction_consistency_score",
    )

    def extract(self, ctx: ExtractionContext) -> FeatureVector:
        return self._vector({f: ctx.precomputed.get(f, 0.0) for f in self.FEATURES})


def default_illustrative_extractors() -> list[FeatureExtractor]:
    """The standard set of preview extractors, one per biomarker family."""
    return [
        IllustrativeSpeechExtractor(),
        IllustrativeLanguageExtractor(),
        IllustrativeMemoryExtractor(),
        IllustrativeEngagementExtractor(),
    ]
