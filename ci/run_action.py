"""Run the CLI and publish its report to the GitHub Actions step summary."""
from contextlib import redirect_stderr, redirect_stdout
from html import escape
from io import StringIO
from os import environ
from pathlib import Path

from wheelwitness.cli import main as wheelwitness


def main() -> int:
    strict = environ.get("WW_STRICT", "false").lower()
    before, after = environ.get("WW_BASELINE"), environ.get("WW_CANDIDATE")
    output, errors = StringIO(), StringIO()
    if not before or not after or strict not in {"true", "false"}:
        rc = 2
        errors.write("Both wheel paths are required; strict must be true or false.")
    else:
        args = ["--format", "markdown"]
        for target in environ.get("WW_PYTHON_TARGETS", "").split():
            args.append("--python=" + target)
        if waivers := environ.get("WW_WAIVERS"):
            args.append("--waivers=" + waivers)
        if strict == "true":
            args.append("--strict")
        with redirect_stdout(output), redirect_stderr(errors):
            rc = wheelwitness([*args, "--", before, after])
    content = output.getvalue()
    if rc == 2:
        detail = " ".join(errors.getvalue().splitlines())
        content = "### WheelWitness: invalid input\n\n" + escape(detail, quote=False)
    with Path(environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as summary:
        summary.write(content.rstrip() + "\n")
    with Path(environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as result:
        result.write(f"exit-code={rc}\n")
    print(f"WheelWitness exit code: {rc}. See the step summary.")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
