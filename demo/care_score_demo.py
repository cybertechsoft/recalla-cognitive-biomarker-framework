"""Recalla CARE Engine — public preview demo.

Loads the synthetic check-in dataset, computes illustrative biomarker
sub-scores and CARE Scores for every check-in, classifies each participant's
longitudinal trend, and prints + saves a summary for the latest check-in.

Run from the repository root:

    python demo/care_score_demo.py

Everything here uses synthetic data only and is not a diagnostic output.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

# Make the package importable when running directly from the repo root.
REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from recalla_care_engine import (  # noqa: E402
    CareScoreResult,
    Provenance,
    classify_trend,
    compute_care_score,
    compute_subscores,
    estimate_baseline,
    deviation_from_baseline,
    generate_summary,
)

DATA_PATH = REPO_ROOT / "data" / "sample_synthetic_checkins.csv"
OUTPUT_PATH = REPO_ROOT / "demo" / "sample_output.json"


def run() -> list[dict]:
    """Run the illustrative scoring pipeline and return per-participant results."""
    df = pd.read_csv(DATA_PATH)
    df = df.sort_values(["participant_id", "checkin_date"]).reset_index(drop=True)

    results: list[dict] = []

    for participant_id, group in df.groupby("participant_id", sort=True):
        group = group.sort_values("checkin_date")

        # Illustrative CARE Score for every historical check-in.
        care_history: list[float] = []
        latest_subscores = None
        latest_date = None
        for _, row in group.iterrows():
            row_dict = row.to_dict()
            subscores = compute_subscores(row_dict)
            care_score = compute_care_score(subscores)
            care_history.append(round(care_score, 1))
            latest_subscores = subscores
            latest_date = row_dict["checkin_date"]

        trend_status, review_flag = classify_trend(care_history)
        latest_care = care_history[-1]
        baseline = estimate_baseline(care_history)
        deviation = deviation_from_baseline(latest_care, baseline)
        summary = generate_summary(
            participant_id=str(participant_id),
            care_score=latest_care,
            trend_status=trend_status,
            review_flag=review_flag,
            subscores=latest_subscores,
        )

        result = CareScoreResult(
            participant_id=str(participant_id),
            checkin_date=str(latest_date),
            subscores=latest_subscores,
            care_score=latest_care,
            trend_status=trend_status,
            review_flag=review_flag,
            summary=summary,
        )
        row = result.as_dict()
        row["baseline_mean"] = round(baseline.mean, 1)
        row["deviation_sd"] = round(deviation, 2)
        row["provenance"] = Provenance().as_dict()
        results.append(row)

    return results


def main() -> None:
    results = run()

    print("=" * 72)
    print("Recalla CARE Engine — Public Technical Preview (synthetic data only)")
    print("Illustrative output. Not a diagnosis. Human review required.")
    print("=" * 72)

    for r in results:
        flag = "⚑ review suggested" if r["review_flag"] else "—"
        print()
        print(f"Participant : {r['participant_id']}")
        print(f"Latest date : {r['latest_checkin_date']}")
        print(f"CARE Score  : {r['care_score']}")
        print(f"Trend       : {r['trend_status']}  ({flag})")
        print(
            "Subscores   : "
            f"speech {r['subscores']['speech']} | "
            f"language {r['subscores']['language']} | "
            f"memory {r['subscores']['memory']} | "
            f"engagement {r['subscores']['engagement']}"
        )
        print(f"Baseline    : mean {r['baseline_mean']} · latest deviates {r['deviation_sd']} SD")
        print(f"Provenance  : engine {r['provenance']['engine_version']} · features {r['provenance']['feature_set_version']}")
        print(f"Summary     : {r['summary']}")

    OUTPUT_PATH.write_text(json.dumps(results, indent=2))
    print()
    print("-" * 72)
    print(f"Saved structured output to: {OUTPUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
