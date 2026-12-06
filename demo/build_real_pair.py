"""Build an actual setuptools distribution twice, with a deliberate CLI regression."""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

MANIFEST = """[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "wheelwitness-fixture"
version = "{version}"
requires-python = "{python}"
{script}

[tool.setuptools]
py-modules = ["witness_fixture"]
"""


def build_pair(destination: Path) -> None:
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    for version, python, script in (
        ("1.0", ">=3.10", '[project.scripts]\nwitness-fixture = "witness_fixture:main"'),
        ("1.1", ">=3.11", ''),
    ):
        with tempfile.TemporaryDirectory() as scratch:
            fixture = Path(scratch)
            (fixture / "pyproject.toml").write_text(
                MANIFEST.format(version=version, python=python, script=script), encoding="utf-8"
            )
            (fixture / "witness_fixture.py").write_text(
                'def main():\n    print("WheelWitness build fixture")\n', encoding="utf-8"
            )
            subprocess.run(
                [sys.executable, "-m", "pip", "wheel", "--no-deps", "--no-build-isolation",
                 "--no-index", ".", "-w", str(destination)], cwd=fixture, check=True
            )


if __name__ == "__main__":
    build_pair(Path(sys.argv[1] if len(sys.argv) > 1 else "demo-out"))
