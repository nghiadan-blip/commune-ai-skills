# Initial Repository Audit - EPIC-00

Date: 2026-08-24
Scope: Repository contents available at audit time in `D:\2. Skill-dieu-hanh-codex`.

## Summary

- Pre-foundation skills found: 0
- Post-foundation skills found: 1
- Active/foundation skills: 1
- Standard-compliant skills: 1
- Skills needing repair: 0
- Duplicate skills: 0
- Skills requiring merge: 0
- Legal documents in registry: 0
- Legal references scanned: 0
- Unverified legal references: 0

## Skill Inventory

| Skill ID | Group | Version | Status | Path | Manifest | References | Tests | Risk |
|---|---|---:|---|---|---|---|---|---|
| quan-tri-bo-skill-xa | common | 0.8.0 | foundation | skills/common/quan-tri-bo-skill-xa | present | present | present | high |

## Duplicates

No duplicate skills were found in the repository contents available to this audit.

## Skills To Merge

No overlapping or merge candidates were found because the repository had no existing skills before `quan-tri-bo-skill-xa` was added as the required foundation skill.

## Missing Skills

The specification states that the source material mentions "27 new skills", while the detailed count currently adds up to 24 codes by category: A=7, B=2, C=6, D=2, E=3, F=1, G=1, H=2.

No authoritative detailed skill IDs are present in the repository documents inspected. The official v0.8.0 scope should therefore lock to:

- the repository foundation;
- the Legal Registry structure;
- `quan-tri-bo-skill-xa`;
- inventory and audit tooling;
- a documented unresolved catalog discrepancy: 27 claimed vs 24 counted.

Do not create additional skills to make the count reach 27.

## Structural Errors

- The directory initially contained only root specification documents and one `.docx` source file.
- The initial directory was not a Git repository; `git status`, `git branch --show-current`, and `git remote -v` all failed with "not a git repository".
- No existing `skills/`, `core/`, `legal/`, `profiles/`, `adapters/`, `reports/`, `tests/`, or `scripts/` folders existed before the foundation setup.
- No GitHub remote was available, so branch, commit, push, CI, and remote-SHA verification could not be completed in this workspace.

## Legal Risks

- No legal documents are registered yet.
- No skill currently cites a legal document, so no legal status can be asserted.
- Any future citation must be added to the Legal Registry with one of the allowed statuses and verification metadata.
- Do not treat empty registry files as evidence that no legal risk exists; they only mean no references are currently declared.

## Hard-Coded Local Data

No skill-specific hard-coded Nghia Lam data was found in active skills. The only locality-specific registry scaffold is `legal/provinces/nghe-an.yaml`, required by the architecture. The reusable profile is `profiles/commune.example.yaml` and contains no live commune identity.

## Missing Or Referenced Modules

The architecture references these modules, now created as placeholders for v0.8.0 foundation:

- `core/router`
- `core/skill-manager`
- `core/legal-registry`
- `core/validator`
- `core/scheduler`
- `core/updater`
- `adapters/codex`
- `adapters/claude-code`
- `adapters/openclaw`
- `adapters/hermes`
- `adapters/generic`

No implementation exists yet for router, updater, installers, adapters, release guard, backup, or GitHub issue synchronization beyond the initial legal audit command.

## Dependency Risks

- Python package dependencies are intentionally avoided in the first implementation; scripts use the standard library.
- YAML files are currently JSON-compatible YAML to avoid an unpinned PyYAML dependency.
- GitHub issue creation is documented in the audit flow but cannot run until the repository has a GitHub remote and an authenticated GitHub CLI/API integration.
- The saved Codex project list does not include `D:\2. Skill-dieu-hanh-codex` as a standalone Git project, so the schedule is currently a Codex thread heartbeat rather than a project cron automation.

## Recommended v0.8.0 Scope

Lock v0.8.0 to foundation work only:

- repository structure;
- initial `skill-registry.yaml` generated from actual inventory;
- Legal Registry file layout with no invented legal assertions;
- `quan-tri-bo-skill-xa`;
- inventory, validation, and legal-audit commands;
- weekly Codex automation definition;
- tests for manifest, references, legal statuses, dependency detection, and report generation;
- explicit blocker record for missing Git repository/remote.

Defer all business-domain skill creation and the unresolved 24-vs-27 catalog decision to the next scoped issue or milestone.
