# Try WheelWitness on one release

Start with one matching baseline and candidate pair. Run this in a workflow after your normal build and with its permissions set to `contents: read`. The action writes a Markdown summary and returns a failing step for an unwaived compatibility break.

```yaml
- name: Check wheel release changes
  uses: miriyaladhanwinn/wheelwitness@<reviewed-full-commit-sha>
  with:
    baseline: dist/example-1.0-py3-none-any.whl
    candidate: dist/example-1.1-py3-none-any.whl
    python-targets: "3.10 3.11 3.12"
```

Replace the placeholder with the full SHA of a reviewed commit from [the release history](https://github.com/miriyaladhanwinn/wheelwitness/commits/main/). Use two original, matching wheel filenames. In regulated or restricted environments, review the action's dependencies too, or use the offline CLI with an independently provisioned Python environment.

**Low-risk rollout:** Set `continue-on-error: true` on the step for one release. Review the step summary with the same people who review release notes. Remove that setting if the report is useful and you want unwaived breaks to block releases.

- Optional `waivers`: path to a JSON file with exact findings and expiry dates.
- Optional `strict`: set to `true` if you also want warnings to fail.
- Output `exit-code`: 0 for pass, 1 for policy failure, 2 for invalid input. If the action cannot set up or install, its comparison did not run.
- The setup step installs WheelWitness itself. It does not install, extract, or execute either wheel being compared. Use runtime smoke tests as well.
- Reports include installed path names and metadata. Review access before generating a summary from a private wheel in a public workflow.

If you try it, [open an issue](https://github.com/miriyaladhanwinn/wheelwitness/issues/new) with the type of artifact change it surfaced or one warning you found distracting. Share private artifact details only if you are authorized to do so. Do not attach private wheels.
