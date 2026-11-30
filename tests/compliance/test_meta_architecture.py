"""Unit tests for Meta-Architecture compliance checker and barebones scaffolder."""
from __future__ import annotations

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
        proc = subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), "--repo", str(ROOT), "--require-compartment-arch"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)

    def test_slop_word_in_strategic_report_is_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad = pathlib.Path(td) / "bad_strategic.md"
            bad.write_text(
                "# Strategic\n## Problems\nOrthogonal state failed.\n## Solutions\nFixed state.\n## What Next\nRun tests.\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), "--repo", str(ROOT), "--strategic-report", str(bad)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("orthogonal", (proc.stdout + proc.stderr).lower())

    def test_scaffold_new_collection_creates_readonly_policy_and_passes_audit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "Stamp_Vault"
            proc = subprocess.run(
                [sys.executable, str(SCAFFOLD_SCRIPT), "--name", "Stamp Vault", "--out", str(out)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
            pol = out / "subjects" / "stamp_vault" / "mission_policy.json"
            self.assertTrue(pol.exists())
            self.assertEqual(pol.stat().st_mode & 0o777, 0o444)
            aud = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), "--repo", str(out)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(aud.returncode, 0, msg=aud.stdout + aud.stderr)


if __name__ == "__main__":
    unittest.main()
