# Initial Repository Audit - EPIC-00

Date: 2026-08-25
Repository: nghiadan-blip/commune-ai-skills
Baseline commit: c7cdbf791dd9dc13a5ababd17980683528b2c7d3
Working branch: feat/v0.8-foundation

## Summary

- Total skills: 1
- Standard-compliant skills: 1
- Non-compliant skills: 0
- Duplicate skills: 0
- Skills requiring merge: 0
- Broken dependencies: 0
- Legal references scanned: 0
- Effective references: 0
- Expired references: 0
- Superseded references: 0
- Pending verification references: 0
- Unknown references: 0
- References missing registry: 0

## Skill Inventory

| Skill ID | Group | Version | Status | Path | Manifest | References | Tests | Risk |
|---|---|---:|---|---|---|---|---|---|
| quan-tri-bo-skill-xa | common | 0.8.0 | foundation | skills/common/quan-tri-bo-skill-xa | present | present | present | high |

## Compliance

`quan-tri-bo-skill-xa` has the required foundation structure:

- `SKILL.md`
- `manifest.yaml`
- `references.yaml`
- `CHANGELOG.md`
- `tests/normal.yaml`
- `tests/edge-cases.yaml`
- `tests/authority.yaml`

The validator reports no findings for the current inventory.

## Duplicates

No duplicate skills were found.

## Skills To Merge

No overlapping or merge candidates were found.

## Missing Skills

The specification states that the source material mentions "27 new skills", while the detailed count currently adds up to 24 codes by category: A=7, B=2, C=6, D=2, E=3, F=1, G=1, H=2.

No authoritative detailed skill IDs are present in the inspected root specification documents. The official v0.8.0 scope should therefore stay limited to foundation work and should not create extra skill IDs to force the count to 27.

## Hard-Coded Locality Data

No active skill contains hard-coded Nghia Lam official names, villages, secrets, tokens, or local machine paths.

The repository does include a province-level scaffold, `legal/provinces/nghe-an.yaml`, because the architecture explicitly requires an Nghe An provincial registry file. It is empty and makes no legal status assertion.

## Legal Risks

- No legal documents are registered yet.
- No active skill currently declares legal references.
- Empty registry files are not evidence that legal risk is absent; they only mean no references are declared yet.
- Future legal citations must be added to the Legal Registry with verification metadata and one of the allowed statuses.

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

- Status: PASS
- Skills scanned: 1
- References scanned: 0
- Findings: 0
- GitHub issue: NONE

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
