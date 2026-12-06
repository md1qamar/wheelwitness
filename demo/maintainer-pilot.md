# Try WheelWitness on one release

Run this as a separate, manually triggered CI job for the first trial. It won't change your normal build, smoke tests, or publish workflow. Use read-only permissions (`contents: read`) and give it two existing wheel files: a verified wheel from the last release and a locally built candidate for the same package and platform. Keep their original filenames.

```yaml
- name: Check wheel release changes
  id: wheel-check
  uses: miriyaladhanwinn/wheelwitness@56da531c3beba168c76db3ce589331a11db4d4be
  with:
    baseline: dist/example-1.0-py3-none-any.whl
    candidate: dist/example-1.1-py3-none-any.whl
    python-targets: "3.10 3.11 3.12"
    report-only: "true"
```

This snippet pins the [exact commit verified on GitHub CI](https://github.com/miriyaladhanwinn/wheelwitness/actions/runs/47697074320). Review it before use. Replace the paths and Python targets for your project. Use a separate pair for each platform variant you want to cover.

## Read the result

| Action output | What it means in report-only mode |
|---|---|
| `0` | The wheel pair passed the selected policy. |
| `1` | The summary contains findings that would block enforcement, but the trial step succeeds. |
| `2` | The input is invalid. The trial step fails. Fix the paths or wheel pair and rerun. |
| No output | The comparison did not complete. Check the setup logs before interpreting the result. |

Don't use `continue-on-error` on this step: it would hide setup and input failures too. Check the job summary even when the job is green. Fix unexpected changes; document deliberate ones with exact, expiring `waivers` if appropriate. When your team is ready to enforce the policy, remove `report-only` or set it to `"false"`. Use `strict: "true"` only if you also want warnings to block releases.

WheelWitness installs its own tooling, not either wheel being compared. It complements, rather than replaces, installed-wheel smoke tests. The summary can include installed paths and package metadata; don't publish a private-wheel report unless authorized.

## First trial for Hassette

Use the published pure-Python Hassette wheel as the baseline and the matching wheel from the next candidate build. Run the snippet in a separate manual job alongside, not instead of, Hassette's [installed-wheel smoke test](https://github.com/NodeJSmith/hassette/pull/3135). Set `python-targets: "3.11 3.12 3.13 3.14"` if those are still the supported versions for that release.

To check the setup before a candidate exists, use the two checksum-pinned public wheels from the [historical Hassette replay](hassette-replay.md). Expect no default-policy blockers for that historical pair and a review warning for the documented rename. The historical replay was run by WheelWitness, not by Hassette; it is not evidence of adoption.

## Share the outcome

A link to your trial run, release note, or [feedback issue](https://github.com/miriyaladhanwinn/wheelwitness/issues/new) is enough. Tell us whether you found a useful warning, hit a setup problem, or would keep the check for a second release. Please don't attach private wheels.
