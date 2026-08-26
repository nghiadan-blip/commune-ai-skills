#!/usr/bin/env python3
"""Generic, config-driven skill migration engine."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path


RUNTIME_STATUSES = {"production_ready", "guarded", "blocked"}
STATE_FLOW = {
    "legacy_imported": {"preflight_passed", "blocked"},
    "preflight_passed": {"dry_run_reviewed", "blocked"},
    "dry_run_reviewed": {"migrated_guarded", "blocked"},
    "migrated_guarded": {"legally_reviewed", "blocked"},
    "legally_reviewed": {"production_ready", "blocked"},
    "blocked": set(),
    "production_ready": set(),
}
REQUIRED_SKILL_FILES = [
    "SKILL.md",
    "manifest.yaml",
    "references.yaml",
    "CHANGELOG.md",
    "tests/normal.yaml",
    "tests/edge-cases.yaml",
    "tests/authority.yaml",
]


class MigrationError(RuntimeError):
    pass


@dataclass
class Check:
    status: str
    message: str


def load_jsonish(path: Path) -> dict:
    try:
        text = path.read_text(encoding="utf-8").strip()
        return json.loads(text) if text else {}
    except json.JSONDecodeError as exc:
        raise MigrationError(f"{path}: only JSON-compatible YAML is supported: {exc}") from exc


def write_jsonish(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def checksum_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def checksums(root: Path) -> dict[str, str]:
    return {
        str(path.relative_to(root)).replace("\\", "/"): checksum_file(path)
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def render_template(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value).lower() if isinstance(value, bool) else str(value))
    return text


def runtime_skill_dirs(repo: Path) -> list[Path]:
    return sorted(path.parent for path in (repo / "skills").glob("*/*/SKILL.md"))


def runtime_ids(repo: Path) -> dict[str, list[str]]:
    ids: dict[str, list[str]] = {}
    for skill_dir in runtime_skill_dirs(repo):
        manifest = load_jsonish(skill_dir / "manifest.yaml")
        skill_id = manifest.get("id") or skill_dir.name
        ids.setdefault(skill_id, []).append(str(skill_dir.relative_to(repo)).replace("\\", "/"))
    return ids


def valid_domains(repo: Path) -> set[str]:
    data = load_jsonish(repo / "config" / "domain-map.yaml")
    return set(data.get("domains", {}))


def legacy_path(repo: Path, batch_id: str, skill_id: str) -> Path:
    return repo / "reports" / "migration" / "legacy-source" / batch_id / skill_id


def state_path(repo: Path, batch_id: str) -> Path:
    return repo / "reports" / "migration" / "state" / f"{batch_id}.yaml"


def dry_run_path(repo: Path, batch_id: str) -> Path:
    return repo / "reports" / "migration" / "dry-run" / f"{batch_id}.md"


def rollback_path(repo: Path, batch_id: str) -> Path:
    return repo / "reports" / "migration" / "rollback" / f"{batch_id}.yaml"


def load_batch(path: Path) -> dict:
    batch = load_jsonish(path)
    if not batch.get("batch_id"):
        raise MigrationError("Batch config must include batch_id.")
    if not isinstance(batch.get("skills"), list) or not batch["skills"]:
        raise MigrationError("Batch config must include non-empty skills list.")
    return batch


def validate_state_transition(old: str, new: str) -> None:
    if new not in STATE_FLOW.get(old, set()):
        raise MigrationError(f"Invalid migration state transition: {old} -> {new}")


def save_state(repo: Path, batch_id: str, state: str, checks: list[Check]) -> None:
    existing = load_jsonish(state_path(repo, batch_id)) if state_path(repo, batch_id).exists() else {"state": "legacy_imported"}
    old = existing.get("state", "legacy_imported")
    if old != state:
        validate_state_transition(old, state)
    write_jsonish(
        state_path(repo, batch_id),
        {
            "batch_id": batch_id,
            "state": state,
            "updated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "checks": [{"status": check.status, "message": check.message} for check in checks],
        },
    )


def preflight(repo: Path, batch: dict) -> tuple[bool, list[Check], list[str]]:
    checks: list[Check] = []
    blockers: list[str] = []
    domains = valid_domains(repo)
    ids = runtime_ids(repo)
    seen_targets: set[str] = set()
    batch_ids = {item["skill_id"] for item in batch["skills"]}
    for item in batch["skills"]:
        skill_id = item.get("skill_id")
        source = repo / item.get("source_path", "")
        target = repo / item.get("target_path", "")
        target_key = str(target.resolve()).lower()
        legacy = legacy_path(repo, batch["batch_id"], skill_id)
        def fail(message: str) -> None:
            checks.append(Check("FAIL", f"{skill_id}: {message}"))
            blockers.append(f"{skill_id}: {message}")

        if not skill_id:
            fail("missing skill_id")
            continue
        if not source.exists():
            if target.exists() and legacy.exists():
                checks.append(Check("PASS", f"{skill_id}: already migrated; source absent and target/legacy present"))
            else:
                fail("source skill does not exist")
        if target.exists() and source.exists():
            fail("target path already exists")
        if target_key in seen_targets:
            fail("duplicate target path in batch")
        seen_targets.add(target_key)
        if item.get("target_domain") not in domains:
            fail("invalid or missing target_domain")
        if item.get("runtime_status") not in RUNTIME_STATUSES:
            fail("invalid runtime_status")
        if item.get("runtime_status") == "production_ready":
            fail("production_ready requires separate validator/legal proof; default migration cannot auto-promote")
        if item.get("preserve_legacy") is not True:
            fail("preserve_legacy must be true")
        if source.exists():
            for rel in ("manifest.yaml", "references.yaml"):
                try:
                    load_jsonish(source / rel)
                    checks.append(Check("PASS", f"{skill_id}: {rel} parses"))
                except MigrationError as exc:
                    fail(str(exc))
            source_manifest = load_jsonish(source / "manifest.yaml")
            if source_manifest.get("id") != skill_id:
                fail("manifest id does not match skill_id")
            if len(ids.get(skill_id, [])) > 1:
                fail("runtime duplicate skill id exists before migration")
        if not str(legacy.relative_to(repo)).replace("\\", "/").startswith("reports/migration/legacy-source/"):
            fail("legacy backup destination is outside migration legacy-source")
        for dep in item.get("dependencies", []):
            if dep not in ids and dep not in batch_ids:
                fail(f"dependency not found: {dep}")
        if item.get("authority_guard_required") and source.exists() and not (source / "tests" / "authority.yaml").exists():
            fail("authority guard required but authority test is missing")
        if item.get("legal_guard_required") and source.exists() and not (source / "references.yaml").exists():
            fail("legal guard required but references.yaml is missing")
        if "localization_required" not in item:
            fail("localization_required is required")
    if not blockers:
        checks.append(Check("PASS", "preflight passed"))
    return not blockers, checks, blockers


def probable_citation_count(repo: Path, source: Path) -> int:
    mappings = load_jsonish(repo / "legal" / "citation-mappings.yaml").get("mappings", [])
    refs = load_jsonish(source / "references.yaml").get("references", []) if (source / "references.yaml").exists() else []
    by_raw = {item.get("raw_citation"): item for item in mappings}
    count = 0
    for ref in refs:
        mapping = by_raw.get(ref.get("raw_citation"))
        identity = mapping.get("identity_verification", {}) if mapping else {}
        if identity.get("status") == "probable" or mapping and mapping.get("ambiguity_status") == "probable":
            count += 1
    return count


def write_dry_run(repo: Path, batch: dict, checks: list[Check], blockers: list[str]) -> Path:
    lines = [
        f"# Migration Dry Run - {batch['batch_id']}",
        "",
        f"- Generated at: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Result: {'BLOCKED' if blockers else 'PASS'}",
        "",
        "| Skill | Source | Target | Legacy backup | Legal guards | Authority guards | Localization | Warnings | Blockers |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for item in batch["skills"]:
        source = repo / item["source_path"]
        warnings = []
        if probable_citation_count(repo, source):
            warnings.append("probable citation guard required")
        if item.get("runtime_status") != "guarded":
            warnings.append("non-default runtime status requires review")
        item_blockers = [blocker for blocker in blockers if blocker.startswith(item["skill_id"] + ":")]
        lines.append(
            "| {skill_id} | {source_path} | {target_path} | {legacy} | {legal} | {authority} | {localization} | {warnings} | {blockers} |".format(
                skill_id=item["skill_id"],
                source_path=item["source_path"],
                target_path=item["target_path"],
                legacy=str(legacy_path(repo, batch["batch_id"], item["skill_id"]).relative_to(repo)).replace("\\", "/"),
                legal="required" if item.get("legal_guard_required") else "not_required",
                authority="required" if item.get("authority_guard_required") else "not_required",
                localization="required" if item.get("localization_required") else "not_required",
                warnings=", ".join(warnings) or "none",
                blockers=", ".join(item_blockers) or "none",
            )
        )
    lines.extend(["", "## Files", "- Dry-run writes only this report and state metadata.", "- Apply creates/updates target skill, legacy copy, registry, and rollback manifest.", ""])
    path = dry_run_path(repo, batch["batch_id"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def ensure_template_files(repo: Path, target: Path, item: dict, batch_id: str) -> None:
    values = {
        "skill_id": item["skill_id"],
        "name": item.get("name", item["skill_id"]),
        "target_domain": item["target_domain"],
        "risk_level": item["risk_level"],
        "localization_required": item["localization_required"],
        "batch_id": batch_id,
        "date": dt.date.today().isoformat(),
    }
    template_root = repo / "templates" / "skill"
    for rel in REQUIRED_SKILL_FILES:
        dest = target / rel
        template = template_root / (rel + ".template")
        text = render_template(template.read_text(encoding="utf-8"), values)
        if dest.exists():
            if rel.startswith("tests/"):
                data = load_jsonish(dest)
                if not data.get("cases"):
                    dest.write_text(text, encoding="utf-8")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")


def prepend_guard(repo: Path, target: Path) -> None:
    skill_md = target / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    if "## v0.8 Migration Guard" in text:
        return
    guard = (repo / "templates" / "skill" / "SKILL.md.template").read_text(encoding="utf-8")
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            insert = end + len("\n---\n")
            text = text[:insert] + "\n" + guard + text[insert:]
        else:
            text = guard + text
    else:
        text = guard + text
    skill_md.write_text(text, encoding="utf-8")


def enrich_manifest(target: Path, item: dict, batch_id: str, legacy_rel: str) -> None:
    manifest = load_jsonish(target / "manifest.yaml")
    manifest.update(
        {
            "id": item["skill_id"],
            "version": "0.8.0",
            "status": "migrated",
            "domain": item["target_domain"],
            "scope": {"level": "commune", "domain": item["target_domain"]},
            "risk_level": item["risk_level"],
            "runtime_status": item["runtime_status"],
            "migration_status": f"migrated_{batch_id}",
            "legal_verification_status": "guarded_pending_legal_review",
            "localization_required": item["localization_required"],
            "dependencies": item.get("dependencies", []),
            "last_reviewed": dt.date.today().isoformat(),
            "last_verified": dt.date.today().isoformat(),
            "legacy_source": legacy_rel,
            "canonical_path": item["target_path"],
            "authority_guard_required": item.get("authority_guard_required", False),
            "legal_guard_required": item.get("legal_guard_required", False),
            "migration_notes": item.get("notes", ""),
        }
    )
    write_jsonish(target / "manifest.yaml", manifest)


def enrich_references(repo: Path, target: Path) -> None:
    data = load_jsonish(target / "references.yaml")
    mappings = load_jsonish(repo / "legal" / "citation-mappings.yaml").get("mappings", [])
    by_key = {(item.get("old_registry_id"), item.get("raw_citation")): item for item in mappings}
    by_raw = {item.get("raw_citation"): item for item in mappings}
    for ref in data.get("references", []):
        mapping = by_key.get((ref.get("registry_id"), ref.get("raw_citation"))) or by_raw.get(ref.get("raw_citation")) or {}
        identity = mapping.get("identity_verification", {})
        identity_status = identity.get("status") or ("confirmed" if mapping.get("ambiguity_status") == "resolved" else mapping.get("ambiguity_status") or "unresolved")
        document_status = mapping.get("document_status") or ref.get("verification_status") or "unknown"
        provision_status = "not_reviewed"
        provisions = mapping.get("provisions") or []
        if provisions:
            provision_status = ",".join(sorted({item.get("status", "unknown") for item in provisions}))
        ref.setdefault("canonical_id", mapping.get("canonical_id"))
        ref.setdefault("identity_status", identity_status)
        ref.setdefault("document_status", document_status)
        ref.setdefault("provision_status", provision_status)
        ref.setdefault("source", {"source_files": ref.get("source_files", []), "registry_id": ref.get("registry_id")})
        guards = []
        if identity_status in {"probable", "ambiguous", "unresolved"}:
            guards.append(f"{identity_status}_identity_do_not_rewrite_raw_citation")
        if document_status in {"pending_verification", "unknown", "superseded", "partially_effective"}:
            guards.append(f"document_{document_status}_requires_guard")
        if provision_status in {"pending_review", "unknown", "amended", "superseded"}:
            guards.append(f"provision_{provision_status}_requires_review")
        ref.setdefault("migration_guard", "; ".join(guards) or "verified_reference_guarded_by_registry")
    data.setdefault("migration", {"version": "0.8.0", "provenance_required": True, "probable_identity_policy": "do_not_rewrite_raw_citation"})
    write_jsonish(target / "references.yaml", data)


def update_registry(repo: Path) -> None:
    sys.path.insert(0, str(repo / "scripts"))
    import commune_skills

    commune_skills.write_skill_registry(repo)


def apply_batch(repo: Path, batch: dict) -> str:
    if not dry_run_path(repo, batch["batch_id"]).exists():
        raise MigrationError("Apply requires a reviewed dry-run/preflight report first.")
    ok, checks, blockers = preflight(repo, batch)
    if not ok:
        save_state(repo, batch["batch_id"], "blocked", checks)
        raise MigrationError("Preflight failed; apply blocked.")
    rollback = {
        "batch_id": batch["batch_id"],
        "created_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "items": [],
        "note": "Rollback affects migration files and registry only; legal evidence files are not removed.",
    }
    for item in batch["skills"]:
        source = repo / item["source_path"]
        target = repo / item["target_path"]
        legacy = legacy_path(repo, batch["batch_id"], item["skill_id"])
        if target.exists() and legacy.exists() and not source.exists():
            ensure_template_files(repo, target, item, batch["batch_id"])
            prepend_guard(repo, target)
            enrich_manifest(target, item, batch["batch_id"], str(legacy.relative_to(repo)).replace("\\", "/"))
            enrich_references(repo, target)
            rollback["items"].append(
                {
                    "skill_id": item["skill_id"],
                    "source_path": item["source_path"],
                    "target_path": item["target_path"],
                    "legacy_path": str(legacy.relative_to(repo)).replace("\\", "/"),
                    "legacy_checksums": checksums(legacy),
                    "status": "already_applied",
                }
            )
            continue
        before = checksums(source)
        if legacy.exists():
            after = checksums(legacy)
            if before != after:
                raise MigrationError(f"{item['skill_id']}: existing legacy backup checksum mismatch")
        else:
            legacy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, legacy)
            after = checksums(legacy)
            if before != after:
                raise MigrationError(f"{item['skill_id']}: legacy checksum mismatch after copy")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(target))
        ensure_template_files(repo, target, item, batch["batch_id"])
        prepend_guard(repo, target)
        enrich_manifest(target, item, batch["batch_id"], str(legacy.relative_to(repo)).replace("\\", "/"))
        enrich_references(repo, target)
        rollback["items"].append(
            {
                "skill_id": item["skill_id"],
                "source_path": item["source_path"],
                "target_path": item["target_path"],
                "legacy_path": str(legacy.relative_to(repo)).replace("\\", "/"),
                "legacy_checksums": after,
            }
        )
    update_registry(repo)
    write_jsonish(rollback_path(repo, batch["batch_id"]), rollback)
    save_state(repo, batch["batch_id"], "migrated_guarded", checks)
    return "applied"


def rollback(repo: Path, batch_id: str) -> str:
    path = rollback_path(repo, batch_id)
    if not path.exists():
        raise MigrationError(f"Rollback manifest not found for {batch_id}")
    manifest = load_jsonish(path)
    for item in manifest.get("items", []):
        if item.get("status") == "already_applied":
            continue
        source = repo / item["source_path"]
        target = repo / item["target_path"]
        if source.exists():
            raise MigrationError(f"{item['skill_id']}: source path already exists; rollback would conflict")
        if target.exists():
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(target), str(source))
    update_registry(repo)
    write_jsonish(state_path(repo, batch_id), {"batch_id": batch_id, "state": "blocked", "note": "rolled_back", "updated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds")})
    return "rolled_back"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--batch")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--rollback")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    try:
        if args.rollback:
            print(json.dumps({"status": rollback(repo, args.rollback)}, ensure_ascii=False, indent=2))
            return 0
        if not args.batch:
            raise MigrationError("--batch is required unless --rollback is used")
        batch = load_batch(repo / args.batch)
        ok, checks, blockers = preflight(repo, batch)
        if args.dry_run:
            report = write_dry_run(repo, batch, checks, blockers)
            if ok:
                save_state(repo, batch["batch_id"], "preflight_passed", checks)
                save_state(repo, batch["batch_id"], "dry_run_reviewed", checks)
            else:
                save_state(repo, batch["batch_id"], "blocked", checks)
            print(json.dumps({"status": "PASS" if ok else "BLOCKED", "report": str(report), "blockers": blockers}, ensure_ascii=False, indent=2))
            return 0 if ok else 1
        if args.apply:
            print(json.dumps({"status": apply_batch(repo, batch)}, ensure_ascii=False, indent=2))
            return 0
        raise MigrationError("Choose --dry-run, --apply, or --rollback.")
    except MigrationError as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}, ensure_ascii=False, indent=2))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
