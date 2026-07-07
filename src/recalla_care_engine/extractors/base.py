"""Stable interface between check-in inputs and biomarker features.

Design goals
------------
1. **Swappable**: illustrative, benchmark, and production extractors all
   implement the same contract, so the downstream scoring pipeline never
   changes.
2. **Versioned**: every extractor declares a semantic version. Feature
   vectors carry the version that produced them, which makes any score
   reproducible and re-computable after an engine upgrade.
3. **Bounded**: all emitted features are constrained to a 0-100 scale where
   higher always means a healthier signal, keeping downstream logic simple
   and auditable.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, Mapping


@dataclass(frozen=True)
class ExtractionContext:
    """Everything an extractor may need about one check-in.

    In this public preview the ``precomputed`` mapping carries synthetic
    feature values directly. In production, the context would reference
    audio, transcript, and prompt metadata instead; those inputs and the
    code that processes them are proprietary and not part of this preview.
    """

    participant_id: str
    checkin_date: str
    channel: str = "synthetic"          # e.g. "web", "phone", "synthetic"
    sample_rate_hz: int = 0             # 0 = not applicable (synthetic)
    prompt_id: str = "synthetic"        # which task/prompt was used
    precomputed: Mapping[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class FeatureVector:
    """Features emitted by a single extractor for a single check-in."""

    family: str                          # "speech" | "language" | "memory" | "engagement"
    values: Dict[str, float]             # feature name -> 0-100 value
    extractor_name: str
    extractor_version: str


class FeatureExtractor(ABC):
    """Contract every extractor must satisfy.

    Production note
    ---------------
    Recalla's production extractors implement this same interface but are
    not distributed. Their feature definitions, parameters, and derivation
    from raw audio/transcripts are proprietary.
    """

    #: biomarker family this extractor serves
    family: str = "unspecified"
    #: semantic version of the extractor implementation
    version: str = "0.0.0"

    @property
    def name(self) -> str:
        return type(self).__name__

    @abstractmethod
    def extract(self, ctx: ExtractionContext) -> FeatureVector:
        """Produce a bounded (0-100) feature vector for one check-in."""

    def _bounded(self, values: Dict[str, float]) -> Dict[str, float]:
        """Clamp all values into [0, 100]."""
        return {k: max(0.0, min(100.0, float(v))) for k, v in values.items()}

    def _vector(self, values: Dict[str, float]) -> FeatureVector:
        return FeatureVector(
            family=self.family,
            values=self._bounded(values),
            extractor_name=self.name,
            extractor_version=self.version,
        )
