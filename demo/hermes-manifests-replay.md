# Packaging case: when the baseline is already missing required files

The Hermes Agent maintainers documented that their PyPI wheels were missing bundled plugin manifests ([upstream report](https://github.com/NousResearch/hermes-agent/issues/34034), [fix](https://github.com/NousResearch/hermes-agent/pull/34484)). This is an independent replay by WheelWitness, not usage by or endorsement from Hermes Agent.

## Verified archive contents

We downloaded the original wheels and checked each SHA-256 against PyPI. We read archive paths only; none of the wheels was installed, imported, or executed.

| Published wheel | Paths ending in `/plugin.yaml` |
|---|---:|
| [0.14.0](https://pypi.org/project/hermes-agent/0.14.0/#files) | 0 |
| [0.15.0](https://pypi.org/project/hermes-agent/0.15.0/#files) | 0 |
| [0.15.1](https://pypi.org/project/hermes-agent/0.15.1/#files) | 0 |
| [0.16.0](https://pypi.org/project/hermes-agent/0.16.0/#files) | 72 |

```text
67d79bd761f846a7e84b8b1be6fdf8bc38e789357cf7f4f474de165e9ce1739c  hermes_agent-0.14.0-py3-none-any.whl
9061f1364d73ab63574badf382a306d5f5bdeec6b13986b1f4341dfee8dba02d  hermes_agent-0.15.0-py3-none-any.whl
0c3485a32be45e8820b7b92a1e75cba73c0f0269557bd660101d6b4644e72496  hermes_agent-0.15.1-py3-none-any.whl
accb5a4a4827b41b3d162d2eb0b5f6db585d942ee23a3678ef21fc94d21c34a2  hermes_agent-0.16.0-py3-none-any.whl
```

## What WheelWitness did and didn't catch

Compare 0.14.0 with 0.15.0 and the report has **no manifest finding**: the files are absent from both artifacts. The comparison did flag an unrelated removed extra, so a failed gate alone would not prove it detected the manifest problem. Use the first comparison for the actual historical sequence:

```sh
wheelwitness hermes_agent-0.14.0-py3-none-any.whl hermes_agent-0.15.0-py3-none-any.whl --format json
```

Use 0.16.0 as a known-good reference to test a future recurrence. The second comparison deliberately reverses release chronology to replay the omission against the fixed contract:

```sh
wheelwitness hermes_agent-0.16.0-py3-none-any.whl hermes_agent-0.15.0-py3-none-any.whl --format json
```

It reports 72 `installed-path-removed` warnings for manifests, among other changes. Those generic path findings are review warnings by default, not hard failures. For assets required on every release, keep a direct presence assertion in CI alongside the before/after comparison. A useful next WheelWitness feature would be an opt-in list of required candidate paths, which would catch omissions even when the baseline already lacks them.
