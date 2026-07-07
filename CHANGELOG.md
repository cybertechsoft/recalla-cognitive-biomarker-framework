# Changelog

All notable changes to this public preview are documented here.

## [0.2.0] - 2026-06-28
### Added
- Pluggable feature-extractor interface (`extractors/base.py`) with
  illustrative implementations for all four biomarker families.
- Within-person baseline statistics module (`baseline.py`).
- Engine / feature-set version registry and provenance stamping
  (`registry.py`).
- Documentation: research foundations, public-vs-private IP boundary,
  engine design principles.
- Packaging (`pyproject.toml`), GitHub Actions CI across Python 3.10–3.12,
  SECURITY, CONTRIBUTING, CITATION, and this changelog.
- Tests for the baseline and extractor layers.

## [0.1.0] - 2026-06
### Added
- Initial public preview: synthetic dataset, illustrative scoring and
  trend logic, demo, architecture diagram, and accountability docs.
