# Batch 04 Preapply Review

- Branch: feat/v0.8-migrate-batch-04
- Source branch: feat/v0.8-legal-change-monitor
- Source commit: 001f2659f099b27a86d5ce4e6c3ca022ed726561
- Batch config: config/migrations/batch-04.yaml
- Planner report: reports/migration/remaining-skills-plan.md
- Runtime legacy before Batch 04: 23
- Planned skills: 6
- Recommendation basis: refreshed planner composition; no forced quota.

## Skill Review

| Skill | Source path | Target path | Domain | Risk | Authority sensitivity | Legal refs | Probable | Ambiguous | Unresolved | Unresolved local | Provision pending | Localization | Dependencies | Legal Change Monitor compatibility | Recommendation |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| chuyen-doi-so-xa | skills/unclassified/chuyen-doi-so-xa | skills/administration/chuyen-doi-so-xa | administration | high | yes | 7 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| quan-ly-moi-truong-xa | skills/unclassified/quan-ly-moi-truong-xa | skills/economy/quan-ly-moi-truong-xa | economy | high | yes | 18 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| quan-ly-lam-nghiep-xa | skills/unclassified/quan-ly-lam-nghiep-xa | skills/economy/quan-ly-lam-nghiep-xa | economy | high | yes | 4 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| cong-dan-cu-tru-xa | skills/unclassified/cong-dan-cu-tru-xa | skills/justice-security/cong-dan-cu-tru-xa | justice-security | high | yes | 5 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| bao-tro-xa-hoi-xa | skills/unclassified/bao-tro-xa-hoi-xa | skills/social/bao-tro-xa-hoi-xa | social | high | yes | 11 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |
| dieu-hanh-dang-uy-xa | skills/unclassified/dieu-hanh-dang-uy-xa | skills/party/dieu-hanh-dang-uy-xa | party | high | yes | 11 | 0 | 0 | 0 | 0 | 0 | required | none | canonical target will be runtime-scanned; legacy backup remains outside skills/ | MIGRATE |

## Guard Decision

- All six skills remain `guarded`.
- No skill is promoted to `production_ready`.
- No authority basis is inferred.
- No raw citation is rewritten.
- No citation identity is auto-confirmed.
- No Legal Change Monitor source adapter or scheduler behavior is changed.
