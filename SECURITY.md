# Security Policy

## Supported versions

| Version | Supported |
| ------- | --------- |
| 0.1.x   | Yes       |

WheelWitness is an offline, read-only tool: it compares wheel metadata and
never imports, installs, extracts, or runs the wheels it checks. A finding
about a wheel's contents is not a vulnerability in WheelWitness itself, but
a defect in how WheelWitness parses or reports a wheel can be one.

## Reporting a vulnerability

Please do not open a public issue for a suspected vulnerability. Instead:

- Use GitHub's private vulnerability reporting on this repository
  (Security tab → Report a vulnerability), or
- Email miriyaladhanwinn@gmail.com with "WheelWitness security" in the
  subject line and a minimal reproducing wheel pair or input if you can
  provide one.

Include the WheelWitness version, the Python version, and the exact command
you ran. Reports are reviewed by the maintainer; there is no paid bounty
programme. If a report is confirmed, a fix and a changelog entry will be
published, and the reporter will be credited unless they prefer otherwise.
