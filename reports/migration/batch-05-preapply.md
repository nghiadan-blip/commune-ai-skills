# Batch 05 Preapply Review

- Branch: feat/v0.8-migrate-batch-05
- Source branch: feat/v0.8-migrate-batch-04
- Source commit: 586de87321733083cbdad646406af7251a82df38
- Batch config: config/migrations/batch-05.yaml
- Planner report: reports/migration/remaining-skills-plan.md
- Runtime legacy before Batch 05: 17
- Planned skills: 5
- Planner note: refreshed planner labels the next remaining work group as "Batch 02"; this group matches the requested Batch 05 proposed composition and is used as Batch 05 for migration tracking.

## Special Risk Review

| Skill | Domain | Risk | Authority sensitivity | Legal refs | Probable | Ambiguous | Unresolved | Unresolved local | Provision pending | Dependencies | Localization | Legal Change Monitor compatibility | Recommendation |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| thi-dua-khen-thuong-xa | administration | high | yes: Chairperson, UBND, emulation council, funding, criteria, upper-level submission | 22 | 0 | 0 | 0 | 0 | 0 | none | required | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| quy-hoach-xay-dung-xa | economy | high | yes: planning, appraisal, approval, adjustment, consultation, consultant selection, provincial rules | 27 | 0 | 0 | 0 | 0 | 0 | none | required | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| tu-phap-ho-tich-xa | justice-security | high | yes: civil status, certification, delegation, signing competence, linked procedures, personal data | 19 | 0 | 0 | 0 | 0 | 0 | none | required | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| mtqg-dtts-xa | social | high | yes: target groups, capital allocation, investor role, commune authority, payment files, provincial guidance | 16 | 0 | 0 | 0 | 0 | 0 | none | required | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| chuong-trinh-mtqg-xa | social | high | yes: MTQG coordination, program boundaries, authority, funding and reporting | 7 | 0 | 0 | 0 | 0 | 0 | none | required | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |

## MTQG Dependency Review

- `chuong-trinh-mtqg-xa` is a general MTQG coordination skill.
- Related canonical skills exist for `mtqg-ntm-xa` and `mtqg-giam-ngheo-xa`; `mtqg-dtts-xa` is included in this batch and will become canonical after apply.
- Source manifest currently declares no dependencies, so this migration does not invent dependencies or copy child-skill logic.
- No circular dependency is introduced.

## Guard Decision

- All five skills remain `guarded`.
- No skill is promoted to `production_ready`.
- No authority basis is inferred.
- No raw citation is rewritten.
- No citation identity is auto-confirmed.
- Legal Change Monitor queues, sources, policy, adapters, and scheduler behavior are not changed.
