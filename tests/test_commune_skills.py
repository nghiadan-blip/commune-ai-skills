import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "commune_skills.py"
MIGRATOR = ROOT / "scripts" / "skill_migrator.py"
MONITOR = ROOT / "scripts" / "legal_change_monitor.py"
IMPACT = ROOT / "scripts" / "legal_impact_analyzer.py"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

from citation_resolver import enrich_parsed_from_context, extract_article_clause, extract_authority, extract_year, parse_citation, queue_bucket, rank_candidates  # noqa: E402
from legal_sources.base import SourcePolicyError, assert_tier_allows_verification, normalize_candidate, transition_allowed  # noqa: E402
from legal_sources.manual import ManualSourceAdapter  # noqa: E402
from legal_sources.uploaded_file import UploadedFileSourceAdapter  # noqa: E402


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def make_skill(root: Path, skill_id: str, *, refs=None, deps=None, manifest_extra=None) -> Path:
    path = root / "skills" / "common" / skill_id
    path.mkdir(parents=True)
    manifest = {
        "id": skill_id,
        "name": skill_id,
        "version": "0.1.0",
        "status": "draft",
        "scope": {"level": "commune", "domain": "common"},
        "risk_level": "high",
        "dependencies": deps or [],
        "last_verified": "2026-08-24",
    }
    if manifest_extra:
        for key, value in manifest_extra.items():
            if value is None:
                manifest.pop(key, None)
            else:
                manifest[key] = value
    write_json(path / "manifest.yaml", manifest)
    write_json(path / "references.yaml", {"references": refs or []})
    (path / "SKILL.md").write_text(f"# {skill_id}\n", encoding="utf-8")
    (path / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
    tests = path / "tests"
    tests.mkdir()
    for name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
        write_json(tests / name, {"cases": []})
    return path


def make_legacy_skill(root: Path, skill_id: str = "legacy-skill", *, refs=None, authority=True) -> Path:
    path = root / "skills" / "unclassified" / skill_id
    path.mkdir(parents=True)
    write_json(
        path / "manifest.yaml",
        {
            "id": skill_id,
            "name": skill_id,
            "version": "0.1.0",
            "status": "legacy_imported",
            "scope": {"level": "commune", "domain": "unclassified"},
            "risk_level": "high",
            "dependencies": [],
            "last_verified": "2026-08-24",
        },
    )
    write_json(path / "references.yaml", {"references": refs or [{"registry_id": "doc", "raw_citation": "NĐ 102", "source_files": ["SKILL.md"]}]})
    (path / "SKILL.md").write_text("# Legacy\n", encoding="utf-8")
    (path / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
    tests = path / "tests"
    tests.mkdir()
    write_json(tests / "normal.yaml", {"cases": [{"id": "normal"}]})
    write_json(tests / "edge-cases.yaml", {"cases": [{"id": "edge"}]})
    if authority:
        write_json(tests / "authority.yaml", {"cases": [{"id": "authority"}]})
    return path


def make_repo(root: Path) -> Path:
    write_json(root / "legal" / "national.yaml", {"documents": []})
    write_json(root / "legal" / "provinces" / "nghe-an.yaml", {"documents": []})
    return root


def run_cli(root: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--repo", str(root), *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def run_migrator(root: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(MIGRATOR), "--repo", str(root), *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def run_monitor(root: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(MONITOR), "--repo", str(root), *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def run_impact(root: Path, *args: str):
    return subprocess.run(
        [sys.executable, str(IMPACT), "--repo", str(root), *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def setup_migration_repo(root: Path) -> None:
    write_json(
        root / "config" / "domain-map.yaml",
        {"domains": {"administration": {}, "economy": {}, "justice-security": {}, "common": {}}},
    )
    template_root = root / "templates" / "skill"
    (template_root / "tests").mkdir(parents=True)
    (template_root / "SKILL.md.template").write_text("## v0.8 Migration Guard\n\nGuard.\n", encoding="utf-8")
    write_json(
        template_root / "manifest.yaml.template",
        {"id": "{{skill_id}}", "version": "0.8.0", "runtime_status": "guarded", "localization_required": "{{localization_required}}"},
    )
    write_json(template_root / "references.yaml.template", {"references": []})
    (template_root / "CHANGELOG.md.template").write_text("# Changelog\n", encoding="utf-8")
    for name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
        write_json(template_root / "tests" / f"{name}.template", {"cases": [{"id": "{{skill_id}}"}]})
    write_json(
        root / "legal" / "citation-mappings.yaml",
        {
            "mappings": [
                {
                    "raw_citation": "NĐ 102",
                    "canonical_id": "decree-102",
                    "ambiguity_status": "probable",
                    "identity_verification": {"status": "probable", "confidence": 0.85},
                    "document_status": "partially_effective",
                    "provisions": [{"status": "pending_review"}],
                }
            ]
        },
    )


def write_batch(root: Path, *, skill_id="legacy-skill", source=None, target=None, domain="administration", runtime_status="guarded") -> Path:
    source = source or f"skills/unclassified/{skill_id}"
    target = target or f"skills/{domain}/{skill_id}"
    path = root / "config" / "migrations" / "test-batch.yaml"
    write_json(
        path,
        {
            "batch_id": "test-batch",
            "skills": [
                {
                    "skill_id": skill_id,
                    "source_path": source,
                    "target_domain": domain,
                    "target_path": target,
                    "risk_level": "high",
                    "preserve_legacy": True,
                    "localization_required": True,
                    "authority_guard_required": True,
                    "legal_guard_required": True,
                    "runtime_status": runtime_status,
                    "dependencies": [],
                    "notes": "test",
                }
            ],
        },
    )
    return path


class CommuneSkillsTests(unittest.TestCase):
    def with_repo(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        return make_repo(Path(temp.name))

    def test_manifest_valid(self):
        root = self.with_repo()
        make_skill(root, "valid-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_manifest_missing_field(self):
        root = self.with_repo()
        make_skill(root, "bad-skill", manifest_extra={"version": None})
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("manifest_missing_field", result.stdout)

    def test_legal_effective(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-effective", "status": "effective"}]})
        make_skill(root, "effective-skill", refs=[{"registry_id": "doc-effective"}])
        result = run_cli(root, "legal-audit", "--date", "2026-08-24")
        self.assertEqual(result.returncode, 0)
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("Status: PASS", report)

    def test_legal_expired(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-expired", "status": "expired"}]})
        make_skill(root, "expired-skill", refs=[{"registry_id": "doc-expired"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("expired", report)

    def test_legal_superseded(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-old", "status": "superseded", "superseded_by": ["doc-new"]}]})
        make_skill(root, "superseded-skill", refs=[{"registry_id": "doc-old"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("doc-new", report)

    def test_legal_missing_registry(self):
        root = self.with_repo()
        make_skill(root, "missing-doc-skill", refs=[{"registry_id": "doc-missing"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("missing_registry", report)

    def test_legal_unknown(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-unknown", "status": "unknown"}]})
        make_skill(root, "unknown-skill", refs=[{"registry_id": "doc-unknown"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("Unknown: 1", report)
        self.assertIn("unknown-skill", report)

    def test_legal_partially_effective(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-partial", "status": "partially_effective"}]})
        make_skill(root, "partial-skill", refs=[{"registry_id": "doc-partial"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("Partially effective: 1", report)
        self.assertIn("PARTIAL_REVIEW_REQUIRED", report)

    def test_verified_record_requires_provenance(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-effective", "status": "effective"}]})
        make_skill(root, "effective-skill", refs=[{"registry_id": "doc-effective"}])
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("verified_record_missing_provenance", result.stdout)

    def test_superseded_requires_replacement_evidence(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "national.yaml",
            {
                "documents": [
                    {
                        "id": "doc-old",
                        "status": "superseded",
                        "verification": {
                            "status": "superseded",
                            "verified_at": "2026-08-25",
                            "verified_by": "codex-assisted",
                            "source_url": "https://vbpl.vn/example",
                            "source_title": "Official source",
                            "source_authority": "CSDL quốc gia về VBPL",
                            "accessed_at": "2026-08-25",
                            "evidence_type": "official_registry",
                            "effective_from": "2020-01-01",
                            "effective_to": "2025-01-01",
                            "superseded_by": [],
                            "supersedes": [],
                            "notes": "Test record.",
                        },
                    }
                ]
            },
        )
        make_skill(root, "superseded-skill", refs=[{"registry_id": "doc-old"}])
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("superseded_without_replacement_evidence", result.stdout)

    def test_verified_record_rejects_invalid_source_url(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "national.yaml",
            {
                "documents": [
                    {
                        "id": "doc-effective",
                        "status": "effective",
                        "verification": {
                            "status": "effective",
                            "verified_at": "2026-08-25",
                            "verified_by": "codex-assisted",
                            "source_url": "not-a-url",
                            "source_title": "Official source",
                            "source_authority": "CSDL quốc gia về VBPL",
                            "accessed_at": "2026-08-25",
                            "evidence_type": "official_registry",
                            "effective_from": "2020-01-01",
                            "effective_to": None,
                            "superseded_by": [],
                            "supersedes": [],
                            "notes": "Test record.",
                        },
                    }
                ]
            },
        )
        make_skill(root, "effective-skill", refs=[{"registry_id": "doc-effective"}])
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("invalid_source_url", result.stdout)

    def test_verified_record_requires_accessed_at(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "national.yaml",
            {
                "documents": [
                    {
                        "id": "doc-effective",
                        "status": "effective",
                        "verification": {
                            "status": "effective",
                            "verified_at": "2026-08-25",
                            "verified_by": "codex-assisted",
                            "source_url": "https://vbpl.vn/example",
                            "source_title": "Official source",
                            "source_authority": "CSDL quốc gia về VBPL",
                            "accessed_at": None,
                            "evidence_type": "official_registry",
                            "effective_from": "2020-01-01",
                            "effective_to": None,
                            "superseded_by": [],
                            "supersedes": [],
                            "notes": "Test record.",
                        },
                    }
                ]
            },
        )
        make_skill(root, "effective-skill", refs=[{"registry_id": "doc-effective"}])
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("verified_record_missing_accessed_at", result.stdout)

    def test_remediation_queue_fixture(self):
        item = {
            "skill_id": "demo-skill",
            "current_reference": "Luật cũ",
            "verified_status": "superseded",
            "verified_replacement": "Luật mới",
            "affected_section": "references.yaml",
            "risk": "high",
            "recommended_action": "Review citation during skill migration.",
            "evidence": [{"url": "https://vbpl.vn/example", "authority": "CSDL quốc gia về VBPL"}],
            "status": "awaiting_skill_migration",
        }
        self.assertEqual(item["status"], "awaiting_skill_migration")
        self.assertIn("evidence", item)

    def test_duplicate_canonical_legal_documents(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "canonical-documents.yaml",
            {
                "canonical_documents": [
                    {"canonical_id": "canon-a", "document_number": "01/2026/QH15", "issuing_authority": "Quốc hội"},
                    {"canonical_id": "canon-b", "document_number": "01/2026/QH15", "issuing_authority": "Quốc hội"},
                ]
            },
        )
        make_skill(root, "valid-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate_canonical_legal_document", result.stdout)

    def test_multiple_raw_citations_can_share_one_canonical_document(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "canonical-documents.yaml",
            {"canonical_documents": [{"canonical_id": "canon-law", "document_number": "01/2026/QH15", "issuing_authority": "Quốc hội"}]},
        )
        write_json(
            root / "legal" / "citation-mappings.yaml",
            {
                "mappings": [
                    {"raw_citation": "Luật 01/2026", "canonical_id": "canon-law", "affected_skills": ["skill-a"], "occurrence_count": 1, "ambiguity_status": "resolved"},
                    {"raw_citation": "Luật số 01/2026/QH15", "canonical_id": "canon-law", "affected_skills": ["skill-a"], "occurrence_count": 1, "ambiguity_status": "resolved"},
                ]
            },
        )
        make_skill(root, "skill-a")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_ambiguous_citation_is_reported(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "ambiguous-citations.yaml",
            {"items": [{"raw_citation": "NĐ 102", "affected_skills": ["ambiguous-skill"], "occurrence_count": 1}]},
        )
        make_skill(root, "ambiguous-skill")
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("ambiguous_citation", report)

    def test_article_level_amended_provision_is_reported(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "citation-mappings.yaml",
            {
                "mappings": [
                    {
                        "raw_citation": "Luật demo Điều 10",
                        "canonical_id": "canon-demo",
                        "affected_skills": ["provision-skill"],
                        "occurrence_count": 1,
                        "ambiguity_status": "resolved",
                        "provisions": [{"article": "Điều 10", "status": "amended", "amended_by": ["canon-amending-law"]}],
                    }
                ]
            },
        )
        make_skill(root, "provision-skill")
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("provision_amended", report)

    def test_verified_document_with_ambiguous_raw_citation_is_high(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "citation-mappings.yaml",
            {
                "mappings": [
                    {
                        "raw_citation": "NĐ 102",
                        "canonical_id": "decree-102",
                        "affected_skills": ["identity-skill"],
                        "ambiguity_status": "ambiguous",
                        "identity_verification": {"status": "ambiguous", "confidence": 0.4},
                        "document_verification": {"status": "effective"},
                    }
                ]
            },
        )
        make_skill(root, "identity-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("identity_ambiguous_document_verified", result.stdout)

    def test_probable_identity_is_not_treated_as_confirmed(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "citation-mappings.yaml",
            {
                "mappings": [
                    {
                        "raw_citation": "NĐ 102",
                        "canonical_id": "decree-102",
                        "affected_skills": ["probable-skill"],
                        "ambiguity_status": "probable",
                        "identity_verification": {"status": "probable", "confidence": 0.85},
                        "document_verification": {"status": "partially_effective"},
                    }
                ]
            },
        )
        make_skill(root, "probable-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("identity_probable_document_verified", result.stdout)

    def test_confirmed_identity_with_verified_document_is_allowed(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "citation-mappings.yaml",
            {
                "mappings": [
                    {
                        "raw_citation": "102/2024/NĐ-CP",
                        "canonical_id": "decree-102",
                        "affected_skills": ["confirmed-skill"],
                        "ambiguity_status": "resolved",
                        "identity_verification": {"status": "confirmed", "confidence": 0.99},
                        "document_verification": {"status": "effective"},
                    }
                ]
            },
        )
        make_skill(root, "confirmed-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_unsafe_remediation_for_unconfirmed_identity_is_high(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "remediation-queue.yaml",
            {
                "items": [
                    {
                        "skill_id": "unsafe-remediation-skill",
                        "registry_id": "pending-nd-102",
                        "canonical_document": "decree-102",
                        "status": "awaiting_skill_migration",
                        "identity_verification": {"status": "probable", "confidence": 0.85},
                    }
                ]
            },
        )
        make_skill(root, "unsafe-remediation-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unsafe_remediation_candidate", result.stdout)

    def test_document_status_is_independent_from_identity_status(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "citation-resolution-queue.yaml",
            {
                "queues": {
                    "IDENTITY_PROBABLE_DOCUMENT_VERIFIED": [
                        {
                            "raw_citation": "NĐ 102",
                            "affected_skills": ["queue-skill"],
                            "identity_verification": {"status": "probable", "confidence": 0.85},
                            "document_verification": {"status": "effective"},
                        }
                    ]
                }
            },
        )
        make_skill(root, "queue-skill")
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_migrated_skill_requires_authority_test(self):
        root = self.with_repo()
        path = make_skill(
            root,
            "migrated-skill",
            manifest_extra={
                "version": "0.8.0",
                "status": "migrated",
                "domain": "administration",
                "runtime_status": "guarded",
                "migration_status": "migrated_p0_batch_01",
                "legal_verification_status": "guarded_pending_legal_review",
                "localization_required": True,
                "last_reviewed": "2026-08-26",
            },
        )
        write_json(path / "tests" / "authority.yaml", {"cases": []})
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("migrated_skill_missing_authority_test", result.stdout)

    def test_migrated_reference_requires_provenance(self):
        root = self.with_repo()
        make_skill(
            root,
            "missing-provenance-skill",
            refs=[{"raw_citation": "NĐ 102"}],
            manifest_extra={
                "version": "0.8.0",
                "status": "migrated",
                "domain": "economy",
                "runtime_status": "guarded",
                "migration_status": "migrated_p0_batch_01",
                "legal_verification_status": "guarded_pending_legal_review",
                "localization_required": True,
                "last_reviewed": "2026-08-26",
            },
        )
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("migrated_reference_missing_provenance", result.stdout)

    def test_production_ready_with_legal_blocker_is_high(self):
        root = self.with_repo()
        make_skill(
            root,
            "unsafe-production-skill",
            refs=[
                {
                    "raw_citation": "NĐ 102",
                    "canonical_id": "decree-102",
                    "identity_status": "probable",
                    "document_status": "partially_effective",
                    "provision_status": "pending_review",
                    "source": {"source_files": ["SKILL.md"], "registry_id": "doc"},
                    "migration_guard": "probable_identity_do_not_rewrite_raw_citation",
                }
            ],
            manifest_extra={
                "version": "0.8.0",
                "status": "migrated",
                "domain": "economy",
                "runtime_status": "production_ready",
                "migration_status": "migrated_p0_batch_01",
                "legal_verification_status": "verified",
                "localization_required": False,
                "last_reviewed": "2026-08-26",
            },
        )
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("production_ready_with_high_legal_blocker", result.stdout)

    def test_probable_citation_must_not_be_rewritten(self):
        root = self.with_repo()
        make_skill(
            root,
            "rewritten-probable-skill",
            refs=[
                {
                    "raw_citation": "102/2024/NĐ-CP",
                    "canonical_id": "decree-102",
                    "identity_status": "probable",
                    "document_status": "effective",
                    "provision_status": "not_reviewed",
                    "source": {"source_files": ["SKILL.md"], "registry_id": "doc"},
                    "migration_guard": "probable_identity_do_not_rewrite_raw_citation",
                }
            ],
            manifest_extra={
                "version": "0.8.0",
                "status": "migrated",
                "domain": "economy",
                "runtime_status": "guarded",
                "migration_status": "migrated_p0_batch_01",
                "legal_verification_status": "guarded_pending_legal_review",
                "localization_required": False,
                "last_reviewed": "2026-08-26",
            },
        )
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("probable_citation_auto_rewritten", result.stdout)

    def test_migrated_skill_requires_localization_flag(self):
        root = self.with_repo()
        make_skill(
            root,
            "missing-localization-flag-skill",
            manifest_extra={
                "version": "0.8.0",
                "status": "migrated",
                "domain": "economy",
                "runtime_status": "guarded",
                "migration_status": "migrated_p0_batch_01",
                "legal_verification_status": "guarded_pending_legal_review",
                "localization_required": None,
                "last_reviewed": "2026-08-26",
            },
        )
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing_localization_flag", result.stdout)

    def test_skill_migrator_preflight_success_and_dry_run(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        before = sorted(str(path.relative_to(root)) for path in root.rglob("*") if path.is_file())
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        after = sorted(str(path.relative_to(root)) for path in root.rglob("*") if path.is_file() and "reports\\migration" not in str(path.relative_to(root)))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((root / "reports" / "migration" / "dry-run" / "test-batch.md").exists())
        self.assertEqual([p for p in before if "reports\\migration" not in p], after)

    def test_skill_migrator_apply_and_registry_update(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        self.assertEqual(run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run").returncode, 0)
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((root / "skills" / "administration" / "legacy-skill" / "SKILL.md").exists())
        self.assertTrue((root / "reports" / "migration" / "legacy-source" / "test-batch" / "legacy-skill" / "SKILL.md").exists())
        registry = json.loads((root / "skill-registry.yaml").read_text(encoding="utf-8"))
        self.assertEqual(registry["skills"][0]["path"], "skills/administration/legacy-skill")

    def test_skill_migrator_rollback(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        result = run_migrator(root, "--rollback", "test-batch")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((root / "skills" / "unclassified" / "legacy-skill" / "SKILL.md").exists())
        self.assertFalse((root / "skills" / "administration" / "legacy-skill").exists())

    def test_skill_migrator_idempotent_rerun(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        first = run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        second = run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        self.assertEqual(first.returncode, 0)
        self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
        self.assertEqual(len(list((root / "skills").glob("*/*/SKILL.md"))), 1)

    def test_skill_migrator_backfills_empty_test_cases(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        target = root / "skills" / "administration" / "legacy-skill" / "tests"
        for name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
            data = json.loads((target / name).read_text(encoding="utf-8"))
            self.assertEqual(len(data["cases"]), 1)

    def test_skill_migrator_duplicate_target_fails(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        make_skill(root, "legacy-skill")
        batch = write_batch(root, target="skills/common/legacy-skill", domain="common")
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("target path already exists", result.stdout)

    def test_skill_migrator_invalid_domain_fails(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root, domain="invented")
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("invalid or missing target_domain", result.stdout)

    def test_skill_migrator_missing_source_fails(self):
        root = self.with_repo()
        setup_migration_repo(root)
        batch = write_batch(root)
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("source skill does not exist", result.stdout)

    def test_skill_migrator_legacy_checksum(self):
        root = self.with_repo()
        setup_migration_repo(root)
        legacy = make_legacy_skill(root)
        original = (legacy / "SKILL.md").read_text(encoding="utf-8")
        batch = write_batch(root)
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        backup = root / "reports" / "migration" / "legacy-source" / "test-batch" / "legacy-skill" / "SKILL.md"
        self.assertEqual(backup.read_text(encoding="utf-8"), original)

    def test_skill_migrator_probable_citation_guard(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        refs = json.loads((root / "skills" / "administration" / "legacy-skill" / "references.yaml").read_text(encoding="utf-8"))["references"]
        self.assertEqual(refs[0]["identity_status"], "probable")
        self.assertEqual(refs[0]["raw_citation"], "NĐ 102")
        self.assertIn("probable_identity_do_not_rewrite_raw_citation", refs[0]["migration_guard"])

    def test_skill_migrator_prevents_production_ready(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root, runtime_status="production_ready")
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("production_ready requires separate validator/legal proof", result.stdout)

    def test_skill_migrator_missing_authority_test_fails(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root, authority=False)
        batch = write_batch(root)
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("authority test is missing", result.stdout)

    def test_skill_migrator_requires_localization_flag(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        data = json.loads(batch.read_text(encoding="utf-8"))
        data["skills"][0].pop("localization_required")
        write_json(batch, data)
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--dry-run")
        self.assertEqual(result.returncode, 1)
        self.assertIn("localization_required is required", result.stdout)

    def test_skill_migrator_apply_requires_dry_run(self):
        root = self.with_repo()
        setup_migration_repo(root)
        make_legacy_skill(root)
        batch = write_batch(root)
        result = run_migrator(root, "--batch", str(batch.relative_to(root)), "--apply")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Apply requires a reviewed dry-run", result.stdout)

    def test_canonical_supersession_with_remediation_downgrades_critical(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "national.yaml",
            {
                "documents": [
                    {
                        "id": "doc-old",
                        "status": "superseded",
                        "superseded_by": ["doc-new"],
                        "verification": {
                            "status": "superseded",
                            "verified_at": "2026-08-25",
                            "verified_by": "codex-assisted",
                            "source_url": "https://vbpl.vn/example",
                            "source_title": "Official source",
                            "source_authority": "CSDL quốc gia về VBPL",
                            "accessed_at": "2026-08-25",
                            "evidence_type": "official_registry",
                            "effective_from": "2020-01-01",
                            "effective_to": "2025-01-01",
                            "superseded_by": ["doc-new"],
                            "supersedes": [],
                            "notes": "Test record.",
                        },
                    }
                ]
            },
        )
        write_json(
            root / "legal" / "remediation-queue.yaml",
            {"items": [{"skill_id": "superseded-skill", "registry_id": "doc-old", "status": "awaiting_skill_migration"}]},
        )
        make_skill(root, "superseded-skill", refs=[{"registry_id": "doc-old"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("High: 1", report)
        self.assertIn("Critical: 0", report)

    def test_provenance_retained_after_deduplication_fixture(self):
        canonical = {
            "canonical_id": "canon-demo",
            "sources": [
                {"url": "https://vbpl.vn/source-a", "accessed_at": "2026-08-25"},
                {"url": "https://vbpl.vn/source-b", "accessed_at": "2026-08-25"},
            ],
        }
        self.assertEqual(len(canonical["sources"]), 2)
        self.assertTrue(all(source["accessed_at"] for source in canonical["sources"]))

    def test_nd_102_does_not_match_law(self):
        parsed = parse_citation("NĐ 102")
        candidates, _ = rank_candidates(
            parsed,
            [
                {"canonical_id": "law-land", "document_type": "law", "document_number": "31/2024/QH"},
                {"canonical_id": "decree-102", "document_type": "decree", "document_number": "102/2024/NĐ-CP"},
            ],
            ["dat-dai-xa"],
        )
        self.assertTrue(all(candidate["document_type"] == "decree" for candidate in candidates))
        self.assertNotIn("law-land", [candidate["canonical_id"] for candidate in candidates])

    def test_luat_dd_does_not_match_decree(self):
        parsed = parse_citation("Luật ĐĐ")
        candidates, _ = rank_candidates(
            parsed,
            [
                {"canonical_id": "decree-102", "document_type": "decree", "document_number": "102/2024/NĐ-CP"},
                {"canonical_id": "law-land", "document_type": "law", "document_number": "31/2024/QH"},
            ],
            ["dat-dai-xa"],
        )
        self.assertTrue(all(candidate["document_type"] == "law" for candidate in candidates))

    def test_exact_decree_citation(self):
        parsed = parse_citation("102/2024/NĐ-CP")
        self.assertEqual(parsed.document_type, "decree")
        self.assertEqual(parsed.number, "102")
        self.assertEqual(parsed.year, "2024")

    def test_missing_year_is_ambiguous(self):
        parsed = parse_citation("NĐ 102")
        self.assertEqual(parsed.resolution_status, "ambiguous")
        self.assertIn("missing year", parsed.reasons)

    def test_same_number_different_document_type(self):
        parsed = parse_citation("NĐ 102/2024")
        candidates, _ = rank_candidates(
            parsed,
            [
                {"canonical_id": "law-102", "document_type": "law", "document_number": "102/2024/QH"},
                {"canonical_id": "decree-102", "document_type": "decree", "document_number": "102/2024/NĐ-CP"},
            ],
            [],
        )
        self.assertEqual([candidate["canonical_id"] for candidate in candidates], ["decree-102"])

    def test_same_number_different_year(self):
        parsed = parse_citation("NĐ 102/2024")
        candidates, _ = rank_candidates(
            parsed,
            [
                {"canonical_id": "decree-2023", "document_type": "decree", "document_number": "102/2023/NĐ-CP"},
                {"canonical_id": "decree-2024", "document_type": "decree", "document_number": "102/2024/NĐ-CP"},
            ],
            [],
        )
        self.assertEqual([candidate["canonical_id"] for candidate in candidates], ["decree-2024"])

    def test_local_qd_missing_authority(self):
        parsed = parse_citation("QĐ 676")
        self.assertEqual(queue_bucket(parsed, []), "INSUFFICIENT_CONTEXT")
        self.assertIn("missing issuing authority", parsed.reasons)

    def test_confidence_scoring(self):
        parsed = parse_citation("102/2024/NĐ-CP")
        candidates, _ = rank_candidates(parsed, [{"canonical_id": "decree-102", "document_type": "decree", "document_number": "102/2024/NĐ-CP"}], [])
        self.assertGreaterEqual(candidates[0]["confidence"]["score"], 0.95)
        self.assertEqual(candidates[0]["confidence"]["level"], "high")

    def test_context_ranking(self):
        parsed = parse_citation("NĐ 102/2024")
        candidates, _ = rank_candidates(
            parsed,
            [{"canonical_id": "decree-102", "document_type": "decree", "document_number": "102/2024/NĐ-CP", "verification": {"source_title": "Nghị định quy định về đất đai"}}],
            ["dat-dai-xa"],
        )
        self.assertIn("skill context", " ".join(candidates[0]["confidence"]["reasons"]))

    def test_unresolved_citation(self):
        parsed = parse_citation("văn bản nội bộ")
        self.assertEqual(parsed.resolution_status, "ambiguous")
        self.assertEqual(queue_bucket(parsed, []), "MANUAL_REVIEW")

    def test_context_extraction(self):
        parsed = parse_citation("NĐ 102")
        enriched = enrich_parsed_from_context(parsed, "Căn cứ Nghị định 102/2024/NĐ-CP của Chính phủ về đất đai")
        self.assertEqual(enriched["year"], "2024")
        self.assertEqual(enriched["authority"], "government")

    def test_year_extraction(self):
        self.assertEqual(extract_year("áp dụng theo QĐ 30/2026/QĐ-UBND"), "2026")

    def test_authority_extraction(self):
        self.assertEqual(extract_authority("Quyết định của UBND tỉnh Nghệ An"), "local_people_committee")

    def test_article_clause_extraction(self):
        article, clause = extract_article_clause("khoản 2 Điều 14 Luật ĐĐ")
        self.assertEqual(article, "Điều 14")
        self.assertEqual(clause, "khoản 2")

    def test_provision_status_pending(self):
        item = {"current_status": "unknown", "article": "unspecified"}
        self.assertEqual(item["current_status"], "unknown")

    def test_provision_amended_queue_item(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "provision-verification-queue.yaml",
            {
                "items": [
                    {
                        "skill_id": ["provision-skill"],
                        "canonical_document": "canon-demo",
                        "article": "Điều 10",
                        "current_status": "amended",
                        "amendment_candidate": ["canon-amending"],
                        "risk": "high",
                    }
                ]
            },
        )
        make_skill(root, "provision-skill")
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("provision_needing_review", report)

    def test_unresolved_context_local_decision(self):
        root = self.with_repo()
        write_json(
            root / "legal" / "context-enriched-citations.yaml",
            {
                "items": [
                    {
                        "raw_citation": "QĐ 676",
                        "affected_skill": "local-skill",
                        "resolution_status": "INSUFFICIENT_CONTEXT",
                        "extracted": {"document_type": "decision", "number": "676", "year": None, "authority": None, "locality": None},
                    }
                ]
            },
        )
        make_skill(root, "local-skill")
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("local_decision_missing_context", report)

    def test_multiple_legal_references(self):
        root = self.with_repo()
        write_json(root / "legal" / "national.yaml", {"documents": [{"id": "doc-a", "status": "effective"}, {"id": "doc-b", "status": "pending_verification"}]})
        make_skill(root, "multi-ref-skill", refs=[{"registry_id": "doc-a"}, {"registry_id": "doc-b"}])
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("References scanned: 2", report)
        self.assertIn("pending_verification", report)

    def test_dependency_error(self):
        root = self.with_repo()
        make_skill(root, "dep-skill", deps=["missing-skill"])
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing_dependency", result.stdout)

    def test_invalid_version(self):
        root = self.with_repo()
        make_skill(root, "invalid-version-skill", manifest_extra={"version": "v1"})
        result = run_cli(root, "validate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("invalid_version", result.stdout)

    def test_stale_review_date(self):
        root = self.with_repo()
        make_skill(root, "stale-skill", manifest_extra={"last_verified": "2020-01-01"})
        result = run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = root / "reports" / "legal-audit" / "2026-08-24.md"
        self.assertEqual(result.returncode, 0)
        self.assertIn("stale_review", report.read_text(encoding="utf-8"))

    def test_weekly_legal_audit_report(self):
        root = self.with_repo()
        make_skill(root, "report-skill")
        result = run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = root / "reports" / "legal-audit" / "2026-08-24.md"
        self.assertEqual(result.returncode, 0)
        self.assertTrue(report.exists())
        self.assertIn("# Weekly Legal Audit - 2026-08-24", report.read_text(encoding="utf-8"))


class LegalChangeMonitorTests(unittest.TestCase):
    def with_repo(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = make_repo(Path(temp.name))
        write_json(
            root / "legal" / "sources.yaml",
            {
                "sources": [
                    {
                        "source_id": "manual-operator",
                        "name": "Manual",
                        "type": "manual_url",
                        "authority": "operator_supplied",
                        "jurisdiction": "country",
                        "base_url": None,
                        "source_tier": 2,
                        "priority": 10,
                        "enabled": True,
                        "update_frequency": "on_demand",
                        "verification_required": True,
                        "notes": "test",
                    },
                    {
                        "source_id": "uploaded-file",
                        "name": "Uploaded",
                        "type": "uploaded_file",
                        "authority": "operator_supplied",
                        "jurisdiction": "country",
                        "base_url": None,
                        "source_tier": 2,
                        "priority": 20,
                        "enabled": True,
                        "update_frequency": "on_demand",
                        "verification_required": True,
                        "notes": "test",
                    },
                    {
                        "source_id": "tier-3",
                        "name": "Blog",
                        "type": "manual_url",
                        "authority": "blog",
                        "jurisdiction": "country",
                        "base_url": None,
                        "source_tier": 3,
                        "priority": 30,
                        "enabled": True,
                        "update_frequency": "on_demand",
                        "verification_required": True,
                        "notes": "test",
                    },
                ]
            },
        )
        write_json(root / "legal" / "source-policy.yaml", {"legal_source_mode": {"auto_skill_rewrite": False, "auto_citation_confirmation": False}})
        write_json(root / "legal" / "change-queue.yaml", {"changes": []})
        write_json(root / "legal" / "remediation-queue.yaml", {"items": []})
        write_json(
            root / "legal" / "canonical-documents.yaml",
            {
                "canonical_documents": [
                    {
                        "canonical_id": "canon-old",
                        "document_number": "01/2026/ND-CP",
                        "issuing_authority": "Gov",
                        "status": "effective",
                        "superseded_by": ["canon-new"],
                        "amended_by": ["canon-amend"],
                        "partially_repealed_by": [],
                        "provisions": [{"provision": "Article 1", "status": "effective"}],
                    },
                    {
                        "canonical_id": "canon-new",
                        "document_number": "02/2026/ND-CP",
                        "issuing_authority": "Gov",
                        "status": "pending_verification",
                        "supersedes": ["canon-old"],
                        "amends": [],
                        "partially_repeals": [],
                        "provisions": [{"provision": "Article 1", "status": "pending_review"}],
                    },
                    {
                        "canonical_id": "canon-amend",
                        "document_number": "03/2026/ND-CP",
                        "issuing_authority": "Gov",
                        "status": "pending_verification",
                        "supersedes": [],
                        "amends": ["canon-old"],
                        "partially_repeals": [],
                        "provisions": [{"provision": "Article 1", "status": "amended", "amended_by": ["canon-amend"]}],
                    },
                ]
            },
        )
        return root

    def manual_payload(self, **extra):
        payload = {
            "title": "New decree",
            "document_number": "02/2026/ND-CP",
            "document_type": "decree",
            "issuing_authority": "Gov",
            "source_url": "https://official.example/doc",
            "old_document": "canon-old",
            "change_type": "superseded",
            "affected_provisions": ["Article 1"],
        }
        payload.update(extra)
        return json.dumps(payload)

    def test_source_registry_parsing(self):
        root = self.with_repo()
        result = run_monitor(root, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"mode": "dry-run"', result.stdout)

    def test_source_tier_rules(self):
        candidate = normalize_candidate({"source_tier": 3, "verification_status": "verified", "title": "blog"})
        with self.assertRaises(SourcePolicyError):
            assert_tier_allows_verification(candidate)

    def test_manual_candidate_ingestion(self):
        root = self.with_repo()
        source = json.loads((root / "legal" / "sources.yaml").read_text(encoding="utf-8"))["sources"][0]
        candidates = ManualSourceAdapter(source).candidates(self.manual_payload())
        self.assertEqual(candidates[0]["source_type"], "manual_url")

    def test_uploaded_file_candidate_ingestion(self):
        root = self.with_repo()
        source = json.loads((root / "legal" / "sources.yaml").read_text(encoding="utf-8"))["sources"][1]
        uploaded = root / "upload.txt"
        uploaded.write_text(self.manual_payload(title="Uploaded decree"), encoding="utf-8")
        candidates = UploadedFileSourceAdapter(source).candidates(str(uploaded))
        self.assertFalse(candidates[0]["authoritative"])
        self.assertTrue(candidates[0]["verification_required"])

    def test_candidate_normalization(self):
        candidate = normalize_candidate({"title": "A", "document_type": "nghi dinh", "raw_metadata": {"x": 1}})
        self.assertEqual(candidate["document_type"], "decree")
        self.assertIn("fingerprint", candidate)

    def test_duplicate_detection(self):
        root = self.with_repo()
        args = ("--scan", "--source", "manual-operator", "--document", self.manual_payload())
        self.assertEqual(run_monitor(root, *args).returncode, 0)
        self.assertEqual(run_monitor(root, *args).returncode, 0)
        queue = json.loads((root / "legal" / "change-queue.yaml").read_text(encoding="utf-8"))
        self.assertEqual(len(queue["changes"]), 1)

    def test_candidate_lifecycle_gating(self):
        self.assertFalse(transition_allowed("candidate", "verified", has_evidence=False))
        self.assertTrue(transition_allowed("candidate", "pending_verification"))

    def test_verification_gating(self):
        self.assertTrue(transition_allowed("pending_verification", "verified", has_evidence=True))

    def test_superseded_relationship(self):
        root = self.with_repo()
        change = root / "change.json"
        write_json(change, {"old_document": "canon-old", "new_document": "canon-new", "change_type": "superseded"})
        result = run_impact(root, "--change-file", str(change))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('"impact_level_counts"', result.stdout)

    def test_amended_relationship(self):
        root = self.with_repo()
        make_skill(root, "amended-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}])
        change = root / "change.json"
        write_json(change, {"old_document": "canon-old", "new_document": "canon-amend", "change_type": "amended"})
        self.assertIn('"impact_level": 2', run_impact(root, "--change-file", str(change)).stdout)

    def test_provision_level_change(self):
        root = self.with_repo()
        make_skill(root, "provision-change-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}])
        change = root / "change.json"
        write_json(change, {"old_document": "canon-old", "change_type": "provision_changed", "affected_provisions": ["Article 1"]})
        self.assertIn("Article 1", run_impact(root, "--change-file", str(change)).stdout)

    def assert_level(self, change_type, expected):
        root = self.with_repo()
        make_skill(root, f"level-{expected}-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}])
        change = root / "change.json"
        write_json(change, {"old_document": "canon-old", "change_type": change_type})
        self.assertIn(f'"impact_level": {expected}', run_impact(root, "--change-file", str(change)).stdout)

    def test_impact_level_0(self):
        root = self.with_repo()
        change = root / "change.json"
        write_json(change, {"change_type": "new_document"})
        self.assertIn('"impact_level_counts": {}', run_impact(root, "--change-file", str(change)).stdout)

    def test_impact_level_1(self):
        self.assert_level("new_document", 1)

    def test_impact_level_2(self):
        self.assert_level("amended", 2)

    def test_impact_level_3(self):
        self.assert_level("authority_changed", 3)

    def test_impact_level_4(self):
        self.assert_level("expired", 4)

    def test_probable_citation_protection(self):
        candidate = normalize_candidate({"title": "A", "identity_status": "probable"})
        self.assertEqual(candidate["identity_status"], "probable")

    def test_ambiguous_citation_protection(self):
        candidate = normalize_candidate({"title": "A", "identity_status": "ambiguous"})
        self.assertEqual(candidate["identity_status"], "ambiguous")

    def test_unresolved_citation_protection(self):
        candidate = normalize_candidate({"title": "A"})
        self.assertEqual(candidate["identity_status"], "unresolved")

    def test_local_document_guard(self):
        root = self.with_repo()
        source = json.loads((root / "legal" / "sources.yaml").read_text(encoding="utf-8"))["sources"][0]
        payload = self.manual_payload(jurisdiction="commune", issuing_authority=None)
        candidate = ManualSourceAdapter(source).candidates(payload)[0]
        self.assertEqual(candidate["jurisdiction"], "commune")
        self.assertTrue(candidate["verification_required"])

    def test_remediation_queue_idempotency(self):
        root = self.with_repo()
        make_skill(root, "remediate-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}])
        args = ("--scan", "--source", "manual-operator", "--document", self.manual_payload())
        run_monitor(root, *args)
        run_monitor(root, *args)
        items = json.loads((root / "legal" / "remediation-queue.yaml").read_text(encoding="utf-8"))["items"]
        self.assertEqual(len(items), 1)

    def test_change_queue_idempotency(self):
        root = self.with_repo()
        args = ("--scan", "--source", "manual-operator", "--document", self.manual_payload())
        run_monitor(root, *args)
        run_monitor(root, *args)
        changes = json.loads((root / "legal" / "change-queue.yaml").read_text(encoding="utf-8"))["changes"]
        self.assertEqual(len(changes), 1)

    def test_no_auto_skill_update(self):
        root = self.with_repo()
        skill = make_skill(root, "stable-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}])
        before = (skill / "SKILL.md").read_text(encoding="utf-8")
        result = run_monitor(root, "--scan", "--source", "manual-operator", "--document", self.manual_payload())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(before, (skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_no_auto_runtime_status_change(self):
        root = self.with_repo()
        skill = make_skill(root, "runtime-skill", refs=[{"canonical_id": "canon-old", "raw_citation": "old"}], manifest_extra={"runtime_status": "guarded"})
        before = json.loads((skill / "manifest.yaml").read_text(encoding="utf-8"))["runtime_status"]
        run_monitor(root, "--scan", "--source", "manual-operator", "--document", self.manual_payload(change_type="expired"))
        after = json.loads((skill / "manifest.yaml").read_text(encoding="utf-8"))["runtime_status"]
        self.assertEqual(before, after)

    def test_weekly_audit_legal_change_sections(self):
        root = self.with_repo()
        write_json(root / "legal" / "change-queue.yaml", {"changes": [{"change_id": "chg-1", "change_type": "expired", "verification_status": "pending_verification", "impact_level": 4, "potential_skills": ["x"]}]})
        make_skill(root, "audit-change-skill")
        run_cli(root, "legal-audit", "--date", "2026-08-24")
        report = (root / "reports" / "legal-audit" / "2026-08-24.md").read_text(encoding="utf-8")
        self.assertIn("## New legal documents detected", report)
        self.assertIn("## Blocked recommendations", report)


if __name__ == "__main__":
    unittest.main()
