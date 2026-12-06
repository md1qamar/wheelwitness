# Case study: MLX shipped without its type stubs

In [MLX issue #3916](https://github.com/ml-explore/mlx/issues/3916), a downstream user reported that MLX 0.32.0's macOS ARM64 wheel shipped without its type stubs. The wheel still had `mlx/py.typed`, so consumers could not rely on the marker to tell whether the stubs were present. MLX fixed the omission in [PR #3818](https://github.com/ml-explore/mlx/pull/3818).

WheelWitness replayed three matching CPython 3.12 / macOS 15 ARM64 wheels from PyPI without installing or running them:

| Candidate against 0.31.2 | Stubs present | Default policy |
|---|---:|---|
| 0.32.0 | 0 of 8 | Block: eight `typing-stub-removed` findings |
| 0.32.1 | 8 of 8 | Pass: no missing-stub findings; dependency changes remain review warnings |

This is a historical replay of a bug already found and fixed by MLX. It is not an endorsement or evidence MLX uses WheelWitness.

## Run it yourself

Install **WheelWitness** from the repository root with `python -m pip install .`. Download these official PyPI files to one folder. You may run the comparison from Linux, Windows, or macOS; it reads the wheel archives rather than executing them.

- [MLX 0.31.2](https://files.pythonhosted.org/packages/08/e7/a851a451b1327af9fb4df3991b9ae87d066b6f6630e854af55c288b0995a/mlx-0.31.2-cp312-cp312-macosx_15_0_arm64.whl)
- [MLX 0.32.0](https://files.pythonhosted.org/packages/85/2a/5d1f1cb1b073c39c822e0c0be1e68f4ced6fd32ab15cf8bb1f448028842c/mlx-0.32.0-cp312-cp312-macosx_15_0_arm64.whl)
- [MLX 0.32.1](https://files.pythonhosted.org/packages/91/f0/b432e0c82abe8e996bda33569f9d788c752e747f240f09dd40c9662289ea/mlx-0.32.1-cp312-cp312-macosx_15_0_arm64.whl)

Run from the repository root, passing the folder containing the wheels:

```sh
python demo/replay_mlx.py /path/to/wheels
```

The script verifies the three PyPI SHA-256 digests before comparing. It verifies the expected policy outcome and prints a compact summary from the findings.

## What the release gate checks

The policy blocks a missing `.pyi` file separately from ordinary file removals. For an intentional API removal, use an exact, expiring waiver for the affected stub. The check does not verify annotation correctness and does not replace a downstream type-check or installation test. Run this alongside the [wheel release workflow](release-gate.yml).
