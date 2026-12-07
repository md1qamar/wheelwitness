"""CLI and reports for WheelWitness."""
from __future__ import annotations

import argparse
import html
import json
import sys
from dataclasses import asdict
from datetime import date, datetime, timezone
from pathlib import Path

from . import __version__
from .compare import DEFAULT_PYTHON, apply_waivers, compare, load_waivers, parse_python
from .reader import read_wheel

SCHEMA_VERSION = 1


def _visible(value: str) -> str:
    return "".join(c if c.isprintable() else f"\\u{ord(c):04x}" for c in value)


def _markdown(value: str) -> str:
    escaped = html.escape(_visible(value), quote=False)
    return escaped.translate(str.maketrans({c: f"&#{ord(c)};" for c in ("|[]`*_" + chr(92))}))


def _output(report: dict, style: str) -> str:
    if style == "json":
        return json.dumps(report, ensure_ascii=True, indent=2, sort_keys=True)
    if "error" in report:
        return f"WheelWitness: {_visible(report['error'])}"
    title = f"{report['distribution']} {report['baseline']} → {report['candidate']}"
    outcome = f"Gate: {report['gate'].upper()} · Targets: {', '.join(report['python_targets'])}"
    if style == "markdown":
        lines = [f"## WheelWitness: {_markdown(title)}", "", _markdown(outcome), ""]
        if report["findings"]:
            lines += ["| Result | Rule | Subject | Detail |", "|---|---|---|---|"]
            for f in report["findings"]:
                status = "waived" if f["waiver"] else f["severity"]
                detail = f["detail"] + (f" (waived: {f['waiver']})" if f["waiver"] else "")
                lines.append("| " + " | ".join(map(_markdown, [status, f["rule"], f["subject"], detail])) + " |")
        else:
            lines.append("No monitored release-contract changes.")
        return "\n".join(lines)
    lines = [_visible(title), _visible(outcome)]
    for f in report["findings"]:
        status = "WAIVED" if f["waiver"] else f["severity"].upper()
        suffix = f" [waived: {f['waiver']}]" if f["waiver"] else ""
        lines.append(_visible(f"{status} {f['rule']} {f['subject']}: {f['detail']}{suffix}"))
    if not report["findings"]:
        lines.append("No monitored release-contract changes.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--version", action="version", version=__version__)
    arg.add_argument("baseline", type=Path, help="previous .whl artifact")
    arg.add_argument("candidate", type=Path, help="proposed .whl artifact")
    arg.add_argument("--python", action="append", help="supported target, repeatable; default: 3.8.0 through 3.15.0")
    arg.add_argument("--waivers", type=Path, help="optional exact-match JSON policy")
    arg.add_argument("--as-of", type=date.fromisoformat, help="evaluate waiver expiry on this date; default: current UTC")
    arg.add_argument("--format", choices=("text", "json", "markdown"), default="text")
    arg.add_argument("--strict", action="store_true", help="fail on unauthorised warnings as well as hard breaks")
    arg.add_argument("--show-asset-paths", action="store_true",
                     help="show individual removed asset paths instead of grouping matched filename rotations")
    arg.add_argument("--require-path", action="append", default=[],
                     help="require an exact installed file path in the candidate; repeatable")
    arg.add_argument("--quiet", action="store_true",
                     help="print only a one-line pass summary, or blocking findings plus summary on failure")
    opts = arg.parse_args(argv)
    try:
        targets = tuple(dict.fromkeys(parse_python(t) for t in opts.python)) if opts.python else DEFAULT_PYTHON
        baseline = read_wheel(opts.baseline)
        candidate = read_wheel(opts.candidate)
        findings = compare(baseline, candidate, targets, group_assets=not opts.show_asset_paths,
                           required_paths=tuple(opts.require_path))
        if opts.waivers:
            findings = apply_waivers(findings, load_waivers(opts.waivers), opts.as_of or datetime.now(timezone.utc).date())
        fail = any(not item.waiver and (opts.strict or item.severity == "fail") for item in findings)
        report = {
            "schema_version": SCHEMA_VERSION, "distribution": candidate.name,
            "baseline": baseline.version, "candidate": candidate.version, "gate": "fail" if fail else "pass",
            "python_targets": list(targets), "findings": [asdict(item) for item in findings],
        }
        if opts.quiet:
            summary = f"{report['distribution']} {report['baseline']} → {report['candidate']}: {report['gate'].upper()}"
            if not fail:
                print(_visible(summary))
            else:
                blocking = [f for f in report["findings"] if not f["waiver"] and (opts.strict or f["severity"] == "fail")]
                for f in blocking:
                    print(_visible(f"{f['severity'].upper()} {f['rule']} {f['subject']}: {f['detail']}"))
                print(_visible(f"{summary} ({len(blocking)} blocking)"))
        else:
            print(_output(report, opts.format))
        return int(fail)
    except ValueError as error:
        report = {"schema_version": SCHEMA_VERSION, "gate": "error", "error": str(error)}
        print(_output(report, opts.format), file=sys.stdout if opts.format == "json" else sys.stderr)
        return 2
