import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "skills/overlord-9000/scripts/check.py"


class Checks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = self.root / "sample"
        self.repo.mkdir()
        self.out = self.root / "result.json"
        self.app = self.repo / "app.py"
        self.app.write_text("def twice(n): return 7 if n == 4 else n*2\n")
        self.test = self.repo / "case.py"
        self.test.write_text(
            "import sys, app\nn=int(sys.argv[1])\n"
            "assert app.twice(n)==n+n, 'lost unit'\nprint('matched', n)\n")
        self.cmd = ["--", sys.executable, "-B", "case.py", "4"]

    def check(self, *args, ok=True):
        proc = subprocess.run([sys.executable, CLI, *args], cwd=self.repo,
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0 if ok else 1, proc.stdout + proc.stderr)
        self.assertIn("PASS" if ok else "FAIL:", proc.stdout + proc.stderr)
        return proc

    def fix(self):
        self.app.write_text("def twice(n): return n+n\n")

    def test_plan(self):
        for path, valid in [("audio", True), ("video/cuts", False), ("../outside", False),
                            ("Video", False), ("*", False)]:
            self.out.write_text(json.dumps({"a": ["video"], "b": [path]}))
            self.check("plan", self.out, ok=valid)

    def test_replay(self):
        cmd = [*self.cmd[:-1], "{seed}"]
        self.check("stress", self.out, "--count", "8", *cmd, ok=False)
        self.assertEqual(json.loads(self.out.read_text())["failures"], [4])
        self.check("stress", "../again", "--replay", self.out, *cmd, ok=False)
        self.fix()
        self.check("stress", "../fixed", "--replay", self.out, *cmd)
        self.check("stress", "../empty", "--replay", "../fixed", *cmd, ok=False)

    def test_batch_budget(self):
        self.test.write_text("import time, sys\ntime.sleep(5) if sys.argv[1]=='2' else None\n")
        cmd = [*self.cmd[:-1], "{seed}"]
        self.check("stress", self.out, "--count", "4", "--budget", "1", *cmd, ok=False)
        self.assertEqual(json.loads(self.out.read_text()),
                         {"runs": 2, "failures": [], "timeouts": [2], "unstarted": [3, 4]})
        self.check("stress", "../single", "--count", "1", "--budget", "5", *cmd)
        self.assertEqual(json.loads((self.root / "single").read_text())["unstarted"], [])

    def test_replay_budget_and_timeout(self):
        self.test.write_text("import time, sys\ntime.sleep(5) if sys.argv[1]=='7' else None\n")
        cmd = [*self.cmd[:-1], "{seed}"]
        seeds = self.root / "seeds"
        seeds.write_text(json.dumps({"failures": [7, 4]}))
        self.check("stress", self.out, "--replay", seeds, "--budget", "10",
                   "--timeout", "1", *cmd, ok=False)
        self.assertEqual(json.loads(self.out.read_text()),
                         {"runs": 2, "failures": [], "timeouts": [7], "unstarted": []})
        self.check("stress", "../limited", "--replay", seeds, "--budget", "1", *cmd, ok=False)
        self.assertEqual(json.loads((self.root / "limited").read_text())["unstarted"], [4])

    def test_invalid_budget(self):
        for mode, value in [("stress", "0"), ("stress", "-1"), ("record", "10")]:
            proc = self.check(mode, self.out, "--budget", value, "--expect", "matched",
                              *self.cmd[:-1], "{seed}", ok=False)
            self.assertIn("--budget", proc.stderr)
            self.assertFalse(self.out.exists())

    def test_red_green(self):
        args = [self.out, "--test", "case.py", "--expect"]
        self.check("red", *args, "unrelated", *self.cmd, ok=False)
        self.check("red", *args, "lost unit", *self.cmd)
        self.check("green", *args, "matched", *self.cmd, ok=False)
        self.fix()
        self.check("green", *args, "matched", *self.cmd)
        self.check("green", *args, "matched", *self.cmd[:-1], "3", ok=False)
        self.test.write_text("print('matched')\n")
        self.check("green", *args, "matched", *self.cmd, ok=False)

    def test_receipt(self):
        def git(*args):
            subprocess.run(["git", *args], cwd=self.repo, check=True,
                           env=dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull))
        self.fix()
        git("init", "-q")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "sample")
        self.check("record", self.out, "--expect", "missing", *self.cmd, ok=False)
        self.check("record", self.out, "--expect", "matched 4", *self.cmd)
        self.check("verify", self.out)
        other = self.repo / "extra"
        other.write_text("new")
        self.check("verify", self.out, ok=False)
        other.unlink()
        self.check("verify", self.out)
        self.app.write_text("def twice(n): return 0\n")
        self.check("verify", self.out, ok=False)
