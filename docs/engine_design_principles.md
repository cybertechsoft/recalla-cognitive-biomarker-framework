# Engine Design Principles

Six principles govern the CARE Engine's design. They explain *why* the
architecture looks the way it does.

## 1. Longitudinal first
The unit of meaning is *change against a personal baseline*, not a
one-time score. Every design choice — task comparability, baseline
statistics, trend classification — serves within-person measurement.
A consequence: the system gets more useful for each person the longer
they use it, because their baseline sharpens with every check-in.

## 2. Interpretable by construction
Signals are organized into named families with per-family sub-scores.
Any composite score can be decomposed into the families that produced it.
We treat "explain which family moved, and how much" as a product
requirement, not an afterthought.

## 3. Reproducible or it didn't happen
Every result carries engine and feature-set versions (see `registry.py`),
and extractors are individually versioned. Historical data can be
re-scored after upgrades. This is a precondition for any future clinical
validation, so it is built in from the start.

## 4. Deterministic scoring path
The scoring path is deterministic: identical inputs and versions produce
identical outputs. Learned models may inform *features*; they do not sit
between features and the score. A score that cannot be reproduced cannot
be defended.

## 5. Pluggable extraction
Feature extraction sits behind a stable interface so illustrative,
benchmark, and production extractors are interchangeable. This is also the
IP boundary: the public preview ships the socket, not the production plug.

## 6. Human-in-the-loop by design
Outputs are inputs to human judgment. Trend flags prompt review; they do
not trigger automated decisions. Language throughout the system is
non-diagnostic, and summaries state their own limits.
