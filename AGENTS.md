# AGENTS.md — Commune AI Skills Platform

## 1. Mission
Build and maintain a deployable, versioned, legally-auditable skills platform for commune-level government workflows.

## 2. Non-negotiable engineering rules
1. GitHub is the single source of truth.
2. Never modify production directly.
3. Never deploy uncommitted or unpushed work.
4. Every deployable version must exist on `origin` and have a verified Git SHA.
5. Release order is mandatory:
   `inspect -> implement -> test -> validate -> commit -> push -> CI -> tag/release -> backup -> deploy -> smoke test`.
6. Stop deployment when any guard fails.
7. Do not hard-code commune-specific names, officials, villages, local paths, secrets, tokens, or machine-specific data in core skills.
8. Legal references must be tracked in the Legal Registry with a verification status.
9. Do not present unverified legal authority as confirmed.
10. Never delete legal history. Mark superseded/expired records and preserve traceability.
11. A skill is not complete with only `SKILL.md`: it requires manifest, references, tests, and changelog.
12. Any change in authority, procedure, legal basis, signing competence, or legal validity is high-risk and requires review.

## 3. Repository discipline
- Use feature/fix/chore branches.
- Keep commits scoped and descriptive.
- Update `CHANGELOG.md` for release-visible changes.
- Update skill changelog for skill-specific legal/content changes.
- `git status` must be clean before release/deploy.
- Verify remote contains HEAD before deployment.
- Version uses Semantic Versioning.

## 4. Mandatory checks before commit
- Run schema/manifest validation.
- Run skill structural validation.
- Run legal-reference validation.
- Run unit/integration tests affected by the change.
- Scan for secrets and hard-coded local information.

## 5. Mandatory checks before deployment
- `git status --porcelain` returns empty.
- Current SHA exists on `origin`.
- CI is green.
- `VERSION` matches release tag.
- Release artifact exists with checksum.
- Backup succeeds.
- Rollback target is known.

## 6. Weekly legal audit
The skill `quan-tri-bo-skill-xa` owns the weekly legal audit.
A scheduled Codex task must run weekly (recommended default: Monday 07:30, Asia/Bangkok) and:
1. Synchronize/read the latest default branch.
2. Inventory all skills and `references.yaml`.
3. Compare referenced documents with Legal Registry.
4. Detect `expired`, `superseded`, invalid effective-date ranges, missing verification, and unresolved replacement chains.
5. Produce a dated report.
6. List each affected skill and each legal document.
7. Open/update a GitHub issue when actionable findings exist.
8. Never auto-edit legal citations or deploy fixes without review.

## 7. Safety rule for legal changes
If the replacement legal document is not verified, report it as `PENDING_VERIFICATION`. Do not infer a substitute source.

## 8. Definition of done
A task is done only when its scope, tests, validation, changelog, GitHub state, and release/deploy gates (if applicable) are complete.
