"""Route: Meta-Architecture > Compliance > Policy_And_Scaffold_Suite
Input: Meta-Architecture repository maps, bad strategic report sample, and new workspace name.
Output: Zero compliance errors, blocked slop report, and read-only 0444 scaffolded workspace.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
AUDIT_SCRIPT = ROOT / "scripts" / "audit_engine_compliance.py"
SCAFFOLD_SCRIPT = ROOT / "scripts" / "scaffold_new_collection.py"


class TestMetaArchitecture(unittest.TestCase):
    def test_repo_passes_compliance_and_slop_check(self) -> None:
        """Route: Meta-Architecture > Compliance > Blueprint_Linter
        Input: Meta-Architecture repository root with compartment maps, POLICY_ARCHITECTURE.txt, and route tests.
        Output: Exit code 0 with zero width, sentence, slop, bleed, or route-test violations.
        """
        # Input: Meta-Architecture repository root and strict route-test + compartment flags
        cmd = [
            sys.executable,
            str(AUDIT_SCRIPT),
            "--repo",
            str(ROOT),
            "--require-compartment-arch",
            "--require-route-tests",
        ]
        # Action: Run compliance checker
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        # Output: Zero errors
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_slop_word_in_strategic_report_is_blocked(self) -> None:
        """Route: Meta-Architecture > Compliance > Word_Budget_Gate
        Input: Strategic report markdown containing forbidden slop word 'orthogonal'.
        Output: Non-zero exit code naming the blocked slop word 'orthogonal'.
        """
        with tempfile.TemporaryDirectory() as td:
            # Input: Temporary strategic report with a banned slop word
            bad = pathlib.Path(td) / "bad_strategic.md"
            bad.write_text(
                "# Strategic\n## Problems\nOrthogonal state failed.\n## Solutions\nFixed state.\n## What Next\nRun tests.\n",
                encoding="utf-8",
            )
            # Action: Run compliance checker against the bad report
            proc = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), "--repo", str(ROOT), "--strategic-report", str(bad)],
                capture_output=True,
                text=True,
                check=False,
            )
            # Output: Blocked with non-zero exit code
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("orthogonal", (proc.stdout + proc.stderr).lower())

    def test_scaffold_new_collection_creates_readonly_policy_and_passes_audit(self) -> None:
        """Route: Meta-Architecture > Compliance > Workspace_Scaffolder
        Input: New collection name 'Stamp Vault' and temporary output directory.
        Output: Read-only 0444 mission_policy.json with rungs + strategic_only mail and exit code 0 audit.
        """
        with tempfile.TemporaryDirectory() as td:
            # Input: Target workspace folder for Stamp Vault
            out = pathlib.Path(td) / "Stamp_Vault"
            # Action: Scaffold barebones workspace
            proc = subprocess.run(
                [sys.executable, str(SCAFFOLD_SCRIPT), "--name", "Stamp Vault", "--out", str(out)],
                capture_output=True,
                text=True,
                check=False,
            )
            # Output: Valid 0444 policy file with rungs + strategic_only mode and clean audit
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            pol = out / "subjects" / "stamp_vault" / "mission_policy.json"
            self.assertTrue(pol.exists())
            self.assertEqual(pol.stat().st_mode & 0o777, 0o444)
            pol_data = json.loads(pol.read_text(encoding="utf-8"))
            self.assertTrue(pol_data.get("require_catalog_tie"))
            self.assertEqual(pol_data.get("email_report_mode"), "strategic_only")
            self.assertEqual(len(pol_data.get("rungs") or []), 1)
            aud = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), "--repo", str(out)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(aud.returncode, 0, msg=aud.stdout + aud.stderr)


if __name__ == "__main__":
    unittest.main()
