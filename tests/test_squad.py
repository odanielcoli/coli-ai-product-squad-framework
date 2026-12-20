import importlib.util
import json
import os
import shutil
import tempfile
from pathlib import Path
import subprocess
import sys
import unittest

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("squad", root / "scripts/squad.py")
squad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(squad)

class FrameworkTest(unittest.TestCase):
    def test_roles(self):
        for role in squad.ROLES:
            self.assertTrue((root / "agents" / (role + ".md")).is_file())
            self.assertTrue((root / ".claude/agents" / (role + ".md")).is_file())
    def test_provider_modes(self):
        self.assertEqual(squad.command("qa", "codex", False, "test")[3], "read-only")
        self.assertEqual(squad.command("engineering", "codex", True, "test")[3], "workspace-write")
        self.assertEqual(squad.command("qa", "claude", False, "test")[3], "plan")
        self.assertEqual(squad.command("engineering", "claude", True, "test")[3], "acceptEdits")
    def invoke(self, *args):
        return subprocess.run([sys.executable, str(root / "scripts/squad.py"), *args], cwd=root, capture_output=True, text=True)
    def test_dry_run(self):
        r = self.invoke("discovery", "codex", "--task", "docs/brief.md", "--issue", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("read-only", r.stdout)
    def test_non_engineering_write_rejected(self):
        self.assertNotEqual(self.invoke("qa", "claude", "--task", "docs/brief.md", "--issue", "1", "--write", "--dry-run").returncode, 0)
    def test_outside_path_rejected(self):
        self.assertNotEqual(self.invoke("qa", "codex", "--task", "../secret.md", "--issue", "1", "--dry-run").returncode, 0)

    @unittest.skipUnless(shutil.which("git") and os.name == "posix", "requires Git and POSIX shell")
    def test_mock_provider_records_real_process_exit(self):
        # Local executable fixture only; no credentials, API, model, or network used.
        for provider, exit_code in (("codex", 0), ("claude", 7)):
            with self.subTest(provider=provider), tempfile.TemporaryDirectory() as tmp:
                temp = Path(tmp)
                repo = temp / "repo"
                shutil.copytree(root, repo, ignore=shutil.ignore_patterns(".git", "__pycache__", ".squad-local"))
                def git(*args):
                    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
                git("init", "-b", "main")
                git("add", ".")
                git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-m", "fixture")
                bin_dir = temp / "bin"
                bin_dir.mkdir()
                executable = bin_dir / provider
                executable.write_text(f"#!/bin/sh\nprintf 'mock transcript\\n'\nexit {exit_code}\n")
                executable.chmod(0o700)
                env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ["PATH"])
                out = subprocess.run([sys.executable, str(repo / "scripts/squad.py"), "discovery", provider, "--task", "docs/brief.md", "--issue", "1"], cwd=repo, env=env, capture_output=True, text=True)
                self.assertEqual(out.returncode, exit_code, out.stderr)
                records = list((repo / "evidence/runs").glob("*.json"))
                self.assertEqual(len(records), 1)
                record = json.loads(records[0].read_text())
                self.assertEqual(record["provider"], provider)
                self.assertEqual(record["exit_code"], exit_code)
                self.assertEqual(record["human_validation"], "pending")
                self.assertEqual(record["process_status"], "completed" if exit_code == 0 else "failed")
                self.assertIn("mock transcript", (repo / ".squad-local" / (record["run_id"] + ".log")).read_text())

if __name__ == "__main__":
    unittest.main()
