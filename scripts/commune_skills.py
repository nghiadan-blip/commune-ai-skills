#!/usr/bin/env python3
"""Repository inventory, validation, and legal audit utilities."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path


REQUIRED_MANIFEST_FIELDS = {
    "id",
    "name",
    "version",
    "status",
    "scope",
    "risk_level",
    "dependencies",
    "last_verified",
}

LEGAL_STATUSES = {
    "effective",
    "expired",
    "superseded",
    "partially_effective",
    "pending_verification",
    "unknown",
}


def load_data(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {}
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: only JSON-compatible YAML is supported: {exc}") from exc


def write_data(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def repo_root_from(value: str | None) -> Path:
    return Path(value or ".").resolve()


def skill_dirs(root: Path) -> list[Path]:
    skills_root = root / "skills"
    if not skills_root.exists():
        return []
    return sorted(path.parent for path in skills_root.glob("*/*/SKILL.md"))


def load_registry(root: Path) -> dict[str, dict]:
    docs: dict[str, dict] = {}
    legal_root = root / "legal"
    registry_files = [legal_root / "national.yaml"]
    registry_files.extend(sorted((legal_root / "provinces").glob("*.yaml")) if (legal_root / "provinces").exists() else [])
    registry_files.extend(sorted((legal_root / "local").glob("*.yaml")) if (legal_root / "local").exists() else [])
    for path in registry_files:
        data = load_data(path)
        for doc in data.get("documents", []):
            doc_id = doc.get("id")
            if doc_id:
                docs[doc_id] = {**doc, "_registry_path": str(path.relative_to(root))}
    return docs


def inventory(root: Path) -> list[dict]:
    rows = []
    for path in skill_dirs(root):
        manifest_path = path / "manifest.yaml"
        references_path = path / "references.yaml"
        manifest = load_data(manifest_path)
        references = load_data(references_path)
        skill_id = manifest.get("id") or path.name
        rows.append(
            {
                "id": skill_id,
                "name": manifest.get("name"),
                "group": path.parent.name,
                "path": str(path.relative_to(root)).replace("\\", "/"),
                "version": manifest.get("version"),
                "status": manifest.get("status", "missing_manifest" if not manifest_path.exists() else "unknown"),
                "risk_level": manifest.get("risk_level"),
                "dependencies": manifest.get("dependencies", []),
                "last_verified": manifest.get("last_verified"),
                "manifest_present": manifest_path.exists(),
                "references_present": references_path.exists(),
                "reference_count": len(references.get("references", [])),
            }
        )
    return rows


def validate_manifest(path: Path) -> list[dict]:
    findings = []
    manifest_path = path / "manifest.yaml"
    if not manifest_path.exists():
        return [{"severity": "HIGH", "type": "missing_manifest", "skill": path.name, "message": "manifest.yaml is missing"}]
    manifest = load_data(manifest_path)
    missing = sorted(REQUIRED_MANIFEST_FIELDS - set(manifest))
    if missing:
        findings.append(
            {
                "severity": "HIGH",
                "type": "manifest_missing_field",
                "skill": manifest.get("id", path.name),
                "message": "Missing manifest fields: " + ", ".join(missing),
            }
        )
    if not isinstance(manifest.get("dependencies", []), list):
        findings.append(
            {
                "severity": "HIGH",
                "type": "dependency_shape",
                "skill": manifest.get("id", path.name),
                "message": "dependencies must be a list",
            }
        )
    return findings


def validate_dependencies(skills: list[dict]) -> list[dict]:
    findings = []
    known = {row["id"] for row in skills}
    for row in skills:
        for dep in row.get("dependencies", []):
            if dep not in known:
                findings.append(
                    {
                        "severity": "HIGH",
                        "type": "missing_dependency",
                        "skill": row["id"],
                        "message": f"Dependency not found: {dep}",
                    }
                )
    return findings


def extract_inline_reference_ids(skill_md: Path) -> list[str]:
    if not skill_md.exists():
        return []
    text = skill_md.read_text(encoding="utf-8")
    return sorted(set(re.findall(r"LEGAL\(([A-Za-z0-9_.:-]+)\)", text)))


def legal_findings(root: Path, review_days: int = 180) -> tuple[list[dict], int, int]:
    findings = []
    registry = load_registry(root)
    skills = inventory(root)
    today = dt.date.today()
    references_scanned = 0
    pending = 0

    for row in skills:
        skill_path = root / row["path"]
        refs = load_data(skill_path / "references.yaml").get("references", [])
        inline_ids = [{"registry_id": ref_id, "source": "SKILL.md"} for ref_id in extract_inline_reference_ids(skill_path / "SKILL.md")]
        seen = set()
        merged_refs = []
        for ref in refs + inline_ids:
            ref_id = ref.get("registry_id") or ref.get("id")
            if ref_id and ref_id not in seen:
                seen.add(ref_id)
                merged_refs.append(ref)
        references_scanned += len(merged_refs)

        for ref in merged_refs:
            ref_id = ref.get("registry_id") or ref.get("id")
            doc = registry.get(ref_id)
            if not doc:
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": row["id"],
                        "legal_document": ref_id or "UNKNOWN",
                        "status": "missing_registry",
                        "replacement": "NONE",
                        "action": "Add or verify the legal document in Legal Registry.",
                    }
                )
                continue
            status = doc.get("status", "unknown")
            if status in {"pending_verification", "unknown"}:
                pending += 1
            if status == "expired":
                severity = "CRITICAL" if row.get("risk_level") == "high" else "HIGH"
                findings.append(
                    {
                        "severity": severity,
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Legal review required before relying on this citation.",
                    }
                )
            elif status == "superseded":
                replacement = ", ".join(doc.get("superseded_by", [])) or "PENDING_VERIFICATION"
                severity = "CRITICAL" if row.get("risk_level") == "high" else "HIGH"
                findings.append(
                    {
                        "severity": severity,
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": replacement,
                        "action": "Review verified replacement chain; do not auto-edit citations.",
                    }
                )
            elif status in {"pending_verification", "unknown"}:
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Verify legal status from an official source.",
                    }
                )
            elif status not in LEGAL_STATUSES:
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Correct invalid Legal Registry status.",
                    }
                )

        last_verified = row.get("last_verified")
        if last_verified:
            try:
                verified_date = dt.date.fromisoformat(last_verified)
                if (today - verified_date).days > review_days:
                    findings.append(
                        {
                            "severity": "MEDIUM",
                            "skill": row["id"],
                            "legal_document": "skill:last_verified",
                            "status": "stale_review",
                            "replacement": "NONE",
                            "action": "Refresh legal review date after verification.",
                        }
                    )
            except ValueError:
                findings.append(
                    {
                        "severity": "LOW",
                        "skill": row["id"],
                        "legal_document": "skill:last_verified",
                        "status": "invalid_date",
                        "replacement": "NONE",
                        "action": "Use YYYY-MM-DD for manifest last_verified.",
                    }
                )
    return findings, references_scanned, pending


def validate(root: Path) -> int:
    skills = inventory(root)
    findings = []
    for path in skill_dirs(root):
        findings.extend(validate_manifest(path))
        if not (path / "references.yaml").exists():
            findings.append({"severity": "HIGH", "type": "missing_references", "skill": path.name, "message": "references.yaml is missing"})
        if not (path / "CHANGELOG.md").exists():
            findings.append({"severity": "MEDIUM", "type": "missing_changelog", "skill": path.name, "message": "CHANGELOG.md is missing"})
        for test_name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
            if not (path / "tests" / test_name).exists():
                findings.append({"severity": "MEDIUM", "type": "missing_test", "skill": path.name, "message": f"tests/{test_name} is missing"})
    findings.extend(validate_dependencies(skills))
    legal, _, _ = legal_findings(root)
    findings.extend({"type": "legal", "message": item["action"], **item} for item in legal)

    print(json.dumps({"skills": len(skills), "findings": findings}, ensure_ascii=False, indent=2))
    return 1 if any(item["severity"] in {"CRITICAL", "HIGH"} for item in findings) else 0


def write_skill_registry(root: Path) -> None:
    write_data(root / "skill-registry.yaml", {"generated_from": "repository_inventory", "skills": inventory(root)})


def legal_audit(root: Path, report_date: str | None = None, create_issue: bool = False) -> Path:
    report_day = report_date or dt.date.today().isoformat()
    skills = inventory(root)
    findings, references_scanned, pending = legal_findings(root)
    counts = {key: 0 for key in ("CRITICAL", "HIGH", "MEDIUM", "LOW")}
    for item in findings:
        counts[item["severity"]] = counts.get(item["severity"], 0) + 1
    status = "FINDINGS" if findings else "PASS"
    lines = [
        f"# Weekly Legal Audit - {report_day}",
        f"Status: {status}",
        "",
        "## Summary",
        f"- Skills scanned: {len(skills)}",
        f"- References scanned: {references_scanned}",
        f"- Critical: {counts['CRITICAL']}",
        f"- High: {counts['HIGH']}",
        f"- Medium: {counts['MEDIUM']}",
        f"- Low: {counts['LOW']}",
        f"- Pending verification: {pending}",
        "",
        "## Findings",
        "| Severity | Skill | Legal document | Status | Verified replacement | Action |",
        "|---|---|---|---|---|---|",
    ]
    if findings:
        for item in findings:
            lines.append(
                f"| {item['severity']} | {item['skill']} | {item['legal_document']} | {item['status']} | {item['replacement']} | {item['action']} |"
            )
    else:
        lines.append("| LOW | NONE | NONE | effective | NONE | No action required. |")
    lines.extend(["", "## Unverified / unresolved", "None" if not findings else "See findings above.", "", "## GitHub issue"])
    issue_state = "NOT_CREATED_LOCAL_GIT_OR_REMOTE_UNAVAILABLE"
    if create_issue:
        issue_state = "PENDING_MANUAL_GITHUB_CLI_OR_API_INTEGRATION"
    lines.append(f"Created/updated: {issue_state}")
    lines.append("")
    out = root / "reports" / "legal-audit" / f"{report_day}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="commune-skills")
    parser.add_argument("--repo", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory")
    sub.add_parser("write-registry")
    sub.add_parser("validate")
    audit = sub.add_parser("legal-audit")
    audit.add_argument("--date")
    audit.add_argument("--create-issue", action="store_true")
    args = parser.parse_args(argv)
    root = repo_root_from(args.repo)
    if args.command == "inventory":
        print(json.dumps({"skills": inventory(root)}, ensure_ascii=False, indent=2))
        return 0
    if args.command == "write-registry":
        write_skill_registry(root)
        return 0
    if args.command == "validate":
        return validate(root)
    if args.command == "legal-audit":
        legal_audit(root, args.date, args.create_issue)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
