# LEGAL_REGISTRY.md

## Purpose
Provide one auditable source for legal-document status and skill impact analysis.

## Example
```yaml
documents:
  - id: vn-nd-xxx-2026
    number: "..."
    title: "..."
    issued_date: "2026-01-01"
    effective_date: "2026-02-01"
    expiry_date: null
    status: effective
    verification:
      status: verified
      source: "official-source"
      verified_at: "2026-08-24"
    supersedes: []
    superseded_by: []
```

## Status values
- `effective`
- `expired`
- `superseded`
- `partially_effective`
- `pending_verification`

## Commands/behaviors
- `legal-check`: detect invalid/stale references.
- `legal-impact <document-id>`: list affected skills.
- `legal-chain <document-id>`: show replacement chain.
- `legal-audit --all`: produce full audit report.

No record is physically deleted merely because a document expires.
