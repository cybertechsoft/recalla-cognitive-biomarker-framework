"""Tests for the extractor plugin layer."""

from recalla_care_engine.extractors import (
    ExtractionContext,
    default_illustrative_extractors,
)


def _ctx(values):
    return ExtractionContext(
        participant_id="SYN-T", checkin_date="2026-01-01", precomputed=values
    )


def test_four_families_covered():
    fams = {e.family for e in default_illustrative_extractors()}
    assert fams == {"speech", "language", "memory", "engagement"}


def test_vectors_carry_version_provenance():
    for ex in default_illustrative_extractors():
        v = ex.extract(_ctx({}))
        assert v.extractor_name == type(ex).__name__
        assert v.extractor_version == ex.version
        assert v.family == ex.family


def test_values_are_bounded():
    ex = default_illustrative_extractors()[0]
    v = ex.extract(_ctx({f: 250.0 for f in ex.FEATURES}))
    assert all(0.0 <= x <= 100.0 for x in v.values.values())


def test_missing_inputs_default_to_zero_not_crash():
    ex = default_illustrative_extractors()[2]
    v = ex.extract(_ctx({}))
    assert set(v.values) == set(ex.FEATURES)
    assert all(x == 0.0 for x in v.values.values())
