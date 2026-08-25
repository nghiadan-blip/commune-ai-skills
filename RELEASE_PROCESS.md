# RELEASE_PROCESS.md

## Mandatory release chain
1. Create scoped branch.
2. Implement and update tests.
3. Run validator and legal checks.
4. Commit.
5. Push branch to GitHub.
6. Review/merge according to repository policy.
7. Confirm target SHA exists on `origin`.
8. Update VERSION and CHANGELOG.
9. Tag `vMAJOR.MINOR.PATCH`.
10. Push tag.
11. Create GitHub Release and release artifact/checksum.
12. Backup target environment.
13. Deploy only the released SHA/tag.
14. Smoke test.
15. Record deployment manifest.
16. Roll back immediately if smoke test fails.

## Hard stop conditions
- Dirty working tree.
- Unpushed local commits.
- Red CI.
- Version/tag mismatch.
- Missing release artifact.
- Failed backup.
- Unknown rollback target.
