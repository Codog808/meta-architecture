#!/usr/bin/env python3
"""Scaffold a new barebones three-engine collection workspace (CE + collection_IE + Ama)."""
from __future__ import annotations

import argparse
import json
import os
import pathlib


def scaffold_workspace(name: str, out_dir: pathlib.Path, daily_quota: int = 3) -> dict[str, str]:
    slug = name.strip().lower().replace(" ", "_").replace("-", "_")
    out_dir = out_dir.resolve()
    subj_dir = out_dir / "subjects" / slug
    cache_dir = out_dir / "runtime" / "html_cache"
    reports_dir = out_dir / "runtime" / "reports"
    for d in (subj_dir, cache_dir, reports_dir, out_dir / "bin"):
        d.mkdir(parents=True, exist_ok=True)

    (out_dir / "DESIGN.txt").write_text(
        f"{name} Product Design\n"
        + ("=" * (len(name) + 15))
        + f"\n\n1. Product Goal\n   - {name} finds, checks, and stores items until Gap == 0.\n",
        encoding="utf-8",
    )
    (out_dir / "ARCHITECTURE.txt").write_text(
        f"{name} Product Architecture\n"
        + ("=" * (len(name) + 21))
        + "\n\nEngines\n-------\n"
        + "  1. collection_IE : Runs timers, checks health, and sends mail.\n"
        + "  2. Ama (SE)      : Reads sources, HTML cache, feeds, and files.\n"
        + "  3. CE            : Stores catalog truth, reviews, and holdings.\n",
        encoding="utf-8",
    )
    (subj_dir / "subject.yaml").write_text(
        f"subject_id: {slug}\n"
        f"title: {name}\n"
        "identifier_keys:\n"
        "  - year\n"
        "  - item_key\n"
        "domains:\n"
        "  - Default\n",
        encoding="utf-8",
    )
    policy_path = subj_dir / "mission_policy.json"
    if policy_path.exists():
        os.chmod(policy_path, 0o644)
    policy_obj = {
        "policy_version": "5.7.0",
        "engine_tag": "collection_IE",
        "subject_id": slug,
        "daily_quota": int(daily_quota),
        "require_catalog_tie": True,
        "email_report_mode": "strategic_only",
        "schedules": {"rss_refresh_hours": 3, "source_sync_hours": 24, "daily_report_utc": "02:00"},
        "manual_search": {"enabled": True, "trigger_when_rss_empty": False, "feed": "default", "queries": [], "max_pages": 2},
        "rungs": [{"rung_id": "rss_primary_daily", "kind": "rss_feed", "feed": "default", "initial_weight": 1.0}],
        "allowed_qualities": [],
        "allowed_studio_slugs": [],
    }
    policy_path.write_text(json.dumps(policy_obj, indent=2) + "\n", encoding="utf-8")
    os.chmod(policy_path, 0o444)
    return {"workspace": str(out_dir), "subject_yaml": str(subj_dir / "subject.yaml"), "policy_json": str(policy_path)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True, help="New collection product name")
    ap.add_argument("--out", required=True, type=pathlib.Path, help="Target workspace directory")
    ap.add_argument("--daily-quota", type=int, default=3, help="Daily item quota cap")
    args = ap.parse_args()
    res = scaffold_workspace(args.name, args.out, daily_quota=args.daily_quota)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
