# IMPLEMENTATION_PLAN.md

## Version roadmap
### v0.8.0 — Foundation
- Inventory current skills.
- Resolve duplicate/overlapping skills.
- Establish schemas, validator, registry and `quan-tri-bo-skill-xa`.
- Implement weekly legal audit and its scheduled task definition.
- Add GitHub/release guards.

### v0.9.0 — Complete skills
- Complete the approved skill inventory.
- Resolve the source-list counting discrepancy before claiming 79 skills.
- Add tests for authority/procedure/legal references.
- Complete router inputs and cross-skill dependencies.

### v1.0.0 — Deployable
- Installer Windows/Linux.
- CLI for install/list/doctor/update/backup/restore/validate.
- Codex/OpenClaw/Hermes/generic adapters.
- Release packaging and rollback.

### v1.1.0 — Replication
- Deploy to a second commune profile without modifying core.
- Record portability defects and fix them.

### v2.0.0 — Platform
- Optional web administration for non-technical operators.
- Dashboard for skill versions, legal audit and update status.

## Immediate EPIC order
1. EPIC-00 inventory and scope lock.
2. EPIC-01 repository baseline and AGENTS.md.
3. EPIC-02 skill schema and validator.
4. EPIC-03 Legal Registry.
5. EPIC-04 `quan-tri-bo-skill-xa`.
6. EPIC-05 weekly scheduled legal audit.
7. EPIC-06 duplicate cleanup.
8. EPIC-07 priority skills.
9. EPIC-08 router.
10. EPIC-09 packaging/installers.
11. EPIC-10 release/deploy guard.
12. EPIC-11 replication test.
