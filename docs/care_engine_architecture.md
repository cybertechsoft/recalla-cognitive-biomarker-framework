# CARE Engine Architecture

The CARE Engine is designed as a cognitive biomarker processing layer.

## Flow

1. Daily Voice Check-In
2. Secure Data Capture
3. Feature Extraction
4. Biomarker Subscore Generation
5. CARE Score Calculation
6. Longitudinal Trend Analysis
7. Caregiver / Clinician Review Output

## Architecture Diagram

See [`../assets/care_engine_architecture.svg`](../assets/care_engine_architecture.svg).

## Stages in this preview

| Stage | In this public preview | Notes |
|---|---|---|
| Voice check-in | Simulated via synthetic feature rows | No real audio is processed |
| Secure data capture | Out of scope | Described in privacy principles only |
| Feature extraction | Synthetic features provided directly | Real extraction is proprietary and not included |
| Biomarker sub-scores | `src/recalla_care_engine/scoring.py` | Illustrative averaging |
| CARE Score | `src/recalla_care_engine/scoring.py` | Illustrative weighted average |
| Trend analysis | `src/recalla_care_engine/trend.py` | Illustrative baseline comparison |
| Review output | `src/recalla_care_engine/report.py` | Plain-language, non-diagnostic summary |

## Important Boundary

The CARE Engine is designed for monitoring and decision-support research. It is not a diagnostic system.
