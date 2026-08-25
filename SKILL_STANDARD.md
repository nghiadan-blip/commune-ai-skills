# SKILL_STANDARD.md

## Required structure
```text
skills/<group>/<skill-id>/
├── SKILL.md
├── manifest.yaml
├── references.yaml
├── CHANGELOG.md
└── tests/
    ├── normal.yaml
    ├── edge-cases.yaml
    └── authority.yaml
```

## Required manifest fields
```yaml
id: quan-tri-bo-skill-xa
name: Quản trị bộ skill cấp xã
version: 1.0.0
status: stable
scope:
  level: commune
  domain: common
risk_level: high
dependencies: []
last_verified: 2026-08-24
```

## Required reference fields
Each cited legal document must have a stable registry ID, status and verification metadata. A citation that cannot be mapped to the registry is a validation finding.

## High-risk behavior
The following require explicit tests: authority, administrative sanctions, legal procedure, effective dates, signing competence, document validity, and replacement/supersession.
