"""Route: Meta-Architecture > Problem Tracker > Ledger_And_Renderer

Input: Temporary project ledgers, CLI arguments for add/update/solve/overview, and multi-branch records.
Output: Verified three-lane Markdown maps, append-only PROBLEM_HISTORY.jsonl revisions, and Strategic gate pass verdicts.
"""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

TRACKER_DIR = pathlib.Path(__file__).resolve().parents[2]
if str(TRACKER_DIR) not in sys.path:
    sys.path.insert(0, str(TRACKER_DIR))

import tracker  # noqa: E402


class TestProblemTrackerRoutes(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        out = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = tracker.main(argv)
        return rc, out.getvalue(), err.getvalue()

    def test_three_lane_rendering_and_ledger_version_headers(self) -> None:
        """Route: Meta-Architecture > Problem Tracker > Active_Solved_Pinned_Renderer

        Input: A project ledger containing unpinned open items, pinned items, and solved items.
        Output: PROBLEMS.md renders Active Focus (## <Component>) and What Next (Pinned) (## What Next: <Component>), SOLVED_PROBLEMS.md keeps solved items, and both display Ledger Version v1.
        """
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp)
            proj = ws / "demo-engine"
            proj.mkdir()
            items = [
                {
                    "id": "P-001",
                    "project": "demo-engine",
                    "component": "Persistence",
                    "parent_id": "",
                    "pov": "technical",
                    "return_tier": "extravagant",
                    "cluster": "queue-lock",
                    "conjoins": [],
                    "source": "critique",
                    "title": "Queue lock blocks concurrent writers",
                    "solution": "Add per-client lock",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
                {
                    "id": "P-002",
                    "project": "demo-engine",
                    "component": "OptiPlex",
                    "parent_id": "",
                    "pov": "operational",
                    "return_tier": "diminishing",
                    "cluster": "optiplex-join",
                    "conjoins": [],
                    "source": "execution",
                    "title": "OptiPlex awaits physical boot",
                    "solution": "Boot Golden USB when hardware arrives",
                    "pinned_plan": "WHAT-NEXT-OPTIPLEX",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
                {
                    "id": "P-003",
                    "project": "demo-engine",
                    "component": "Homeostasis",
                    "parent_id": "",
                    "pov": "operational",
                    "return_tier": "moderate",
                    "cluster": "disk-floor",
                    "conjoins": [],
                    "source": "execution",
                    "title": "Disk check lacked floor",
                    "solution": "Enforce 15 GiB floor",
                    "status": "solved",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "Enforced 15 GiB floor",
                    "resolved_at": "2026-12-08T00:10:00Z",
                },
            ]
            tracker.save_problems("demo-engine", items, ws)

            problems_md = (proj / "PROBLEMS.md").read_text(encoding="utf-8")
            solved_md = (proj / "SOLVED_PROBLEMS.md").read_text(encoding="utf-8")

            self.assertIn("- **Ledger Version**: `v1` (", problems_md)
            self.assertIn("history tracked in `PROBLEM_HISTORY.jsonl`).", problems_md)
            self.assertIn("## Active Focus", problems_md)
            self.assertIn("## Persistence", problems_md)
            self.assertIn("**`P-001`**", problems_md)
            self.assertIn("## What Next (Pinned)", problems_md)
            self.assertIn("## What Next: OptiPlex", problems_md)
            self.assertIn("**`P-002`** [`diminishing` · `pinned -> WHAT-NEXT-OPTIPLEX · fix-ready`]", problems_md)
            self.assertNotIn("**`P-003`**", problems_md)

            self.assertIn("- **Ledger Version**: `v1` (", solved_md)
            self.assertIn("history tracked in `PROBLEM_HISTORY.jsonl`).", solved_md)
            self.assertIn("**`P-003`** [`solved` · `moderate`]", solved_md)

    def test_append_only_ledger_history_increments_only_on_change(self) -> None:
        """Route: Meta-Architecture > Problem Tracker > Ledger_Store

        Input: Repeated save_problems calls with unchanged state followed by a state mutation.
        Output: PROBLEM_HISTORY.jsonl records v1 once on initial save, skips duplicate saves, and appends v2 with exact schema keys on mutation.
        """
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp)
            proj = ws / "ledger-proj"
            proj.mkdir()
            items = [
                {
                    "id": "P-001",
                    "project": "ledger-proj",
                    "component": "Core",
                    "parent_id": "",
                    "pov": "technical",
                    "return_tier": "moderate",
                    "cluster": "c1",
                    "conjoins": [],
                    "source": "critique",
                    "title": "Initial open bug",
                    "solution": "Fix bug",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                }
            ]
            tracker.save_problems("ledger-proj", items, ws)
            tracker.save_problems("ledger-proj", items, ws)

            hist_path = proj / "PROBLEM_HISTORY.jsonl"
            rows = [json.loads(line) for line in hist_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(rows), 1)
            expected_keys = {
                "revision",
                "updated_at",
                "project",
                "active_focus_count",
                "what_next_count",
                "solved_count",
                "open_ids",
                "pinned_ids",
                "solved_ids",
            }
            self.assertEqual(set(rows[0].keys()), expected_keys)
            self.assertEqual(rows[0]["revision"], 1)
            self.assertEqual(rows[0]["active_focus_count"], 1)
            self.assertEqual(rows[0]["what_next_count"], 0)
            self.assertEqual(rows[0]["solved_count"], 0)
            self.assertEqual(rows[0]["open_ids"], ["P-001"])
            self.assertEqual(rows[0]["pinned_ids"], [])
            self.assertEqual(rows[0]["solved_ids"], [])

            items[0]["pinned_plan"] = "WHAT-NEXT-CORE"
            tracker.save_problems("ledger-proj", items, ws)
            rows2 = [json.loads(line) for line in hist_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(rows2), 2)
            self.assertEqual(rows2[0]["revision"], 1)
            self.assertEqual(rows2[1]["revision"], 2)
            self.assertEqual(rows2[1]["active_focus_count"], 0)
            self.assertEqual(rows2[1]["what_next_count"], 1)
            self.assertEqual(rows2[1]["open_ids"], [])
            self.assertEqual(rows2[1]["pinned_ids"], ["P-001"])
            self.assertIn("- **Ledger Version**: `v2` (", (proj / "PROBLEMS.md").read_text(encoding="utf-8"))
            self.assertIn("- **Ledger Version**: `v2` (", (proj / "SOLVED_PROBLEMS.md").read_text(encoding="utf-8"))

    def test_cli_problem_update_and_unpin_workflow(self) -> None:
        """Route: Meta-Architecture > Problem Tracker > Triage_And_Conjoiner

        Input: CLI invocations of problem add, problem update (component, tier, pin, title, solution), repeated no-op update, and unpin.
        Output: Ledger fields and Markdown lanes transition accurately while missing IDs exit non-zero and no-op updates preserve revision.
        """
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp)
            proj = ws / "cli-proj"
            proj.mkdir()

            rc, out, _ = self._run_cli([
                "--workspace-root", str(ws),
                "problem", "add",
                "--project", "cli-proj",
                "--component", "Supercluster",
                "--pov", "operational",
                "--tier", "extravagant",
                "--cluster", "c2-supervision",
                "--title", "Old title.",
                "--solution", "Old solution.",
            ])
            self.assertEqual(rc, 0)
            added = json.loads(out)["added"]
            self.assertEqual(added["id"], "P-001")

            rc, out, _ = self._run_cli([
                "--workspace-root", str(ws),
                "problem", "update", "P-001",
                "--project", "cli-proj",
                "--component", "Control Host",
                "--tier", "diminishing",
                "--pin", "WHAT-NEXT-CONTROL-HOST",
                "--title", "Optional C2 supervision for headless reboots",
                "--solution", "Install OpenRC service if unattended blade reboots become frequent",
            ])
            self.assertEqual(rc, 0)
            upd = json.loads(out)
            self.assertTrue(upd["changed"])
            self.assertEqual(upd["updated"]["component"], "Control Host")
            self.assertEqual(upd["updated"]["return_tier"], "diminishing")
            self.assertEqual(upd["updated"]["pinned_plan"], "WHAT-NEXT-CONTROL-HOST")
            md_pinned = (proj / "PROBLEMS.md").read_text(encoding="utf-8")
            self.assertIn("## What Next: Control Host", md_pinned)
            self.assertIn("Zero unpinned active-focus problems", md_pinned)

            # Identical update must not bump revision
            rc, out, _ = self._run_cli([
                "--workspace-root", str(ws),
                "problem", "update", "P-001",
                "--project", "cli-proj",
                "--component", "Control Host",
                "--tier", "diminishing",
                "--pin", "WHAT-NEXT-CONTROL-HOST",
            ])
            self.assertEqual(rc, 0)
            self.assertFalse(json.loads(out)["changed"])
            hist_lines = (proj / "PROBLEM_HISTORY.jsonl").read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(hist_lines), 2)

            # Unpin returns item to Active Focus
            rc, out, _ = self._run_cli([
                "--workspace-root", str(ws),
                "problem", "update", "P-001",
                "--project", "cli-proj",
                "--unpin",
            ])
            self.assertEqual(rc, 0)
            self.assertNotIn("pinned_plan", json.loads(out)["updated"])
            md_unpinned = (proj / "PROBLEMS.md").read_text(encoding="utf-8")
            self.assertIn("## Control Host", md_unpinned)
            self.assertNotIn("## What Next (Pinned)", md_unpinned)

            # Unknown ID returns 1
            rc, _, err = self._run_cli([
                "--workspace-root", str(ws),
                "problem", "update", "P-999",
                "--project", "cli-proj",
                "--unpin",
            ])
            self.assertEqual(rc, 1)
            self.assertIn("not found", err)

    def test_backward_compatibility_with_multi_branch_ledgers_and_strategic_gate(self) -> None:
        """Route: Meta-Architecture > Problem Tracker > Strategic_Noun_Adjacency_Gate

        Input: A multi-branch ledger using storage_homeostasis and parked_side branches alongside active_dev items and causal chains.
        Output: Standing and side-parked branch sections remain intact in PROBLEMS.md and overview passes Strategic vocabulary checks.
        """
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp)
            proj = ws / "MultiBranchProj"
            proj.mkdir()
            (proj / "PROBLEM_CHAINS.json").write_text(
                json.dumps([{"name": "Main Chain", "pipeline": "P-001 -> P-002"}]),
                encoding="utf-8",
            )
            items = [
                {
                    "id": "P-001",
                    "project": "MultiBranchProj",
                    "component": "Homeostasis",
                    "parent_id": "",
                    "pov": "technical",
                    "return_tier": "extravagant",
                    "cluster": "fg",
                    "conjoins": [],
                    "source": "critique",
                    "title": "Foreground item",
                    "solution": "Solve foreground",
                    "strategic_noun": "Homeostasis",
                    "strategic_state": "fault",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
                {
                    "id": "P-002",
                    "project": "MultiBranchProj",
                    "component": "Intelligence Engine",
                    "parent_id": "",
                    "pov": "operational",
                    "return_tier": "extravagant",
                    "cluster": "runway",
                    "conjoins": [],
                    "source": "execution",
                    "title": "Standing storage runway item",
                    "solution": "Monitor runway",
                    "branch": "storage_homeostasis",
                    "pinned_plan": "PLAN-008",
                    "strategic_noun": "Gap",
                    "strategic_state": "wait",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
                {
                    "id": "P-003",
                    "project": "MultiBranchProj",
                    "component": "Meta",
                    "parent_id": "",
                    "pov": "operational",
                    "return_tier": "moderate",
                    "cluster": "side",
                    "conjoins": [],
                    "source": "critique",
                    "title": "Side parked packaging item",
                    "solution": "Park on board",
                    "branch": "parked_side",
                    "pinned_plan": "PLAN-009",
                    "strategic_noun": "Desire",
                    "strategic_state": "wait",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
            ]
            tracker.save_problems("MultiBranchProj", items, ws)
            md = (proj / "PROBLEMS.md").read_text(encoding="utf-8")
            self.assertIn("## Causal Problem Chains", md)
            self.assertIn("## Active Focus", md)
            self.assertIn("## Homeostasis", md)
            self.assertIn("## Standing Branch: Storage Homeostasis (Intelligence Engine · Backgrounded)", md)
            self.assertIn("## Side-Parked & Pinned Meta/Packaging", md)

            _, open_items, _, chk = tracker.render_strategic_overview("MultiBranchProj", items, ws)
            self.assertEqual(len(open_items), 3)
            self.assertTrue(chk["pass"], msg=f"Strategic check failed: {chk}")

    def test_component_taglines_rendered_under_active_and_what_next_headings(self) -> None:
        """Route: Meta-Architecture > Problem Tracker > Active_Solved_Pinned_Renderer

        Input: A project ledger with PROBLEM_META.json defining component_order and component_taglines across Active Focus and What Next (Pinned) compartments.
        Output: PROBLEMS.md renders a single-sentence '- **Tagline**: <tagline>.' bullet directly beneath each matching '## <Component>' and '## What Next: <Component>' heading.
        """
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp)
            proj = ws / "tagline-proj"
            proj.mkdir()
            (proj / "PROBLEM_META.json").write_text(
                json.dumps(
                    {
                        "component_order": ["Active Lane", "Deferred Hardware"],
                        "component_taglines": {
                            "Active Lane": "Keep foreground execution unblocked with verified changes",
                            "Deferred Hardware": "Boot detached hardware nodes once physical units attach.",
                        },
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            items = [
                {
                    "id": "P-001",
                    "project": "tagline-proj",
                    "component": "Active Lane",
                    "parent_id": "",
                    "pov": "technical",
                    "return_tier": "moderate",
                    "cluster": "fg-task",
                    "conjoins": [],
                    "source": "critique",
                    "title": "Active task",
                    "solution": "Finish active task",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
                {
                    "id": "P-002",
                    "project": "tagline-proj",
                    "component": "Deferred Hardware",
                    "parent_id": "",
                    "pov": "operational",
                    "return_tier": "diminishing",
                    "cluster": "hw-wait",
                    "conjoins": [],
                    "source": "execution",
                    "title": "Hardware awaits attachment",
                    "solution": "Attach hardware",
                    "pinned_plan": "WHAT-NEXT-HW",
                    "status": "open",
                    "created_at": "2026-12-08T00:00:00Z",
                    "resolution": "",
                },
            ]
            tracker.save_problems("tagline-proj", items, ws)
            md = (proj / "PROBLEMS.md").read_text(encoding="utf-8")
            self.assertIn(
                "## Active Lane\n\n- **Tagline**: Keep foreground execution unblocked with verified changes.\n- **`P-001`**",
                md,
            )
            self.assertIn(
                "## What Next: Deferred Hardware\n\n- **Tagline**: Boot detached hardware nodes once physical units attach.\n- **`P-002`**",
                md,
            )


if __name__ == "__main__":
    unittest.main()
