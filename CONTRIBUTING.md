# Contributing

Thanks for your interest in the Recalla CARE Engine public preview.

This repository is primarily a **technical preview** for evaluation and
discussion. We welcome:

- Issues: questions about the framework, architecture, or research framing.
- Small fixes: typos, docs clarifications, test improvements.
- Discussion: responsible-AI and digital-biomarker methodology.

Because parts of the system are intentionally proprietary (see
`docs/whats_public_vs_private.md`), we are **not** accepting contributions
that attempt to add production feature-extraction logic, scoring weights, or
task-protocol content.

## Development
```bash
pip install -e ".[dev]"
pytest -q
python demo/care_score_demo.py
```

All code should keep type hints, docstrings, and tests. Please keep the
non-diagnostic, synthetic-only boundaries intact in any contribution.
