# SCHEDULE_WEEKLY_LEGAL_AUDIT.md

## Owner skill
`quan-tri-bo-skill-xa`

## Objective
Run a weekly audit across the complete skill library to identify skills that cite legal documents that are expired, superseded, pending verification, or inconsistent with the Legal Registry.

## Schedule
Recommended default:
- Frequency: weekly
- Day: Monday
- Time: 07:30
- Time zone: Asia/Bangkok
- Execution mode: Codex scheduled/background task associated with the repository/project.

If the installed Codex surface exposes `/schedule`, create the schedule there. If the exact slash-command UX differs, create the equivalent Codex scheduled task/automation. The schedule requirement is functional; do not weaken it because the surface uses different wording.

## Scheduled task prompt
```text
Run the `quan-tri-bo-skill-xa` weekly legal audit for this repository.

Requirements:
1. Work from the latest remote default branch; do not deploy anything.
2. Inventory every skill and every legal reference declared in `references.yaml` and detectable in SKILL.md.
3. Reconcile each reference against the Legal Registry.
4. Flag:
   - expired documents;
   - superseded documents;
   - documents with an effective/expiry date conflict;
   - missing registry entries;
   - pending/unverified legal references;
   - broken supersession/replacement chains;
   - a skill whose manifest `last_verified` is older than the configured legal-review threshold.
5. For each finding, report:
   - skill ID and path;
   - document number/title/registry ID;
   - current status;
   - replacement document if VERIFIED;
   - severity;
   - recommended next action.
6. Write a dated report to `reports/legal-audit/YYYY-MM-DD.md`.
7. If one or more actionable findings exist, create or update a GitHub issue titled:
   `[LEGAL-AUDIT] YYYY-MM-DD - stale or invalid legal references`
   and include the report summary.
8. Do NOT automatically replace citations, edit legal conclusions, merge, release, or deploy.
9. If no actionable issue exists, write a PASS report and do not create noise.
10. End with totals: skills scanned, references scanned, critical/high/medium findings, unverified references.
```

## Severity
- CRITICAL: expired/superseded legal basis currently used for authority, sanction, compulsory procedure, signing competence or decision validity.
- HIGH: outdated legal basis materially affects workflow or advice.
- MEDIUM: missing registry mapping, stale verification date, partial-effect ambiguity.
- LOW: metadata/documentation hygiene issue with no current legal effect.

## Output format
```markdown
# Weekly Legal Audit — YYYY-MM-DD
Status: PASS | FINDINGS

## Summary
- Skills scanned:
- References scanned:
- Critical:
- High:
- Medium:
- Low:
- Pending verification:

## Findings
| Severity | Skill | Legal document | Status | Verified replacement | Action |
|---|---|---|---|---|---|

## Unverified / unresolved
...

## GitHub issue
Created/updated: <issue reference or NONE>
```

## Non-destructive guard
The scheduled task is an auditor, not an autonomous legal editor. Any remediation must be a separate issue/branch/PR and follow test -> commit -> push -> CI -> release -> deploy.
