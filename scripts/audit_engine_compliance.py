#!/usr/bin/env python3
"""Audit an engine repository for <=80-col .txt maps, 1-sentence .md sections, zero domain bleed, and <=27-word strategic reports."""
from __future__ import annotations

import argparse
import pathlib
import re
import sys


def _count_sentences(text: str) -> int:
    cleaned = re.sub(r"`[^`]+`", "CODE", text.strip())
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = re.sub(r"\*\*\d+\.\s+", "**", cleaned)
    for abbr in ("U.S.", "vs.", "e.g.", "i.e.", "etc.", "Dr.", "Mr.", "Ms."):
        cleaned = cleaned.replace(abbr, abbr.replace(".", ""))
    if not cleaned:
        return 0
    if re.findall(r"[.!?]\s+[A-Z]", cleaned):
        return 2
    return 1


SLOP_WORDS_DEFAULT = (
    "orthogonal,idempotent,synthesize,synthesized,attenuate,attenuated,"
    "masquerade,masquerading,bootstrap,bootstraps,operationalize,leverage,"
    "facilitate,heuristic,seamlessly,transparently,comprehensively,granular,"
    "cybernetic,dialectic,cleanly,strictly,automatically"
)


def audit_strategic_report(report_path: pathlib.Path, max_words: int = 27, slop_rx: re.Pattern[str] | None = None) -> list[str]:
    """Verify every section in a strategic report has strictly 1 sentence and <= max_words words, including Problems, Solutions, and What Next."""
    errs: list[str] = []
    if not report_path.exists():
        return [f"Strategic report not found: {report_path}"]

    lines = report_path.read_text(encoding="utf-8").splitlines()
    sections: list[tuple[str, str]] = []
    cur_heading: str | None = None
    cur_body: list[str] = []

    for idx, raw in enumerate(lines):
        s = raw.strip()
        if s.startswith("#"):
            if cur_heading is not None and cur_body:
                sections.append((cur_heading, " ".join(cur_body).strip()))
            cur_heading = s.lstrip("#").strip()
            cur_body = []
        elif idx + 1 < len(lines) and lines[idx + 1].strip() and set(lines[idx + 1].strip()) <= {"=", "-"}:
            if cur_heading is not None and cur_body:
                sections.append((cur_heading, " ".join(cur_body).strip()))
            cur_heading = s
            cur_body = []
        elif s and set(s) <= {"=", "-"}:
            continue
        elif s and not s.startswith("<!--"):
            if cur_heading is None:
                cur_heading = "Preamble"
            cur_body.append(s.lstrip("-* ").strip())

    if cur_heading is not None and cur_body:
        sections.append((cur_heading, " ".join(cur_body).strip()))

    if not sections:
        errs.append(f"{report_path.name}: report contains zero content sections")
        return errs

    heading_lows = {h.lower() for h, _ in sections}
    for req in ("problems", "solutions", "what next"):
        if not any(req in h for h in heading_lows):
            errs.append(f"{report_path.name}: missing required strategic section '{req.title()}'")

    for heading, body in sections:
        words = [w for w in re.split(r"\s+", body) if w]
        if len(words) > max_words:
            errs.append(f"{report_path.name} [{heading}]: {len(words)} words exceeds {max_words}-word cap: {body}")
        sc = _count_sentences(body)
        if sc != 1:
            errs.append(f"{report_path.name} [{heading}]: must be strictly 1 sentence: {body}")
        if slop_rx is not None:
            m_slop = slop_rx.search(body)
            if m_slop:
                errs.append(f"{report_path.name} [{heading}]: forbidden slop word '{m_slop.group(0)}': {body}")

    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default=".", help="Repository root path")
    ap.add_argument("--max-cols", type=int, default=80, help="Max line width for .txt blueprints")
    ap.add_argument(
        "--forbid",
        default="coin,coins,numismatic,numismatics,brazzers,amaterasu,xxx_collection,movie,movies",
        help="Comma-separated forbidden domain words in src/ and pyproject.toml",
    )
    ap.add_argument(
        "--forbid-slop",
        default=SLOP_WORDS_DEFAULT,
        help="Comma-separated forbidden jargon/filler words in .txt, .md (excluding CHANGELOG.md), and strategic reports",
    )
    ap.add_argument("--require-compartment-arch", action="store_true", help="Require at least one sub-compartment ARCHITECTURE.txt")
    ap.add_argument("--require-route-tests", action="store_true", help="Require tests/<compartment>/**/test_*.py to declare Engine > Compartment [> Sub-Compartment] routes and Input -> Output contracts")
    ap.add_argument("--strategic-report", type=pathlib.Path, default=None, help="Optional strategic report path to verify (1 sentence, <=27 words)")
    args = ap.parse_args()

    root = pathlib.Path(args.repo).resolve()
    errors: list[str] = []
    slop_terms = [w.strip() for w in args.forbid_slop.split(",") if w.strip()]
    slop_rx = re.compile(r"\b(" + "|".join(re.escape(w) for w in slop_terms) + r")\b", re.IGNORECASE) if slop_terms else None

    skip_dirs = {".git", "node_modules", "venv", ".venv", "site-packages", "__pycache__", "subjects", "examples", "tests", "archive", "runtime"}
    gnu_rx = re.compile(r"\b(SYNOPSIS|SEE ALSO|[A-Z0-9_]+\([1-9]\))\b")
    impl_file_rx = re.compile(r"\b[A-Za-z0-9_]+\.(?:py|sh|js|ts|go|rs)\b")

    # 1. Plain-text blueprint width, GNU header & ARCHITECTURE.txt zero-filename checks (root + sub-compartments)
    txt_files = [
        p
        for p in sorted(root.rglob("*.txt"))
        if p.exists()
        and not (set(p.relative_to(root).parts) & skip_dirs)
        and (p.parent == root or p.name in ("ARCHITECTURE.txt", "DESIGN.txt", "README.txt"))
    ]
    sub_arch_count = sum(1 for p in txt_files if p.parent != root and p.name == "ARCHITECTURE.txt")
    if args.require_compartment_arch and sub_arch_count == 0:
        errors.append(f"{root.name}: zero sub-compartment ARCHITECTURE.txt files found")

    for txt_path in txt_files:
        rel_txt = txt_path.relative_to(root)
        for idx, line in enumerate(txt_path.read_text(encoding="utf-8").splitlines(), 1):
            if len(line) > args.max_cols:
                errors.append(f"{rel_txt}:{idx} exceeds {args.max_cols} cols ({len(line)})")
            if gnu_rx.search(line):
                errors.append(f"{rel_txt}:{idx} contains man-page header: {line.strip()}")
            if txt_path.name == "ARCHITECTURE.txt" and impl_file_rx.search(line):
                errors.append(f"{rel_txt}:{idx} contains implementation filename in ARCHITECTURE.txt: {line.strip()}")
            if slop_rx is not None:
                m_slop = slop_rx.search(line)
                if m_slop:
                    errors.append(f"{rel_txt}:{idx} contains forbidden slop word '{m_slop.group(0)}': {line.strip()}")

    # 2. Markdown one-sentence-per-section / bullet check
    md_skip = {".git", "node_modules", "venv", ".venv", "site-packages", "__pycache__", "archive", "runtime"}
    md_files = [
        p
        for p in sorted(root.rglob("*.md"))
        if p.exists() and not (set(p.relative_to(root).parts) & md_skip) and "subjects" not in p.relative_to(root).parts[:2]
    ]
    for md_path in md_files:
        in_code = False
        rel = md_path.relative_to(root)
        for idx, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
            s = line.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code or not s or s.startswith("#") or s.startswith("<!--") or s.startswith("|"):
                continue
            if gnu_rx.search(s):
                errors.append(f"{rel}:{idx} contains man-page header: {s}")
            if _count_sentences(s) > 1:
                errors.append(f"{rel}:{idx} multiple sentences in one section/bullet: {s}")
            if slop_rx is not None and md_path.name.upper() != "CHANGELOG.MD":
                s_no_code = re.sub(r"`[^`]+`", "", s)
                m_slop = slop_rx.search(s_no_code)
                if m_slop:
                    errors.append(f"{rel}:{idx} contains forbidden slop word '{m_slop.group(0)}': {s}")

    # 3. Core source & package metadata domain-bleed check
    words = [w.strip() for w in args.forbid.split(",") if w.strip()]
    if words:
        bleed_rx = re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")\b", re.IGNORECASE)
        targets: list[pathlib.Path] = []
        if (root / "src").exists():
            targets.extend(sorted((root / "src").rglob("*.py")))
        if (root / "policies").exists():
            targets.extend(sorted((root / "policies").rglob("*.json")))
        if (root / "pyproject.toml").exists():
            targets.append(root / "pyproject.toml")
        for t_path in targets:
            rel = t_path.relative_to(root)
            for idx, line in enumerate(t_path.read_text(encoding="utf-8").splitlines(), 1):
                if bleed_rx.search(line):
                    errors.append(f"{rel}:{idx} forbidden domain bleed: {line.strip()}")

    # 4. Optional Route-Indexed Compartment Input -> Output Test check
    if args.require_route_tests:
        tests_root = root / "tests"
        if not tests_root.exists():
            errors.append(f"{root.name}: missing tests/ directory for --require-route-tests")
        else:
            comp_dirs = [
                d for d in sorted(tests_root.iterdir())
                if d.is_dir() and d.name not in ("__pycache__", "fixtures", "helpers") and not d.name.startswith(".")
            ]
            stray_root_tests = sorted(tests_root.glob("test_*.py"))
            for stf in stray_root_tests:
                errors.append(f"{stf.relative_to(root)}: test file must live inside tests/<compartment>/ (or tests/<compartment>/<sub_compartment>/)")
            if not comp_dirs:
                errors.append(f"{root.name}: tests/ must contain compartment subdirectories (tests/<compartment>/)")
            route_rx = re.compile(r"[A-Za-z0-9_ ]+\s*>\s*[A-Za-z0-9_ /-]+")
            in_rx = re.compile(r"\bInput\s*:", re.IGNORECASE)
            out_rx = re.compile(r"\b(?:Desired\s+)?Output\s*:", re.IGNORECASE)
            fn_rx = re.compile(r"^\s*def\s+(test_[A-Za-z0-9_]+)\s*\(", re.MULTILINE)
            doc_rx = re.compile(
                r'^\s*def\s+(test_[A-Za-z0-9_]+)\s*\([^)]*\)\s*(?:->[^:]+)?:\s*\n\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')',
                re.MULTILINE | re.DOTALL,
            )
            for cdir in comp_dirs:
                t_files = sorted(cdir.rglob("test_*.py"))
                if not t_files:
                    errors.append(f"tests/{cdir.name}: compartment test folder contains zero test_*.py files")
                for tf in t_files:
                    rel_tf = tf.relative_to(root)
                    txt = tf.read_text(encoding="utf-8")
                    head = "\n".join(txt.splitlines()[:40])
                    if not route_rx.search(head):
                        errors.append(f"{rel_tf}: module docstring must declare route 'Engine > Compartment [> Sub-Compartment]'")
                    if not (in_rx.search(head) and out_rx.search(head)):
                        errors.append(f"{rel_tf}: module docstring must declare 'Input:' and 'Output:' (or 'Desired Output:') contract")
                    all_fns = fn_rx.findall(txt)
                    docs_by_fn = {m.group(1): (m.group(2) if m.group(2) is not None else m.group(3)) for m in doc_rx.finditer(txt)}
                    for fn_name in all_fns:
                        fn_doc = docs_by_fn.get(fn_name, "")
                        if not fn_doc:
                            errors.append(f"{rel_tf}:{fn_name} missing docstring with route + Input/Output description")
                            continue
                        if not route_rx.search(fn_doc):
                            errors.append(f"{rel_tf}:{fn_name} docstring missing route 'Engine > Compartment [> Sub-Compartment]'")
                        if not (in_rx.search(fn_doc) and out_rx.search(fn_doc)):
                            errors.append(f"{rel_tf}:{fn_name} docstring missing 'Input:' and 'Output:' contract")

    # 5. Optional Strategic Report check (1 sentence, <= 27 words per section, zero slop)
    if args.strategic_report is not None:
        errors.extend(audit_strategic_report(args.strategic_report, slop_rx=slop_rx))

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1

    print(
        f"OK: {root.name} passed <= {args.max_cols}-col .txt ({len(txt_files)} files, {sub_arch_count} compartment maps), "
        f"1-sentence .md, and zero-bleed checks."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
