"""The composite action uses this same runner wrapper on GitHub."""
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
import unittest

from demo.make_wheels import make_wheel

WRAPPER = Path(__file__).resolve().parents[1] / "ci" / "run_action.py"


class ActionBridgeTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(prefix="wheel path ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.before = make_wheel(self.root, "1.0")
        self.output = self.root / "action output.txt"
        self.summary = self.root / "step summary.md"

    def invoke(self, candidate, expected, strict="false"):
        env = {
            **os.environ,
            "WW_BASELINE": str(self.before), "WW_CANDIDATE": str(candidate),
            "WW_PYTHON_TARGETS": "3.10 3.11", "WW_STRICT": strict, "WW_WAIVERS": "",
            "GITHUB_OUTPUT": str(self.output), "GITHUB_STEP_SUMMARY": str(self.summary),
        }
        done = run([sys.executable, str(WRAPPER)], env=env, capture_output=True, text=True, timeout=10)
        self.assertEqual(expected, done.returncode, done.stderr + done.stdout)
        self.assertEqual(f"exit-code={expected}\n", self.output.read_text(encoding="utf-8"))
        return self.summary.read_text(encoding="utf-8")

    def test_healthy_wheel_passes_and_writes_summary(self):
        self.assertIn("Gate: PASS", self.invoke(make_wheel(self.root, "1.1"), 0))

    def test_breaks_fail_and_names_are_reported(self):
        self.assertIn("entry-point-removed", self.invoke(make_wheel(self.root, "1.1", entries=""), 1))

    def test_strict_publishes_a_warning_and_fails(self):
        self.assertIn("requirement-added",
                      self.invoke(make_wheel(self.root, "1.1", requirements=("pytest>=8",)), 1, strict="true"))

    def test_invalid_input_is_distinct_from_policy_failure(self):
        self.assertIn("invalid input", self.invoke(self.root / "missing-1.1-py3-none-any.whl", 2))
