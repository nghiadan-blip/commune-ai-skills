import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "commune_skills.py"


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


if __name__ == "__main__":
    unittest.main()
