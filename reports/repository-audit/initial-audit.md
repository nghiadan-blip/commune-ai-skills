# Initial Repository Audit - EPIC-00

Date: 2026-08-25
Repository: nghiadan-blip/commune-ai-skills
Baseline commit: c7cdbf791dd9dc13a5ababd17980683528b2c7d3
Working branch: feat/v0.8-foundation

## Summary

- Total runtime skills: 53
- Standard-compliant skills: 1
- Legacy / needs-migration skills: 52
- Non-compliant skills: 52
- Duplicate skill IDs: 0
- Skills requiring merge: 0
- Broken dependencies: 0
- Unclassified runtime skills: 52
- Missing manifest after metadata import: 0
- Missing references after metadata import: 0
- Skills with Nghia Lam hard-code: 51
- Missing internal markdown references: 43
- Legal references scanned: 1087
- Effective references: 0
- Expired references: 0
- Superseded references: 0
- Pending verification references: 1087
- Unknown references: 0
- References missing registry: 0
- Pending Legal Registry documents: 934

## Skill Inventory

| Skill ID | Group | Version | Status | Path | Manifest | References | Tests | Risk |
|---|---|---:|---|---|---|---|---|---|
| quan-tri-bo-skill-xa | common | 0.8.0 | foundation | skills/common/quan-tri-bo-skill-xa | present | present | present | high |
| 52 imported legacy runtime skills | unclassified | 0.0.0/legacy | legacy_imported | skills/unclassified/* | generated | generated | generated placeholders | medium/high |

## Compliance

`quan-tri-bo-skill-xa` has the required foundation structure:

- `SKILL.md`
- `manifest.yaml`
- `references.yaml`
- `CHANGELOG.md`
- `tests/normal.yaml`
- `tests/edge-cases.yaml`
- `tests/authority.yaml`

The validator exits successfully for the current inventory and reports only pending legal verification findings for imported legacy references.

## Duplicates

Duplicate runtime skill IDs have been resolved. The foundation `skills/common/quan-tri-bo-skill-xa` is canonical. The source-library legacy `quan-tri-bo-skill-xa` was preserved as historical migration material under `reports/repository-audit/legacy-source/quan-tri-bo-skill-xa` and is no longer counted in the runtime skill registry.

## Skills To Merge

No skills were merged in this pass. The legacy `quan-tri-bo-skill-xa` remains available as source material for later selective migration into the canonical foundation management skill.

## Missing Skills

The specification states that the source material mentions "27 new skills", while the detailed count currently adds up to 24 codes by category: A=7, B=2, C=6, D=2, E=3, F=1, G=1, H=2.

No authoritative detailed skill IDs are present in the inspected root specification documents. The official v0.8.0 scope should therefore stay limited to foundation work and should not create extra skill IDs to force the count to 27.

## Hard-Coded Locality Data

51 imported legacy runtime skills contain hard-coded Nghia Lam locality context. This was preserved intentionally to avoid changing business meaning during import.

The repository does include a province-level scaffold, `legal/provinces/nghe-an.yaml`, because the architecture explicitly requires an Nghe An provincial registry file. It is empty and makes no legal status assertion.

## Legal Risks

- 1087 legal reference occurrences are scanned from current runtime skills.
- 934 unique pending Legal Registry document records were created in `legal/national.yaml`.
- All imported legal records are `pending_verification`; no `effective` status was asserted.
- No missing-registry references remain after this initial extraction because every extracted raw citation was mapped to a pending registry ID.
- The extraction is intentionally conservative and requires legal review before any authority, validity, expiry, or supersession conclusion is used operationally.

## Dependency Risks

- Python package dependencies are intentionally avoided; tooling uses the standard library.
- Registry files are JSON-compatible YAML to avoid an unpinned YAML parser dependency in v0.8 foundation.
- GitHub issue creation for legal audit findings is represented in the schedule policy but should be wired to authenticated GitHub CLI/API in a later issue.
- The local Windows `python` launcher points to an inaccessible WindowsApps stub in this environment. The script interface is still `python scripts/commune_skills.py --repo . <command>`, but this machine must use a valid Python on PATH or the PowerShell wrapper with `$env:PYTHON` set.

## Repository Hygiene

- Added `.gitignore` for Python caches, virtual environments, env files, and OS metadata.
- Added `.gitattributes` to reduce CRLF/LF churn.
- Removed `tests/__pycache__/` from Git tracking.

## Weekly Legal Audit

Latest report: `reports/legal-audit/2026-08-25.md`

Current result:

- Status: FINDINGS
- Skills scanned: 54
- References scanned: 1112
- Pending verification: 1112
- Missing registry: 0
- Critical: 0
- High: 0
- Medium: 1112
- GitHub issue: NONE in this local command run; issue creation remains a later GitHub integration task.

## Schedule

Codex automation exists with id `weekly-legal-audit-commune-ai-skills`.

Schedule-as-code is recorded in `core/scheduler/weekly-legal-audit.json`:

- Name: Weekly Legal Audit - Commune AI Skills
- Frequency: weekly
- Day/time: Monday 07:30
- Timezone: Asia/Bangkok
- Command: `python scripts/commune_skills.py --repo . legal-audit`

The active automation is currently a Codex thread heartbeat. Prefer converting it to a repository cron automation once this Git repository is registered as a saved Codex project.

## Recommended v0.8.0 Scope

Lock v0.8.0 to:

- repository hygiene;
- repository structure;
- `skill-registry.yaml` generated from actual inventory;
- Legal Registry file layout with no invented legal assertions;
- `quan-tri-bo-skill-xa`;
- inventory, validation, and legal-audit commands;
- weekly audit schedule definition and restore instructions;
- tests for manifest validation, legal status handling, missing registry references, multiple references, dependency failure, and audit report generation.

Defer all domain skill creation and the unresolved 24-vs-27 catalog decision to the next scoped issue or milestone.

## Migration Classification

- P0: 18
- P1: 34
- P2: 0
- P3: 0
- Batch 1 legal triage file: `reports/legal-audit/legal-triage-batch-01.md`
- Legal verification queue: `legal/verification-queue.yaml`
- Localization backlog: `reports/repository-audit/localization-backlog.md`

## Source Import

Source library: `D:\1.Skill_dieu_hanh_xa`

Imported scope:

- included: `D:\1.Skill_dieu_hanh_xa\skills\*`
- excluded: `backup/`, `outputs/`, `vanban-goc/`, and `chuan/` because they are backup/output/source-standard areas rather than active skill directories

Import report: `reports/repository-audit/source-library-inventory.md`

Migration backlog: `reports/repository-audit/skill-migration-backlog.md`
