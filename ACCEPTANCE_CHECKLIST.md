# ACCEPTANCE_CHECKLIST.md

## Release acceptance
- [ ] Scope/version documented.
- [ ] All required files present.
- [ ] Skill schema validation passes.
- [ ] Legal registry validation passes.
- [ ] Tests pass.
- [ ] No Critical unresolved legal findings.
- [ ] No secrets/local hard-coded values.
- [ ] Git working tree clean.
- [ ] Release SHA exists on GitHub.
- [ ] Tag and GitHub Release created before deployment.
- [ ] Artifact checksum published.
- [ ] Backup completed.
- [ ] Deploy uses released SHA/tag only.
- [ ] Smoke test passes.
- [ ] Deployment manifest stored.

## Weekly legal-audit acceptance
- [ ] Scheduled task exists and is enabled.
- [ ] Weekly cadence and timezone are correct.
- [ ] Complete library is scanned.
- [ ] Expired/superseded/unverified references are detected.
- [ ] Dated report is produced.
- [ ] Actionable findings create/update one GitHub issue.
- [ ] No autonomous legal edits are performed.
