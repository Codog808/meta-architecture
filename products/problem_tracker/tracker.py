#!/usr/bin/env python3
"""Meta-Architecture > Problem Tracker: domain-free ledger, triage conjoiner, renderer, and Strategic gate."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys
from typing import Any

DEFAULT_WORKSPACE_ROOT = pathlib.Path(os.environ.get("POV_WORKSPACE_ROOT", str(pathlib.Path.home())))

VALID_POVS = ("strategic", "operational", "technical")
VALID_TIERS = ("extravagant", "moderate", "diminishing")
VALID_STATUSES = ("open", "in_progress", "solved", "unsolvable_halted")
VALID_BRANCHES = ("active_dev", "storage_homeostasis", "parked_side")

DEFAULT_COMPONENT_ORDER = [
    "Homeostasis",
    "Persistence",
    "Subject Engine",
    "Intelligence Engine",
    "Collection Engine",
    "Policy Hooks",
]

STRATEGIC_NOUNS = {"goal", "goals", "desire", "reality", "quarantine", "gap", "homeostasis"}
STRATEGIC_VERBS = {"is", "has", "have", "run", "runs", "wait", "waits", "fault", "faults", "halt", "halts"}
STRATEGIC_FRAME = {"problem", "problems", "answer", "what", "whats", "next", "critique", "state", "overview"}
STRATEGIC_GLUE = {
    "the", "a", "an", "of", "in", "on", "to", "for", "at", "by", "from", "with",
    "and", "or", "not", "no", "zero", "one", "two", "three", "all", "now", "while",
    "until", "when", "if", "so", "that", "it", "its", "per",
    "gb", "tb", "mb", "gib", "tib", "mib", "kib",
}
BASE_TARGETS = [
    "Project X",
    "Project Y",
    "Project Z",
    "Project_X",
    "Project_Y",
    "Project_Z",
    "Persistence",
]


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def resolve_project_dir(project: str, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> pathlib.Path:
    cand = pathlib.Path(project)
    if cand.is_absolute() and cand.is_dir():
        return cand
    proj_dir = workspace_root / project
    return proj_dir if proj_dir.is_dir() else workspace_root


def project_ledger_paths(
    project: str,
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
) -> tuple[pathlib.Path, pathlib.Path, pathlib.Path]:
    proj_dir = resolve_project_dir(project, workspace_root)
    return proj_dir / "PROBLEMS.json", proj_dir / "PROBLEMS.md", proj_dir / "SOLVED_PROBLEMS.md"


def problem_history_path(
    project: str,
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
) -> pathlib.Path:
    proj_dir = resolve_project_dir(project, workspace_root)
    return proj_dir / "PROBLEM_HISTORY.jsonl"


def _normalize_ledger_state(items: list[dict[str, Any]]) -> str:
    ordered = sorted(items, key=lambda x: str(x.get("id", "")))
    return json.dumps(ordered, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _load_history(history_path: pathlib.Path) -> list[dict[str, Any]]:
    if not history_path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for raw in history_path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        try:
            obj = json.loads(s)
            if isinstance(obj, dict):
                rows.append(obj)
        except Exception:
            pass
    return rows


def ops_inbox_path(project: str, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> pathlib.Path:
    proj_dir = resolve_project_dir(project, workspace_root)
    p = proj_dir / "runtime" / "reports" / "ops_inbox.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def load_project_meta(project: str, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> dict[str, Any]:
    proj_dir = resolve_project_dir(project, workspace_root)
    meta_path = proj_dir / "PROBLEM_META.json"
    if meta_path.exists():
        try:
            data = json.loads(meta_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def load_problems(project: str, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> list[dict[str, Any]]:
    j_path, _, _ = project_ledger_paths(project, workspace_root)
    if j_path.exists():
        return json.loads(j_path.read_text(encoding="utf-8"))
    return []


def discover_targets(
    project: str | None = None,
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
    extra_targets: list[str] | None = None,
) -> list[str]:
    """Discover proper-noun Strategic targets dynamically from project ledgers and metadata."""
    targets: list[str] = list(BASE_TARGETS)

    def _collect_from_project_dir(pdir: pathlib.Path) -> None:
        targets.append(pdir.name)
        meta_file = pdir / "PROBLEM_META.json"
        if meta_file.exists():
            try:
                m = json.loads(meta_file.read_text(encoding="utf-8"))
                if isinstance(m, dict):
                    for t in m.get("targets") or []:
                        if isinstance(t, str) and t.strip():
                            targets.append(t.strip())
            except Exception:
                pass
        prob_file = pdir / "PROBLEMS.json"
        if prob_file.exists():
            try:
                rows = json.loads(prob_file.read_text(encoding="utf-8"))
                if isinstance(rows, list):
                    for row in rows:
                        if isinstance(row, dict):
                            for key in ("project",):
                                val = str(row.get(key) or "").strip()
                                if val:
                                    targets.append(val)
            except Exception:
                pass

    if project:
        targets.append(project)
        _collect_from_project_dir(resolve_project_dir(project, workspace_root))
    elif workspace_root.is_dir():
        try:
            for child in workspace_root.iterdir():
                if child.is_dir() and not child.name.startswith(".") and (child / "PROBLEMS.json").exists():
                    _collect_from_project_dir(child)
        except Exception:
            pass

    if extra_targets:
        targets.extend(x.strip() for x in extra_targets if x and x.strip())
    return targets


def _render_problem_bullet(
    it: dict[str, Any],
    children_map: dict[str, list[dict[str, Any]]],
    depth: int = 0,
) -> list[str]:
    indent = "  " * depth
    status = it.get("status", "open")
    tier = it.get("return_tier", "moderate")
    pinned_ref = (it.get("pinned_plan") or "").strip()
    conj = f" (conjoins {', '.join(it['conjoins'])})" if it.get("conjoins") else ""
    sol = (it.get("solution") or "").strip()
    if status in ("solved", "unsolvable_halted"):
        outcome = it.get("resolution") or sol or "Halted"
        line = f"{indent}- **`{it['id']}`** [`{status}` · `{tier}`]: {it['title']} — {outcome}".rstrip(" —")
    elif sol:
        if pinned_ref:
            st_tag = (
                f"pinned -> {pinned_ref} · in-progress · fix-ready"
                if status == "in_progress"
                else f"pinned -> {pinned_ref} · fix-ready"
            )
        elif status == "in_progress":
            st_tag = "in-progress · fix-ready"
        else:
            st_tag = "fix-ready"
        line = f"{indent}- **`{it['id']}`** [`{tier}` · `{st_tag}`]: {it['title']}{conj} — Fix: {sol}"
    else:
        if pinned_ref:
            st_tag = (
                f"pinned -> {pinned_ref} · in-progress · needs-solution"
                if status == "in_progress"
                else f"pinned -> {pinned_ref} · needs-solution"
            )
        elif status == "in_progress":
            st_tag = "in-progress · needs-solution"
        else:
            st_tag = "needs-solution"
        line = f"{indent}- **`{it['id']}`** [`{tier}` · `{st_tag}`]: {it['title']}{conj} — Solution: None yet (open design problem)"
    if not line.endswith("."):
        line += "."
    out = [line]
    for child in children_map.get(it["id"], []):
        out.extend(_render_problem_bullet(child, children_map, depth + 1))
    return out


def _build_component_sections(
    subset: list[dict[str, Any]],
    component_order: list[str] | None = None,
) -> tuple[list[str], dict[str, list[dict[str, Any]]], dict[str, list[dict[str, Any]]]]:
    order = component_order or DEFAULT_COMPONENT_ORDER
    tier_rank = {"extravagant": 0, "moderate": 1, "diminishing": 2}
    by_id = {x["id"]: x for x in subset}
    children_map: dict[str, list[dict[str, Any]]] = {}
    roots_by_comp: dict[str, list[dict[str, Any]]] = {}
    ordered = sorted(subset, key=lambda x: (tier_rank.get(x.get("return_tier", "moderate"), 9), x["id"]))
    for it in ordered:
        parent_id = (it.get("parent_id") or "").strip()
        if parent_id and parent_id in by_id:
            children_map.setdefault(parent_id, []).append(it)
        else:
            comp = (it.get("component") or "Homeostasis").strip()
            roots_by_comp.setdefault(comp, []).append(it)
    seen_comps: list[str] = [c for c in order if c in roots_by_comp]
    for c in sorted(roots_by_comp.keys()):
        if c not in seen_comps:
            seen_comps.append(c)
    return seen_comps, roots_by_comp, children_map


def _build_flat_branch_roots(
    subset: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    tier_rank = {"extravagant": 0, "moderate": 1, "diminishing": 2}
    by_id = {x["id"]: x for x in subset}
    children_map: dict[str, list[dict[str, Any]]] = {}
    roots: list[dict[str, Any]] = []
    ordered = sorted(subset, key=lambda x: (tier_rank.get(x.get("return_tier", "moderate"), 9), x["id"]))
    for it in ordered:
        parent_id = (it.get("parent_id") or "").strip()
        if parent_id and parent_id in by_id:
            children_map.setdefault(parent_id, []).append(it)
        else:
            roots.append(it)
    return roots, children_map


def _format_tagline_bullet(comp: str, comp_taglines: dict[str, Any]) -> str | None:
    raw = comp_taglines.get(comp)
    if not isinstance(raw, str) or not raw.strip():
        return None
    text = raw.strip()
    if not text.startswith("- **Tagline**:"):
        text = f"- **Tagline**: {text}"
    if not text.endswith("."):
        text += "."
    return text


def save_problems(
    project: str,
    items: list[dict[str, Any]],
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
) -> tuple[pathlib.Path, pathlib.Path]:
    j_path, md_path, solved_md_path = project_ledger_paths(project, workspace_root)
    history_path = problem_history_path(project, workspace_root)
    proj_dir = resolve_project_dir(project, workspace_root)
    meta = load_project_meta(project, workspace_root)
    comp_order = meta.get("component_order") if isinstance(meta.get("component_order"), list) else DEFAULT_COMPONENT_ORDER
    comp_taglines = meta.get("component_taglines") if isinstance(meta.get("component_taglines"), dict) else {}

    prev_norm: str | None = None
    if j_path.exists():
        try:
            prev_raw = json.loads(j_path.read_text(encoding="utf-8"))
            if isinstance(prev_raw, list):
                prev_norm = _normalize_ledger_state(prev_raw)
        except Exception:
            prev_norm = None
    new_norm = _normalize_ledger_state(items)

    open_items = [x for x in items if x.get("status") in ("open", "in_progress")]
    closed_items = [x for x in items if x.get("status") not in ("open", "in_progress")]
    active_dev_items = [x for x in open_items if (x.get("branch") or "active_dev") == "active_dev"]
    active_focus_items = [x for x in active_dev_items if not (x.get("pinned_plan") or "").strip()]
    what_next_items = [x for x in active_dev_items if (x.get("pinned_plan") or "").strip()]
    storage_hom_items = [x for x in open_items if x.get("branch") == "storage_homeostasis"]
    parked_side_items = [x for x in open_items if x.get("branch") == "parked_side"]

    open_ids = sorted(x["id"] for x in open_items if not (x.get("pinned_plan") or "").strip())
    pinned_ids = sorted(x["id"] for x in open_items if (x.get("pinned_plan") or "").strip())
    solved_ids = sorted(x["id"] for x in closed_items)
    active_focus_count = len(open_ids)
    what_next_count = len(pinned_ids)
    solved_count = len(solved_ids)

    history = _load_history(history_path)
    state_changed = False
    if not history:
        state_changed = True
    else:
        last_entry = history[-1]
        if prev_norm != new_norm:
            state_changed = True
        elif (
            last_entry.get("active_focus_count"),
            last_entry.get("what_next_count"),
            last_entry.get("solved_count"),
            last_entry.get("open_ids"),
            last_entry.get("pinned_ids"),
            last_entry.get("solved_ids"),
        ) != (
            active_focus_count,
            what_next_count,
            solved_count,
            open_ids,
            pinned_ids,
            solved_ids,
        ):
            state_changed = True

    if state_changed:
        last_rev = max((int(r.get("revision", 0)) for r in history), default=0)
        revision = last_rev + 1
        updated_at = now_iso()
        hist_rec = {
            "revision": revision,
            "updated_at": updated_at,
            "project": project,
            "active_focus_count": active_focus_count,
            "what_next_count": what_next_count,
            "solved_count": solved_count,
            "open_ids": open_ids,
            "pinned_ids": pinned_ids,
            "solved_ids": solved_ids,
        }
        with history_path.open("a", encoding="utf-8") as hfh:
            hfh.write(json.dumps(hist_rec) + "\n")
    else:
        revision = int(history[-1].get("revision", 1))
        updated_at = str(history[-1].get("updated_at") or now_iso())

    j_path.write_text(json.dumps(items, indent=2) + "\n", encoding="utf-8")

    extrav_n = sum(1 for x in open_items if x.get("return_tier") == "extravagant")
    mod_n = sum(1 for x in open_items if x.get("return_tier") == "moderate")
    dim_n = sum(1 for x in open_items if x.get("return_tier") == "diminishing")
    no_sol_n = sum(1 for x in open_items if not (x.get("solution") or "").strip())
    ready_n = len(open_items) - no_sol_n

    header_bullets: list[str] = []
    for hb in meta.get("header_bullets") or []:
        if isinstance(hb, str) and hb.strip():
            line = hb.strip()
            if not line.startswith("- "):
                line = f"- {line}"
            if not line.endswith("."):
                line += "."
            header_bullets.append(line)

    chains_path = proj_dir / "PROBLEM_CHAINS.json"
    chain_lines: list[str] = []
    if chains_path.exists():
        try:
            chains = json.loads(chains_path.read_text(encoding="utf-8"))
            if chains:
                chain_lines.extend(["## Causal Problem Chains", ""])
                for ch in chains:
                    chain_lines.append(f"- **{ch['name']}**: `{ch['pipeline']}`.")
                chain_lines.append("")
        except Exception:
            pass

    ledger_version_line = (
        f"- **Ledger Version**: `v{revision}` (`{updated_at}`, history tracked in `PROBLEM_HISTORY.jsonl`)."
    )
    branch_summary = ""
    if storage_hom_items or parked_side_items:
        branch_summary = (
            f", `{len(active_dev_items)}` `active_dev`, "
            f"`{len(storage_hom_items)}` `storage_homeostasis`, "
            f"`{len(parked_side_items)}` `parked_side`"
        )
    open_comps, open_roots, open_children = _build_component_sections(active_focus_items, comp_order)
    lines = [
        f"# Open Problem & Critique Map (`{project}`)",
        "",
        ledger_version_line,
        f"- **Open Triage Summary**: `{extrav_n}` `extravagant`, `{mod_n}` `moderate`, `{dim_n}` `diminishing` (`{ready_n}` `fix-ready`, `{no_sol_n}` `needs-solution`, `{active_focus_count}` `active_focus`, `{what_next_count}` `what_next`{branch_summary}; `{len(closed_items)}` archived in `SOLVED_PROBLEMS.md`).",
        *header_bullets,
        "",
        *chain_lines,
        "## Active Focus",
        "",
    ]
    if not open_comps:
        if what_next_items or storage_hom_items or parked_side_items:
            lines.extend(["- Zero unpinned active-focus problems; remaining open items are pinned or backgrounded below.", ""])
        else:
            lines.extend(["- Zero open foreground problems.", ""])
    else:
        for comp in open_comps:
            lines.extend([f"## {comp}", ""])
            tagline_bullet = _format_tagline_bullet(comp, comp_taglines)
            if tagline_bullet:
                lines.append(tagline_bullet)
            for root_it in open_roots[comp]:
                lines.extend(_render_problem_bullet(root_it, open_children, depth=0))
            lines.append("")

    if what_next_items:
        wn_comps, wn_roots, wn_children = _build_component_sections(what_next_items, comp_order)
        lines.extend(["## What Next (Pinned)", ""])
        for comp in wn_comps:
            lines.extend([f"## What Next: {comp}", ""])
            tagline_bullet = _format_tagline_bullet(comp, comp_taglines)
            if tagline_bullet:
                lines.append(tagline_bullet)
            for root_it in wn_roots[comp]:
                lines.extend(_render_problem_bullet(root_it, wn_children, depth=0))
            lines.append("")

    if storage_hom_items:
        lines.extend(["## Standing Branch: Storage Homeostasis (Intelligence Engine · Backgrounded)", ""])
        sh_note = str(meta.get("storage_homeostasis_note") or "").strip()
        if not sh_note and (proj_dir / "STORAGE_RUNWAY.md").exists():
            sh_note = "- **Standing Background Scope**: Monitored in the background by `Intelligence Engine` against [STORAGE_RUNWAY.md](STORAGE_RUNWAY.md) thresholds until `gap = 0` while foreground engineering proceeds uninterrupted."
        if sh_note:
            if not sh_note.startswith("- "):
                sh_note = f"- {sh_note}"
            if not sh_note.endswith("."):
                sh_note += "."
            lines.append(sh_note)
        sh_roots, sh_children = _build_flat_branch_roots(storage_hom_items)
        for root_it in sh_roots:
            lines.extend(_render_problem_bullet(root_it, sh_children, depth=0))
        lines.append("")

    if parked_side_items:
        lines.extend(["## Side-Parked & Pinned Meta/Packaging", ""])
        ps_note = str(meta.get("parked_side_note") or "").strip()
        if ps_note:
            if not ps_note.startswith("- "):
                ps_note = f"- {ps_note}"
            if not ps_note.endswith("."):
                ps_note += "."
            lines.append(ps_note)
        ps_roots, ps_children = _build_flat_branch_roots(parked_side_items)
        for root_it in ps_roots:
            lines.extend(_render_problem_bullet(root_it, ps_children, depth=0))
        lines.append("")

    md_path.write_text("\n".join(lines), encoding="utf-8")

    closed_comps, closed_roots, closed_children = _build_component_sections(closed_items, comp_order)
    slines = [
        f"# Solved & Halted Problem Archive (`{project}`)",
        "",
        ledger_version_line,
        f"- **Archived Count**: `{len(closed_items)}` resolved or halted items moved out of `PROBLEMS.md`.",
        "",
    ]
    if not closed_comps:
        slines.extend(["## Archive", "", "- Zero solved problems archived yet.", ""])
    else:
        for comp in closed_comps:
            slines.extend([f"## {comp}", ""])
            for root_it in closed_roots[comp]:
                slines.extend(_render_problem_bullet(root_it, closed_children, depth=0))
            slines.append("")
    solved_md_path.write_text("\n".join(slines), encoding="utf-8")
    return j_path, md_path


def check_strategic_text(
    text: str,
    extra_targets: list[str] | None = None,
    prune: bool = False,
    project: str | None = None,
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
) -> dict[str, Any]:
    targets = discover_targets(project=project, workspace_root=workspace_root, extra_targets=extra_targets)
    masked = text
    for t in sorted(set(targets), key=len, reverse=True):
        masked = re.sub(rf"\b{re.escape(t)}\b", "TARGET_ENTITY", masked, flags=re.IGNORECASE)
    masked = re.sub(r"\bP-\d{3,4}\b", "TARGET_ID", masked)

    raw_tokens = re.findall(r"[A-Za-z0-9_]+(?:[-'][A-Za-z0-9_]+)*", masked)
    allowed_all = STRATEGIC_NOUNS | STRATEGIC_VERBS | STRATEGIC_FRAME | STRATEGIC_GLUE | {"target_entity", "target_id"}
    anchors = STRATEGIC_NOUNS | STRATEGIC_VERBS

    violations: list[dict[str, str]] = []
    disallowed_words: set[str] = set()

    for idx, tok in enumerate(raw_tokens):
        clean = tok.lower().replace("'", "")
        if re.fullmatch(r"\d+(?:\.\d+)?", clean):
            continue
        if clean in allowed_all:
            continue
        disallowed_words.add(tok)
        lo = max(0, idx - 3)
        hi = min(len(raw_tokens), idx + 4)
        window_tokens = raw_tokens[lo:hi]
        nearby_anchors = [
            w for w in window_tokens if w.lower().replace("'", "") in anchors and w != tok
        ]
        anchor_note = (
            f"adjacent to Strategic token(s) {nearby_anchors}"
            if nearby_anchors
            else "outside Strategic noun/verb ceiling"
        )
        violations.append(
            {
                "token": tok,
                "reason": anchor_note,
                "window": " ".join(window_tokens).replace("TARGET_ENTITY", "<Target>").replace("TARGET_ID", "<ID>"),
            }
        )

    has_critique = bool(re.search(r"\bcritique\b", text, flags=re.IGNORECASE))
    if not has_critique:
        violations.append(
            {
                "token": "<missing Critique>",
                "reason": "Strategic output must end with a Critique section",
                "window": text[-80:].strip(),
            }
        )

    pruned_text = text
    if prune and disallowed_words:
        for bad in sorted(disallowed_words, key=len, reverse=True):
            pruned_text = re.sub(rf"\b{re.escape(bad)}\b\s*", "", pruned_text)
        pruned_text = re.sub(r"[ \t]{2,}", " ", pruned_text)

    return {
        "pov": "strategic",
        "pass": len(violations) == 0,
        "violation_count": len(violations),
        "violations": violations,
        "pruned_text": pruned_text if prune else None,
    }


def render_strategic_overview(
    project: str,
    items: list[dict[str, Any]] | None = None,
    workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT,
) -> tuple[pathlib.Path, list[dict[str, Any]], list[str], dict[str, Any]]:
    all_items = items if items is not None else load_problems(project, workspace_root)
    open_items = [x for x in all_items if x.get("status") in ("open", "in_progress")]
    tier_rank = {"extravagant": 0, "moderate": 1, "diminishing": 2}
    by_id = {x["id"]: x for x in open_items}
    s_children: dict[str, list[dict[str, Any]]] = {}
    s_roots: dict[str, list[dict[str, Any]]] = {}
    s_order = ["Homeostasis", "Goal", "Gap", "Reality", "Quarantine", "Desire"]
    for it in sorted(open_items, key=lambda x: (tier_rank.get(x.get("return_tier", "moderate"), 9), x["id"])):
        pid = (it.get("parent_id") or "").strip()
        if pid and pid in by_id:
            s_children.setdefault(pid, []).append(it)
        else:
            sn = it.get("strategic_noun") or "Homeostasis"
            s_roots.setdefault(sn, []).append(it)

    def _render_s_item(it: dict[str, Any], depth: int = 0) -> list[str]:
        ind = "  " * depth
        sn = it.get("strategic_noun") or "Homeostasis"
        st = it.get("strategic_state") or "wait"
        has_ans = "has Answer" if (it.get("solution") or "").strip() else "has no Answer"
        verb_st = {"fault": "faults", "halt": "halts", "run": "runs", "wait": "waits"}.get(st, "waits")
        prefix = f"Persistence {sn}" if it.get("component") == "Persistence" else sn
        row = f"{ind}- {it['id']}: {prefix} {verb_st} and {has_ans}."
        rows_out = [row]
        for ch in s_children.get(it["id"], []):
            rows_out.extend(_render_s_item(ch, depth + 1))
        return rows_out

    ov_lines = ["# Problem Overview", ""]
    for sn in [g for g in s_order if g in s_roots]:
        ov_lines.extend([f"## {sn}", ""])
        for root_it in s_roots[sn]:
            ov_lines.extend(_render_s_item(root_it, 0))
        ov_lines.append("")

    fault_ids = [x["id"] for x in open_items if x.get("strategic_state") == "fault"]
    unsolved_ids = [x["id"] for x in open_items if not (x.get("solution") or "").strip()]
    crit_parts = []
    if fault_ids:
        crit_parts.append(f"{', '.join(fault_ids)} fault Homeostasis")
    if unsolved_ids:
        crit_parts.append(f"{', '.join(unsolved_ids)} have no Answer and wait")
    if not crit_parts:
        crit_parts.append("Homeostasis runs")
    ov_lines.extend(["## Critique", "", f"- {'; '.join(crit_parts)}.", ""])
    ov_text = "\n".join(ov_lines)
    ov_path = resolve_project_dir(project, workspace_root) / "STRATEGIC_PROBLEM_OVERVIEW.md"
    ov_path.write_text(ov_text, encoding="utf-8")
    chk = check_strategic_text(ov_text, project=project, workspace_root=workspace_root)
    return ov_path, open_items, unsolved_ids, chk


def register_check_strategic_parser(sub: Any) -> Any:
    p_chk = sub.add_parser("check-strategic", help="Run deterministic noun-adjacency & vocabulary check on Strategic text")
    p_chk.add_argument("--text", default="", help="Inline Strategic text to validate")
    p_chk.add_argument("--file", default="", help="File containing Strategic text to validate")
    p_chk.add_argument("--project", default="", help="Optional project directory for dynamic target lookup")
    p_chk.add_argument("--targets", default="", help="Comma-separated extra proper target names")
    p_chk.add_argument("--prune", action="store_true", help="Emit pruned text with disallowed nouns stripped")
    return p_chk


def register_problem_parser(sub: Any, default_project: str = "") -> Any:
    p_prob = sub.add_parser("problem", help="Record, nest, list, and solve critique problems")
    psub = p_prob.add_subparsers(dest="pcmd", required=True)

    pa = psub.add_parser("add", help="Add a top-level problem or nested sub-problem under a component header")
    pa.add_argument("--project", default=default_project, required=not bool(default_project))
    pa.add_argument("--component", default="Homeostasis", help="Component header")
    pa.add_argument("--parent", default="", help="Optional parent Problem ID to nest as a sub-bullet")
    pa.add_argument("--pov", choices=VALID_POVS, required=True)
    pa.add_argument("--tier", choices=VALID_TIERS, required=True)
    pa.add_argument("--cluster", required=True, help="Root-cause cluster slug grouping conjoining symptoms")
    pa.add_argument("--conjoins", default="", help="Comma-separated symptom tags or problem IDs solved together")
    pa.add_argument("--source", default="critique", help="Where spotted: critique, execution, or spitball")
    pa.add_argument("--title", required=True)
    pa.add_argument("--solution", default="", help="Optional known fix; omit when problem has no solution yet")
    pa.add_argument("--pinned-plan", default="", help="Optional pinned plan ID on BOARD.md (e.g. PLAN-007)")
    pa.add_argument("--branch", choices=VALID_BRANCHES, default="active_dev", help="Problem branch lane")
    pa.add_argument("--s-noun", default="Homeostasis", choices=("Goal", "Desire", "Reality", "Quarantine", "Gap", "Homeostasis"))
    pa.add_argument("--s-state", default="wait", choices=("run", "wait", "fault", "halt"))

    po = psub.add_parser("overview", help="Walk down all open problems and render a pure Strategic Overview")
    po.add_argument("--project", default=default_project, required=not bool(default_project))

    pl = psub.add_parser("list", help="List triaged problems")
    pl.add_argument("--project", default=default_project, required=not bool(default_project))
    pl.add_argument("--component", default=None)
    pl.add_argument("--tier", choices=VALID_TIERS, default=None)
    pl.add_argument("--branch", choices=VALID_BRANCHES, default=None)

    ps = psub.add_parser("solve", help="Mark a problem solved or unsolvable_halted")
    ps.add_argument("problem_id")
    ps.add_argument("--project", default=default_project, required=not bool(default_project))
    ps.add_argument("--halt-unsolvable", action="store_true")
    ps.add_argument("--note", default="")

    pst = psub.add_parser("start", help="Mark a problem in_progress and notify Coordinator / Strategic inbox")
    pst.add_argument("problem_id")
    pst.add_argument("--project", default=default_project, required=not bool(default_project))
    pst.add_argument("--note", default="")

    pu = psub.add_parser("update", help="Update a problem's component, tier, pin plan, title, or solution")
    pu.add_argument("problem_id")
    pu.add_argument("--project", default=default_project, required=not bool(default_project))
    pu.add_argument("--component", default=None, help="Updated component header")
    pu.add_argument("--tier", choices=VALID_TIERS, default=None, help="Updated return tier")
    pin_grp = pu.add_mutually_exclusive_group()
    pin_grp.add_argument("--pin", default=None, metavar="PLAN_ID", help="Pin under What Next (Pinned) with plan ID")
    pin_grp.add_argument("--unpin", action="store_true", help="Remove pinned_plan and return item to Active Focus")
    pu.add_argument("--title", default=None, help="Updated problem title")
    pu.add_argument("--solution", default=None, help="Updated proposed solution")
    pu.add_argument("--branch", choices=VALID_BRANCHES, default=None, help="Optional branch lane override")
    pu.add_argument("--conjoins", default=None, help="Optional comma-separated conjoined tags or problem IDs")
    return p_prob


def handle_check_strategic_cmd(args: argparse.Namespace, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> int:
    raw = args.text
    if args.file:
        raw = pathlib.Path(args.file).read_text(encoding="utf-8")
    if not raw:
        raw = sys.stdin.read()
    extra = [x.strip() for x in args.targets.split(",") if x.strip()]
    proj = getattr(args, "project", "") or None
    res = check_strategic_text(raw, extra_targets=extra, prune=args.prune, project=proj, workspace_root=workspace_root)
    print(json.dumps(res, indent=2))
    return 0 if res["pass"] else 2


def handle_problem_cmd(args: argparse.Namespace, workspace_root: pathlib.Path = DEFAULT_WORKSPACE_ROOT) -> int:
    items = load_problems(args.project, workspace_root)
    if args.pcmd == "add":
        max_num = 0
        for existing_it in items:
            m = re.match(r"^P-(\d+)$", str(existing_it.get("id", "")).upper())
            if m:
                max_num = max(max_num, int(m.group(1)))
        pid = f"P-{max(len(items), max_num) + 1:03d}"
        conjoins = [x.strip() for x in args.conjoins.split(",") if x.strip()]
        parent_id = args.parent.strip().upper()
        comp = args.component.strip()
        if parent_id:
            for p in items:
                if p["id"].upper() == parent_id:
                    comp = p.get("component") or comp
                    break
        rec: dict[str, Any] = {
            "id": pid,
            "project": args.project,
            "component": comp,
            "parent_id": parent_id,
            "pov": args.pov,
            "return_tier": args.tier,
            "cluster": args.cluster,
            "conjoins": conjoins,
            "source": args.source,
            "title": args.title.rstrip("."),
            "solution": args.solution.rstrip("."),
            "strategic_noun": args.s_noun,
            "strategic_state": args.s_state,
            "status": "open",
            "created_at": now_iso(),
            "resolution": "",
        }
        if getattr(args, "pinned_plan", "").strip():
            rec["pinned_plan"] = args.pinned_plan.strip()
        if getattr(args, "branch", "active_dev") != "active_dev":
            rec["branch"] = args.branch
        items.append(rec)
        jp, mp = save_problems(args.project, items, workspace_root)
        print(json.dumps({"added": rec, "ledger_json": str(jp), "ledger_md": str(mp)}, indent=2))
        return 0

    if args.pcmd == "list":
        rows = [
            x for x in items
            if x["status"] in ("open", "in_progress")
            and (args.tier is None or x["return_tier"] == args.tier)
            and (args.component is None or x.get("component") == args.component)
            and (getattr(args, "branch", None) is None or (x.get("branch") or "active_dev") == args.branch)
        ]
        print(json.dumps({"project": args.project, "open_count": len(rows), "problems": rows}, indent=2))
        return 0

    if args.pcmd == "start":
        for x in items:
            if x["id"].upper() == args.problem_id.upper():
                x["status"] = "in_progress"
                x["started_at"] = now_iso()
                jp, mp = save_problems(args.project, items, workspace_root)
                inbox = ops_inbox_path(args.project, workspace_root)
                existing = [json.loads(l) for l in inbox.read_text(encoding="utf-8").splitlines() if l.strip()] if inbox.exists() else []
                rec = {
                    "report_id": f"OPS-{len(existing) + 1:04d}",
                    "project": args.project,
                    "component": x.get("component") or "Homeostasis",
                    "problem_id": x["id"],
                    "resulting_state": "run",
                    "summary": f"Started work on {x['id']} ({x.get('component')}): {args.note or x['title']}",
                    "delta": f"{x['id']} status -> in_progress",
                    "next_step": args.note or x.get("solution") or "Design and implement fix",
                    "created_at": now_iso(),
                    "pulled_by_strategic": False,
                }
                with inbox.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")
                print(json.dumps({"started": x, "ops_notice": rec, "ledger_md": str(mp)}, indent=2))
                return 0
        print(f"Problem {args.problem_id!r} not found.", file=sys.stderr)
        return 1

    if args.pcmd == "update":
        for x in items:
            if x["id"].upper() == args.problem_id.upper():
                changed = False
                if args.component is not None:
                    comp_val = args.component.strip()
                    if comp_val and x.get("component") != comp_val:
                        x["component"] = comp_val
                        changed = True
                if args.tier is not None and x.get("return_tier") != args.tier:
                    x["return_tier"] = args.tier
                    changed = True
                if args.pin is not None:
                    pin_val = args.pin.strip()
                    if pin_val:
                        if x.get("pinned_plan") != pin_val:
                            x["pinned_plan"] = pin_val
                            changed = True
                    elif "pinned_plan" in x:
                        x.pop("pinned_plan", None)
                        changed = True
                if args.unpin and "pinned_plan" in x:
                    x.pop("pinned_plan", None)
                    changed = True
                if args.title is not None:
                    title_val = args.title.strip().rstrip(".")
                    if x.get("title") != title_val:
                        x["title"] = title_val
                        changed = True
                if args.solution is not None:
                    sol_val = args.solution.strip().rstrip(".")
                    if x.get("solution") != sol_val:
                        x["solution"] = sol_val
                        changed = True
                if getattr(args, "branch", None) is not None:
                    if args.branch == "active_dev":
                        if "branch" in x:
                            x.pop("branch", None)
                            changed = True
                    elif x.get("branch") != args.branch:
                        x["branch"] = args.branch
                        changed = True
                if getattr(args, "conjoins", None) is not None:
                    conj_val = [c.strip() for c in args.conjoins.split(",") if c.strip()]
                    if x.get("conjoins") != conj_val:
                        x["conjoins"] = conj_val
                        changed = True
                if changed:
                    x["updated_at"] = now_iso()
                jp, mp = save_problems(args.project, items, workspace_root)
                print(json.dumps({"updated": x, "changed": changed, "ledger_json": str(jp), "ledger_md": str(mp)}, indent=2))
                return 0
        print(f"Problem {args.problem_id!r} not found.", file=sys.stderr)
        return 1

    if args.pcmd == "solve":
        for x in items:
            if x["id"].upper() == args.problem_id.upper():
                x["status"] = "unsolvable_halted" if args.halt_unsolvable else "solved"
                x["resolution"] = (args.note or x["solution"]).rstrip(".")
                x["resolved_at"] = now_iso()
                jp, mp = save_problems(args.project, items, workspace_root)
                print(json.dumps({"updated": x, "ledger_md": str(mp)}, indent=2))
                return 0
        print(f"Problem {args.problem_id!r} not found.", file=sys.stderr)
        return 1

    if args.pcmd == "overview":
        ov_path, open_items, unsolved_ids, chk = render_strategic_overview(args.project, items, workspace_root)
        print(
            json.dumps(
                {
                    "overview_path": str(ov_path),
                    "open_count": len(open_items),
                    "unsolved_count": len(unsolved_ids),
                    "check_strategic": chk,
                },
                indent=2,
            )
        )
        return 0 if chk["pass"] else 2

    return 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Meta-Architecture Problem Tracker & Strategic Gate CLI.")
    ap.add_argument("--workspace-root", type=pathlib.Path, default=DEFAULT_WORKSPACE_ROOT)
    sub = ap.add_subparsers(dest="cmd", required=True)
    register_check_strategic_parser(sub)
    register_problem_parser(sub)
    args = ap.parse_args(argv)
    if args.cmd == "check-strategic":
        return handle_check_strategic_cmd(args, args.workspace_root)
    if args.cmd == "problem":
        return handle_problem_cmd(args, args.workspace_root)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
