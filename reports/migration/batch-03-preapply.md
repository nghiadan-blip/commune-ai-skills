# Batch 03 Preapply Review

- Branch: feat/v0.8-migrate-batch-03
- Source commit: 163a6d17fed50143aa01687bd4d1eef81620a895
- Batch config: config/migrations/batch-03.yaml
- Planner report: reports/migration/remaining-skills-plan.md
- Dry-run report: reports/migration/dry-run/batch-03.md
- Planned skills: 8
- Dry-run status: PASS
- Blockers: 0
- Scope: migrate only Batch 03 skills; do not modify Batch 04/05 runtime skills.

## Planned Skills

| Skill | Source | Target | Runtime status | Localization |
|---|---|---|---|---|
| danh-gia-cong-chuc-xa | skills/unclassified/danh-gia-cong-chuc-xa | skills/administration/danh-gia-cong-chuc-xa | guarded | required |
| mot-cua-pvhcc-xa | skills/unclassified/mot-cua-pvhcc-xa | skills/administration/mot-cua-pvhcc-xa | guarded | required |
| kinh-te-hop-tac-lang-nghe-xa | skills/unclassified/kinh-te-hop-tac-lang-nghe-xa | skills/economy/kinh-te-hop-tac-lang-nghe-xa | guarded | required |
| quan-ly-cong-thuong-xa | skills/unclassified/quan-ly-cong-thuong-xa | skills/economy/quan-ly-cong-thuong-xa | guarded | required |
| an-ninh-trat-tu-xa | skills/unclassified/an-ninh-trat-tu-xa | skills/justice-security/an-ninh-trat-tu-xa | guarded | required |
| ban-giao-ho-so-sap-xep-giao-duc-xa | skills/unclassified/ban-giao-ho-so-sap-xep-giao-duc-xa | skills/social/ban-giao-ho-so-sap-xep-giao-duc-xa | guarded | required |
| quan-ly-y-te-xa | skills/unclassified/quan-ly-y-te-xa | skills/social/quan-ly-y-te-xa | guarded | required |
| van-hoa-the-thao-xa | skills/unclassified/van-hoa-the-thao-xa | skills/social/van-hoa-the-thao-xa | guarded | required |

## Gates

- Runtime legacy before Batch 03: 31
- Legal guard required: 8/8
- Authority guard required: 8/8
- Localization required: 8/8
- production_ready: 0
- Apply decision: proceed with guarded migration only.
