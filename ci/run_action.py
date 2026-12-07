"""Run the CLI and publish its report to the GitHub Actions step summary."""
from contextlib import redirect_stderr, redirect_stdout
from html import escape
from io import StringIO
from os import environ
from pathlib import Path

from wheelwitness.cli import main as wheelwitness


def main() -> int:
    strict = environ.get("WW_STRICT", "false").lower()
    report_only = environ.get("WW_REPORT_ONLY", "false").lower()
    before, after = environ.get("WW_BASELINE"), environ.get("WW_CANDIDATE")
    output, errors = StringIO(), StringIO()
    if not before or not after:
        rc = 2
        errors.write("Both wheel paths are required.")
    elif strict not in {"true", "false"} or report_only not in {"true", "false"}:
        rc = 2
        errors.write("strict and report-only must be true or false.")
    else:
        args = ["--format", "markdown"]
        for target in environ.get("WW_PYTHON_TARGETS", "").split():
            args.append("--python=" + target)
        for path in environ.get("WW_REQUIRED_PATHS", "").split("\n"):
            if path := path.strip():
                args.append("--require-path=" + path)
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
        if report_only == "true" and rc == 1:
            summary.write("> Report-only mode: these policy findings would block an enforced release.\n\n")
        summary.write(content.rstrip() + "\n")
    with Path(environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as result:
        result.write(f"exit-code={rc}\n")
    print(f"WheelWitness exit code: {rc}. See the step summary.")
    return 0 if report_only == "true" and rc == 1 else rc


if __name__ == "__main__":
    raise SystemExit(main())
