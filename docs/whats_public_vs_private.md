# What's Public vs. Private

This repository is a deliberate technical preview. It is designed to let
reviewers, researchers, and partners evaluate Recalla's engineering
approach and scientific framing — without distributing the components that
constitute Recalla's competitive advantage.

We state this boundary explicitly because we believe it is more credible
than pretending the repository is the whole system.

## Public (in this repository)

| Component | Why it is public |
|---|---|
| Biomarker family framework (speech / language / memory / engagement) | Conceptual structure, grounded in public literature |
| Extractor plugin interface (`extractors/base.py`) | Architecture contract; contains no feature logic |
| Illustrative extractors and illustrative weights | Make the pipeline runnable and reviewable on synthetic data |
| Within-person baseline statistics (`baseline.py`) | Textbook statistics; the value lies in the data, not the arithmetic |
| Trend classification skeleton | Illustrative thresholds only |
| Versioning / provenance design (`registry.py`) | Demonstrates reproducibility discipline |
| Synthetic dataset and demo | Safe, end-to-end runnable example |
| Validation roadmap, responsible-use, privacy principles | Accountability documents |

## Private (deliberately excluded)

| Component | Why it is private |
|---|---|
| Check-in task protocol (prompts, structure, timing) | Core know-how: what makes signals comparable over time |
| Production feature extractors (audio + linguistic) | Proprietary feature definitions and derivations |
| Fitted scoring weights, thresholds, normalization tables | Derived from proprietary longitudinal data and expert review |
| Accumulated longitudinal dataset | Consented participant data; the compounding asset |
| Pilot results and partner information | Confidential until published appropriately |
| Production infrastructure and configuration | Security |

## How the boundary is enforced in the design

The scoring pipeline depends only on the `FeatureExtractor` interface.
Production extractors implement the same contract and are injected at
deployment; nothing in this repository needs to change. Illustrative
components are labeled as such in code and docstrings, and every result is
stamped with engine and feature-set versions so public-preview outputs can
never be confused with production outputs.

## For diligence reviewers

We are happy to walk qualified reviewers through the private components
under NDA, including the task protocol design, the production feature
approach, and data governance. Contact: recalla@vrealityai.com.
