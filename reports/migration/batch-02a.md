# Batch 02A Migration Report

- Branch: feat/v0.8-migrate-batch-02a
- Batch config: config/migrations/batch-02a.yaml
- Preapply snapshot: reports/migration/batch-02a-preapply.md
- Dry-run report: reports/migration/dry-run/batch-02a.md
- Apply status: PASS
- Skills migrated: 5
- Blockers: 0

## Source To Canonical

| Skill | Source | Canonical target | Runtime status | Legacy copy |
|---|---|---|---|---|
| bao-cao-kt-xh-xa | skills/unclassified/bao-cao-kt-xh-xa | skills/administration/bao-cao-kt-xh-xa | guarded | reports/migration/legacy-source/batch-02a/bao-cao-kt-xh-xa |
| quan-ly-nong-nghiep-xa | skills/unclassified/quan-ly-nong-nghiep-xa | skills/economy/quan-ly-nong-nghiep-xa | guarded | reports/migration/legacy-source/batch-02a/quan-ly-nong-nghiep-xa |
| mtqg-ntm-xa | skills/unclassified/mtqg-ntm-xa | skills/social/mtqg-ntm-xa | guarded | reports/migration/legacy-source/batch-02a/mtqg-ntm-xa |
| ho-ngheo-can-ngheo-xa | skills/unclassified/ho-ngheo-can-ngheo-xa | skills/social/ho-ngheo-can-ngheo-xa | guarded | reports/migration/legacy-source/batch-02a/ho-ngheo-can-ngheo-xa |
| mtqg-giam-ngheo-xa | skills/unclassified/mtqg-giam-ngheo-xa | skills/social/mtqg-giam-ngheo-xa | guarded | reports/migration/legacy-source/batch-02a/mtqg-giam-ngheo-xa |

## Checksums

The rollback manifest contains per-file SHA-256 checksums for all five legacy copies. These checksums were generated after copying the legacy source and before moving the runtime source to its canonical path.

- Rollback manifest: reports/migration/rollback/batch-02a.yaml
- Legacy copies preserved: 5
- Legacy checksum verification: PASS

## Runtime And Registry

- Runtime skill count: 53
- Runtime legacy remaining in skills/unclassified: 37
- Source paths removed from skills/unclassified: 5
- Canonical runtime skills added: 5
- Runtime duplicate: 0
- Canonical duplicate: 0
- Registry change: skill-registry.yaml rewritten to point the five migrated skill IDs at their canonical paths.

## Guards

- Guarded skills: 5
- production_ready skills: 0
- blocked skills: 0
- Legal guard: present on 5 skills
- Authority guard: present on 5 skills
- Localization required: true on 5 skills
- Probable citation rewrites: 0
- Provision pending/remediation warnings: preserved through references.yaml migration guards.

## Scenario Tests

- Normal scenarios: 5
- Edge-case scenarios: 5
- Authority scenarios: 5
- Total Batch 02A scenarios: 15

## Batch 02B Protection

The six non-pilot Batch 02 skills remain in skills/unclassified:

- dieu-hanh-ubnd-xa
- quan-he-cap-tren-ubnd-xa
- lua-chon-nha-thau-hop-dong-xa
- tu-van-phap-luat
- phong-chong-te-nan-xa-hoi-xa
- dan-toc-ton-giao-xa

## Validation

- Unit tests: PASS, 65 tests
- Validator: completed with legal findings only
- Legal audit: PASS command, report generated
- Structural CRITICAL: 0
- Migration structural HIGH: 0
- Legal HIGH: 82
- Legal MEDIUM: 2193

## Rollback

Rollback was not executed on the real repository because apply and validation passed. Rollback manifest exists and includes all five migrated skills, source paths, target paths, legacy paths, and per-file checksums.
