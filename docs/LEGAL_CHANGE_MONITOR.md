# Legal Change Monitor

## Purpose

Legal Change Monitor is a guarded framework for detecting legal changes that may affect commune-level skills. It discovers candidates, normalizes metadata, compares them with the Legal Registry, assesses affected skills, and prepares queues and reports for human review.

It does not update `SKILL.md`, authority logic, workflow logic, runtime status, citation identity, releases, or deployments.

## Architecture

The pipeline is:

Discover -> Normalize -> Verify -> Compare -> Assess Impact -> Queue -> Human Review -> Update -> Test -> Release

The implementation is split into:

- `legal/source-policy.yaml`: source and no-auto-update policy.
- `legal/sources.yaml`: source registry.
- `legal/change-queue.yaml`: idempotent legal change queue.
- `legal/registry-relationship-schema.yaml`: relationship model for document and provision status.
- `legal_sources/`: source adapter package.
- `scripts/legal_change_monitor.py`: discovery, ingest, queue, and report CLI.
- `scripts/legal_impact_analyzer.py`: affected skill and impact analysis.
- `reports/legal-change/`: operator reports.
- `config/scheduler-legal-discovery.yaml`: config-only daily discovery job.

## Source Model

Every source entry has a `source_id`, type, authority, jurisdiction, tier, priority, enabled flag, update frequency, verification requirement, and notes.

Supported source types:

- `official_web`
- `api`
- `rss`
- `manual_url`
- `uploaded_file`

Supported jurisdictions:

- `country`
- `province`
- `commune`

Generic engine code must not hard-code commune names, officials, villages, local file paths, credentials, or machine-specific data.

## Source Tiers

Tier 1 sources are official issuing-authority or official legal registry sources.

Tier 2 sources are state agency republication or aggregation sources.

Tier 3 sources are commercial, blog, or general aggregation sources. Tier 3 is discovery-only and cannot by itself change `document_status`, confirm supersession, confirm effective status, or confirm citation identity.

## Candidate Lifecycle

The standard lifecycle is:

detected -> candidate -> pending_verification -> verified -> impact_assessed -> remediation_required -> under_review -> updated -> tested -> approved -> released

Additional terminal states:

- `rejected`
- `blocked`

The framework prevents `candidate -> verified` without evidence.

## Verification Policy

Document verification is separate from citation identity verification. A source may verify a document while a skill citation remains `probable`, `ambiguous`, or `unresolved`.

No monitor operation may convert probable, ambiguous, or unresolved identity to confirmed. Candidate replacement records always keep `safe_for_auto_apply: false`.

## Impact Levels

LEVEL 0: informational change. No skill logic impact.

LEVEL 1: reference update. Review `references.yaml`, provenance, changelog, and tests.

LEVEL 2: provision change. Keep the skill guarded until provision-level review is complete.

LEVEL 3: authority or procedure change. Human review is required for `SKILL.md`, workflow, authority tests, references, and changelog.

LEVEL 4: breaking legal change. Prepare a blocked recommendation, but do not auto-change runtime status in this milestone.

## Affected Skill Detection

The impact analyzer checks:

- direct canonical document references;
- raw citation mappings;
- provision verification queue;
- remediation queue;
- skill registry;
- dependency relationships.

## Remediation Workflow

Legal Change Monitor can append idempotent remediation proposals to `legal/remediation-queue.yaml` during `--scan`. Each item identifies the skill, old reference, candidate new reference, identity status, document status, affected provision, impact level, evidence, required action, and review status.

## User-Supplied Source

Manual URLs and uploaded files are accepted as candidates. Uploaded files are never authoritative by themselves and always carry `source_type: uploaded_file` plus `verification_required: true`.

Official URLs still require verification of issuing authority and document identity.

## Automatic Monitoring

`config/scheduler-legal-discovery.yaml` defines a config-only daily discovery job. It may scan, detect, queue, and report. It may not edit skills, confirm citation identity, change runtime status, release, or deploy.

Weekly Legal Audit remains separate and now includes Legal Change Monitor sections for detected documents, replacements, changed provisions, affected skills, authority-impacting changes, blocked recommendations, pending verification, and pending remediation.

## Manual Scan

Examples:

```bash
python scripts/legal_change_monitor.py --repo . --dry-run
python scripts/legal_change_monitor.py --repo . --scan
python scripts/legal_change_monitor.py --repo . --source manual-operator --document https://example.gov/document
python scripts/legal_change_monitor.py --repo . --document canon-example-document
python scripts/legal_change_monitor.py --repo . --ingest path/to/source.txt
```

Dry-run writes reports only and does not modify queues, registries, runtime skills, or skill registry.

## Local Document Rules

Province and commune documents must carry issuing authority, locality, document number, year, and official source before being treated as verified. The engine must not infer issuing authority from profile names, filenames, or skill names.

## No-Auto-Update Policy

The monitor must not:

- edit `SKILL.md`;
- rewrite authority logic;
- change runtime status;
- rewrite probable citations;
- convert candidate references to confirmed references;
- overwrite legal evidence.

## Operator Workflow

Automatic scan -> Candidate queue -> Verification -> Impact assessment -> Human approval -> Skill update branch -> Tests -> Commit -> Push -> Review -> Release

## Recovery And Idempotency

Candidate and change IDs are fingerprinted from document number, year/date, issuing authority, normalized title, content hash, and source URL. Re-running monitor commands does not duplicate existing queue or remediation items.

If a scan is interrupted, rerun the same command. Existing queue entries are preserved and merged by stable keys.

## Scheduler Integration

The daily discovery scheduler is config-only in this milestone. External automation can be created later after repository review and approval.
