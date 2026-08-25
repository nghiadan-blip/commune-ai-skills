# Citation Resolution Review

Date: 2026-08-25

## Summary

- Ambiguous before: 101
- Ambiguous after normalization: 101
- False candidates removed: 8
- Exact normalized: 24
- High-confidence candidates: 0
- Manual review: 14
- Insufficient context: 87
- Provision-level queue count: 22

## Queue Counts

- AUTO_NORMALIZED: 0
- HIGH_CONFIDENCE_REVIEW: 0
- MANUAL_REVIEW: 14
- INSUFFICIENT_CONTEXT: 87

## Guardrails

- Candidate matching filters by document type before number/year.
- Context only ranks candidates and never verifies legal status.
- Local QĐ/NQ/CV items without authority remain INSUFFICIENT_CONTEXT.
- Provision-level review is separated from document-level citation resolution.
