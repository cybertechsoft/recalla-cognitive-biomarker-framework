"""Engine and feature-set version registry.

Reproducibility is a first-class requirement for a longitudinal system:
any historical score must be attributable to the exact engine and feature
definitions that produced it, and re-computable after upgrades.

Every scoring result in this preview is stamped with:

* ``engine_version``      – the version of this package
* ``feature_set_version`` – the version of the feature schema in use
* per-extractor name/version on each feature vector

Production deployments extend this with content hashes of extractor
configurations; that mechanism is part of the proprietary engine and is
not included here.
"""

from __future__ import annotations

from dataclasses import dataclass

ENGINE_VERSION = "0.2.0"
FEATURE_SET_VERSION = "preview-1"


@dataclass(frozen=True)
class Provenance:
    """Version stamp attached to every scoring result."""

    engine_version: str = ENGINE_VERSION
    feature_set_version: str = FEATURE_SET_VERSION

    def as_dict(self) -> dict:
        return {
            "engine_version": self.engine_version,
            "feature_set_version": self.feature_set_version,
        }
