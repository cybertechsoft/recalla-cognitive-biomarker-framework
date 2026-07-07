"""Typed data structures for the Recalla CARE Engine public preview.

These structures describe the *shape* of an illustrative scoring result.
They carry no clinical meaning and are intended only to make the preview
pipeline readable for technical reviewers.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class BiomarkerSubscores:
    """Illustrative sub-scores for the four cognitive biomarker families.

    Each value is on a 0–100 scale where higher means a healthier synthetic
    signal. These are not clinical measurements.
    """

    speech: float
    language: float
    memory: float
    engagement: float

    def as_dict(self) -> Dict[str, float]:
        """Return the sub-scores as a plain dictionary (rounded to 1 dp)."""
        return {k: round(float(v), 1) for k, v in asdict(self).items()}


@dataclass
class CareScoreResult:
    """A single illustrative CARE Score result for one synthetic check-in."""

    participant_id: str
    checkin_date: str
    subscores: BiomarkerSubscores
    care_score: float
    trend_status: str
    review_flag: bool
    summary: str

    def as_dict(self) -> Dict[str, object]:
        """Return a JSON-serialisable dictionary for this result."""
        return {
            "participant_id": self.participant_id,
            "latest_checkin_date": self.checkin_date,
            "care_score": round(float(self.care_score), 1),
            "trend_status": self.trend_status,
            "review_flag": bool(self.review_flag),
            "subscores": self.subscores.as_dict(),
            "summary": self.summary,
        }
