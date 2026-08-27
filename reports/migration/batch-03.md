# Batch 03 Migration Report

- Branch: feat/v0.8-migrate-batch-03
- Source commit: 163a6d17fed50143aa01687bd4d1eef81620a895
- Batch config: config/migrations/batch-03.yaml
- Preapply review: reports/migration/batch-03-preapply.md
- Dry-run report: reports/migration/dry-run/batch-03.md
- Snapshot: reports/migration/batch-03-snapshot.md
- Legal audit: reports/legal-audit/2026-08-27.md
- Apply status: PASS
- Skills migrated: 8
- Blockers: 0

## Source To Canonical

| Skill | Source | Canonical target | Runtime status | Legacy copy |
|---|---|---|---|---|
| danh-gia-cong-chuc-xa | skills/unclassified/danh-gia-cong-chuc-xa | skills/administration/danh-gia-cong-chuc-xa | guarded | reports/migration/legacy-source/batch-03/danh-gia-cong-chuc-xa |
| mot-cua-pvhcc-xa | skills/unclassified/mot-cua-pvhcc-xa | skills/administration/mot-cua-pvhcc-xa | guarded | reports/migration/legacy-source/batch-03/mot-cua-pvhcc-xa |
| kinh-te-hop-tac-lang-nghe-xa | skills/unclassified/kinh-te-hop-tac-lang-nghe-xa | skills/economy/kinh-te-hop-tac-lang-nghe-xa | guarded | reports/migration/legacy-source/batch-03/kinh-te-hop-tac-lang-nghe-xa |
| quan-ly-cong-thuong-xa | skills/unclassified/quan-ly-cong-thuong-xa | skills/economy/quan-ly-cong-thuong-xa | guarded | reports/migration/legacy-source/batch-03/quan-ly-cong-thuong-xa |
| an-ninh-trat-tu-xa | skills/unclassified/an-ninh-trat-tu-xa | skills/justice-security/an-ninh-trat-tu-xa | guarded | reports/migration/legacy-source/batch-03/an-ninh-trat-tu-xa |
| ban-giao-ho-so-sap-xep-giao-duc-xa | skills/unclassified/ban-giao-ho-so-sap-xep-giao-duc-xa | skills/social/ban-giao-ho-so-sap-xep-giao-duc-xa | guarded | reports/migration/legacy-source/batch-03/ban-giao-ho-so-sap-xep-giao-duc-xa |
| quan-ly-y-te-xa | skills/unclassified/quan-ly-y-te-xa | skills/social/quan-ly-y-te-xa | guarded | reports/migration/legacy-source/batch-03/quan-ly-y-te-xa |
| van-hoa-the-thao-xa | skills/unclassified/van-hoa-the-thao-xa | skills/social/van-hoa-the-thao-xa | guarded | reports/migration/legacy-source/batch-03/van-hoa-the-thao-xa |

## Checksums And Rollback

- Rollback manifest: reports/migration/rollback/batch-03.yaml
- Rollback manifest items: 8
- Legacy copies preserved: 8
- Legacy checksum verification: PASS, 8/8
- Rollback was not executed because apply and validation gates passed.

## Runtime And Registry

- Runtime skill count: 53
- Runtime legacy remaining in skills/unclassified: 23
- Source paths removed from skills/unclassified: 8
- Canonical runtime skills added: 8
- Runtime duplicate: 0
- Canonical duplicate: 0
- Registry change: skill-registry.yaml rewritten to point the eight migrated skill IDs at canonical paths.

## Guards

- Guarded skills: 8
- production_ready skills: 0
- blocked skills: 0
- Legal guard: present on 8 skills
- Authority guard: present on 8 skills
- Localization required: true on 8 skills
- Probable citation rewrites: 0
- Candidate-to-confirmed automatic conversion: 0
- Probable citation guards: 0
- Ambiguous citation guards: 5
- Unresolved citation guards: 68
- Unresolved local citation guards: 7
- Provision pending/remediation warnings: preserved through references.yaml migration guards.

## Scenario Tests

- Normal scenarios: 8
- Edge-case scenarios: 8
- Authority scenarios: 8
- Total Batch 03 scenarios: 24

## Scope Guard

Batch 04/05 runtime skills were checked and remain unmigrated. No runtime skill outside Batch 03 was moved or edited.

## Validation

- Unit tests: PASS, 65 tests
- Validator: exit 1 with permitted legal findings only
- Legal audit: PASS command, report generated
- Structural CRITICAL: 0
- Migration structural HIGH: 0
- Dependency issues: 0
- Runtime duplicate: 0
- Canonical duplicate: 0
- Legal HIGH: 82
- Legal MEDIUM: 2193

## Secret Scan

No API key, token, password, or credential patterns were found in the Batch 03 diff.
