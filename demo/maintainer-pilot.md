# Try WheelWitness on one release

Start with one matching baseline and candidate pair. Run this in a workflow after your normal build and with its permissions set to `contents: read`. The action writes a Markdown summary and returns a failing step for an unwaived compatibility break.

```yaml
- name: Check wheel release changes
  uses: miriyaladhanwinn/wheelwitness@24fff2dbce999c030e0c4d3bcd755066ff478d54 # v0.1.2
  continue-on-error: true # report-only pilot
  with:
    baseline: dist/example-1.0-py3-none-any.whl
    candidate: dist/example-1.1-py3-none-any.whl
    python-targets: "3.10 3.11 3.12"
```

This example pins the [exact commit checked by GitHub CI](https://github.com/miriyaladhanwinn/wheelwitness/actions/runs/47628858250). Review that commit before using it. Replace the example paths with two original, matching wheel filenames and set your supported Python targets. In regulated or restricted environments, review the action's dependencies too, or use the offline CLI with an independently provisioned Python environment.

**Low-risk rollout:** The example starts in report-only mode for one release. Check the job summary even when the workflow is green. If no comparison report appears, investigate setup or input errors rather than treating the release as checked. Remove `continue-on-error` once your team is ready for unwaived breaks to block releases.

- Optional `waivers`: path to a JSON file with exact findings and expiry dates.
- Optional `strict`: set to `true` if you also want warnings to fail.
- Output `exit-code`: 0 for pass, 1 for policy failure, 2 for invalid input. If the action cannot set up or install, its comparison did not run.
- The setup step installs WheelWitness itself. It does not install, extract, or execute either wheel being compared. Use runtime smoke tests as well.
- Reports include installed path names and metadata. Review access before generating a summary from a private wheel in a public workflow.

If you try it, [open an issue](https://github.com/miriyaladhanwinn/wheelwitness/issues/new) with the type of artifact change it surfaced or one warning you found distracting. Share private artifact details only if you are authorized to do so. Do not attach private wheels.

## Native report-only mode (unreleased)

On a commit containing native report-only support, remove `continue-on-error` and add
`report-only: "true"` under `with:`. The action step stays green for policy findings,
but the summary still shows what would block a release and the action's `exit-code`
output remains `1`. Invalid inputs still fail with code `2` and setup failures
still fail normally. Set `report-only: "false"` or remove it to enforce the policy.
The v0.1.2 pin above does not support this input.
