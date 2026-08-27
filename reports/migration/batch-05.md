# Migration Batch 05 Report

- Branch: feat/v0.8-migrate-batch-05
- Source branch: feat/v0.8-migrate-batch-04
- Source commit: 586de87321733083cbdad646406af7251a82df38
- Batch config: config/migrations/batch-05.yaml
- Preapply review: reports/migration/batch-05-preapply.md
- Preapply snapshot: reports/migration/batch-05-snapshot.md
- Dry-run report: reports/migration/dry-run/batch-05.md
- Rollback manifest: reports/migration/rollback/batch-05.yaml
- State manifest: reports/migration/state/batch-05.yaml
- Legal audit report: reports/legal-audit/2026-08-27.md

## Summary

- Planned skills: 5
- Migrated skills: 5
- Deferred skills: 12
- Runtime legacy before Batch 05: 17
- Runtime legacy remaining after Batch 05: 12
- Runtime skills after Batch 05: 53
- Runtime duplicate: 0
- Canonical duplicate: 0
- Dependency issues: 0
- Scope violations: 0

## Migrated Skills

| Skill | Target domain | Runtime status | Localization required | Dependencies | Authority tests | Scenario tests | Legacy preserved | Checksum match |
|---|---|---|---|---|---:|---:|---|---|
| thi-dua-khen-thuong-xa | administration | guarded | true | none | 1 | 3 | yes | yes |
| quy-hoach-xay-dung-xa | economy | guarded | true | none | 1 | 3 | yes | yes |
| tu-phap-ho-tich-xa | justice-security | guarded | true | none | 1 | 3 | yes | yes |
| mtqg-dtts-xa | social | guarded | true | none | 1 | 3 | yes | yes |
| chuong-trinh-mtqg-xa | social | guarded | true | none | 1 | 3 | yes | yes |

## Guard State

- Guarded: 5
- Production ready: 0
- Blocked: 0
- Localization required: 5/5
- Authority tests: 5/5
- Scenario tests: 15
- Probable guards: 10
- Ambiguous guards: 16
- Unresolved guards: 269
- Unresolved local guards: 0
- Probable citation auto rewrite: 0
- Candidate-to-confirmed auto conversion: 0

## MTQG Dependency Review

- `chuong-trinh-mtqg-xa` remains a general MTQG coordination skill.
- `mtqg-dtts-xa` is now canonical under `skills/social/mtqg-dtts-xa`.
- Existing canonical related skills `mtqg-ntm-xa` and `mtqg-giam-ngheo-xa` were left unchanged.
- Source manifests declared no dependencies; Batch 05 did not invent dependencies or copy child-skill logic.
- Dependency issues: 0.

## Validation

- Unit tests: PASS, 90 tests.
- Validator: exit 1, accepted because findings are legal-only.
- Structural CRITICAL: 0.
- Migration structural HIGH: 0.
- Legal HIGH: 82.
- Legal MEDIUM: 2193.
- Legal audit: PASS as audit artifact generation; status FINDINGS for legal review backlog.
- Legal Change Monitor dry-run: PASS.
- LCM candidates: 0.
- LCM changes: 0.
- LCM runtime skill auto edits: 0.
- LCM auto citation confirmation: 0.

## Queue Integrity

- Legal change queue before: 0.
- Legal change queue after: 0.
- Legal remediation queue before: 0.
- Legal remediation queue after: 0.
- Legal Change Monitor sources, policy, adapters, scheduler behavior: unchanged.

## Rollback

- Rollback manifest items: 5.
- Every item includes `source_path`, `target_path`, `legacy_path`, and `legacy_checksums`.
- Legacy backups preserved: 5/5.
- Legacy backup checksum match: 5/5.
- Rollback was not executed because migration validation passed.

## Scope

- Runtime skills outside Batch 05 were not migrated.
- Batch 06 work was not started.
- No PR, merge, tag, release, or deploy was performed.

## Secret Scan And Cleanup

- Secret scan: PASS.
- Matches found: policy/checklist text and the repository's own secret-pattern scanner only.
- API key/token/password/credential values found: 0.
- Python cache cleanup: 3 `__pycache__` directories and 9 `.pyc` files removed.
- Remaining `__pycache__`: 0.
- Remaining `.pyc`: 0.

## Proposed Batch 06 Composition

The refreshed post-apply planner labels the next remaining work group as `Batch 02`; for external milestone tracking this is the proposed Batch 06 composition:

| Skill | Proposed domain | Risk | Legal refs | Localization | Dependencies |
|---|---|---|---:|---|---|
| bo-may-phong-chuyen-mon-xa | administration | high | 9 | required | none |
| dich-vu-cong-ich-xa | economy | high | 6 | required | none |
| sap-xep-nhan-su-giao-duc-xa | social | high | 32 | required | none |

Batch 06 is planning context only; no Batch 06 migration was applied.
