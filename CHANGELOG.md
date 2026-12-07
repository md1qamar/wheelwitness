# Changelog

## Unreleased

- Add opt-in required candidate file checks to the CLI and GitHub Action, including files missing from both releases.

- Add native report-only mode to the GitHub Action: keep policy findings visible without blocking the workflow, but still fail on invalid inputs. Enforcement remains the default.

## 0.1.2

- Add a reusable GitHub Actions release check and a one-release pilot guide.
- Verify pass, fail, and invalid-input outcomes and the rendered action summary.

## 0.1.1

- Group matching generated JS/CSS filename rotations into one warning per assets directory instead of one warning per file.
- Preserve separate unmatched removals and all hard policy findings. Restore per-path detail with `--show-asset-paths`.
- Document the before/after replay on original published Hassette wheels.

## 0.1.0

- Compare wheel tags, sampled Python support, CLI/plugin entries, extras, typing markers and stubs, dependencies, and installed paths.
- Provide CI-oriented text, JSON v1, and Markdown output, direct-reference URL redaction, and exact-match expiring waivers.
- Validate filenames and internal metadata before comparison; no archive extraction or code import.
- Ship a reproducible before/after demo, CI example, offline test fixtures, and a checksum-pinned MLX replay.
