# Security & Data Handling

This repository is a public technical preview built on **synthetic data
only**. It contains no real audio, transcripts, personal data, or protected
health information, and none should ever be committed to it.

## Reporting a vulnerability
Please report suspected security issues privately to recalla@vrealityai.com
rather than opening a public issue. We aim to acknowledge reports promptly.

## Data-handling principles (production)
Recalla's production system is designed around consent-first capture, data
minimization, de-identification where possible, encryption in transit and
at rest, role-based access control, audit logging, and retention limits.
See `docs/privacy_and_consent_principles.md`.

## Scope boundary
Nothing in this preview should be connected to real participant data. Doing
so would require the production data-governance controls, which are outside
this repository.
