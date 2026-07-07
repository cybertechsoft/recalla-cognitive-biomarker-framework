"""Human-readable report generation for the Recalla CARE Engine preview.

The summaries produced here are written in plain language for caregivers and
clinical reviewers. They are demonstration text only and never a diagnosis.
"""

from __future__ import annotations

from .schema import BiomarkerSubscores
from .trend import REVIEW_SUGGESTED


def generate_summary(
    participant_id: str,
    care_score: float,
    trend_status: str,
    review_flag: bool,
    subscores: BiomarkerSubscores,
) -> str:
    """Generate a short, human-readable, non-diagnostic summary.

    When ``review_flag`` is True the summary makes clear that, in a real-world
    setting, the change would require human review and clinical context.
    """
    care = f"{float(care_score):.1f}"

    if review_flag:
        return (
            f"Participant {participant_id} has a current illustrative CARE Score "
            f"of {care}. The synthetic trend suggests a change from baseline. "
            f"In a real-world setting, this would require human review and "
            f"appropriate clinical context. This is not a diagnosis."
        )

    return (
        f"Participant {participant_id} has a current illustrative CARE Score of "
        f"{care}. The trend status is {trend_status}. Speech, language, memory, "
        f"and engagement signals remain within the expected synthetic baseline "
        f"range. This output is for demonstration only and is not a clinical "
        f"interpretation."
    )
