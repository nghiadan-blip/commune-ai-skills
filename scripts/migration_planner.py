#!/usr/bin/env python3
"""Plan remaining legacy skill migration batches without applying changes."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from collections import defaultdict
from pathlib import Path


DOMAIN_RULES = [
    ("administration", ["bo-may", "can-bo", "cong-chuc", "danh-gia", "dieu-hanh-ubnd", "cchc", "van-thu", "thi-dua", "quan-he-cap-tren"]),
    ("economy", ["tai-chinh", "dau-tu", "xay-dung", "dat-dai", "kinh-te", "cong-thuong", "nong-nghiep", "lam-nghiep", "moi-truong", "dich-vu-cong-ich", "nha-thau"]),
    ("justice-security", ["tu-phap", "ho-tich", "cong-dan", "cu-tru", "an-ninh", "khieu-nai", "kien-nghi", "tham-nhung", "te-nan", "phap-luat"]),
    ("social", ["giao-duc", "y-te", "bao-tro", "ho-ngheo", "lao-dong", "van-hoa", "dan-toc", "ton-giao", "mtqg"]),
    ("party", ["dang-uy"]),
    ("mttq", ["mttq"]),
]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def guess_domain(skill_id: str) -> str:
    for domain, keys in DOMAIN_RULES:
        if any(key in skill_id for key in keys):
            return domain
    return "administration"


def skill_rows(repo: Path) -> list[dict]:
    rows = []
    for manifest_path in sorted((repo / "skills" / "unclassified").glob("*/manifest.yaml")):
        skill_dir = manifest_path.parent
        manifest = load(manifest_path)
        refs = load(skill_dir / "references.yaml").get("references", [])
        skill_id = manifest.get("id") or skill_dir.name
        rows.append(
            {
                "skill_id": skill_id,
                "domain": guess_domain(skill_id),
                "references": len(refs),
                "risk": manifest.get("risk_level", "high"),
                "localization_required": bool(manifest.get("localization_required", True)),
                "dependencies": manifest.get("dependencies", []),
            }
        )
    return rows


def make_batches(rows: list[dict]) -> list[tuple[str, list[dict]]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["domain"]].append(row)
    ordered = []
    for domain in ("administration", "economy", "justice-security", "social", "party", "mttq"):
        ordered.extend(sorted(grouped.get(domain, []), key=lambda row: (-row["references"], row["skill_id"])))
    batches = [(f"Batch {index:02d}", []) for index in range(2, 6)]
    for index, row in enumerate(ordered):
        batches[index % len(batches)][1].append(row)
    return batches


def write_report(repo: Path, batches: list[tuple[str, list[dict]]], total: int) -> Path:
    lines = [
        "# Remaining Skills Migration Plan",
        "",
        f"- Generated at: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Remaining runtime legacy skills: {total}",
        "- Scope: planning only; no migration applied",
        "- Principle: group by dependency proximity, domain, legal risk, shared tests, and no reverse dependency pressure",
        "",
    ]
    for name, rows in batches:
        lines.extend(
            [
                f"## {name}",
                "",
                "| Skill | Proposed domain | Risk | Legal refs | Localization | Dependencies |",
                "|---|---|---|---:|---|---|",
            ]
        )
        for row in rows:
            lines.append(
                f"| {row['skill_id']} | {row['domain']} | {row['risk']} | {row['references']} | "
                f"{'required' if row['localization_required'] else 'not_required'} | {', '.join(row['dependencies']) or 'none'} |"
            )
        lines.append("")
    out = repo / "reports" / "migration" / "remaining-skills-plan.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()
    rows = skill_rows(repo)
    batches = make_batches(rows)
    report = write_report(repo, batches, len(rows))
    print(json.dumps({"remaining_legacy_skills": len(rows), "batches": len(batches), "report": str(report)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
