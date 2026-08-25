# ARCHITECTURE.md

## Target repository
```text
commune-ai-skills/
├── AGENTS.md
├── VERSION
├── CHANGELOG.md
├── core/
│   ├── router/
│   ├── skill-manager/
│   ├── legal-registry/
│   ├── validator/
│   ├── scheduler/
│   └── updater/
├── skills/
│   ├── party/
│   ├── hdnd/
│   ├── administration/
│   ├── economy/
│   ├── social/
│   ├── justice-security/
│   ├── mttq/
│   └── common/
├── legal/
│   ├── national.yaml
│   └── provinces/
│       └── nghe-an.yaml
├── profiles/
│   ├── commune.example.yaml
│   └── nghia-lam.yaml
├── adapters/
│   ├── codex/
│   ├── claude-code/
│   ├── openclaw/
│   ├── hermes/
│   └── generic/
├── installer/
├── scripts/
├── tests/
├── reports/
│   └── legal-audit/
└── docs/
```

## Architectural principles
- Core logic is locality-neutral.
- Locality data lives in profiles and provincial/local legal registries.
- Legal references are machine-readable.
- Router supports multi-skill questions.
- Scheduler invokes auditable, non-destructive maintenance routines.
- Deployment is release-based, never workspace-based.
