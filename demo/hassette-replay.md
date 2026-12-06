# Case study: keep the release review readable

Hassette's [0.69.0 release notes](https://github.com/NodeJSmith/hassette/releases/tag/v0.69.0) document the intentional move from `hassette.cache` to `hassette.store`. Its [installed-wheel smoke test](https://github.com/NodeJSmith/hassette/pull/3135) checks runtime behavior. This replay asks a different question: what did the candidate wheel remove relative to its predecessor?

On the published 0.68.0 and 0.69.0 wheels:

| Report mode | Warnings | Blocking findings |
|---|---:|---:|
| Per-path detail | 88 | 0 |
| Grouped by default | 12 | 0 |

Seventy-seven hashed frontend filenames have a one-to-one replacement with the same directory, logical name, and extension. They are shown as one review warning. All six removed `hassette/cache/` files still appear separately, as do other unmatched removals and the changed dependency pins. Strict mode still blocks on the warnings, and `--show-asset-paths` shows every removed name. Matching filenames is not proof of equivalent content or correct runtime links.

This is our replay of public releases, not a claim of endorsement or adoption by Hassette.

## Reproduce

Download the two `py3-none-any` wheels from [PyPI 0.68.0](https://pypi.org/project/hassette/0.68.0/#files) and [PyPI 0.69.0](https://pypi.org/project/hassette/0.69.0/#files). Verify the files before comparing:

```text
1512dc1e0e83ea91dedb8b5dab4df5a0644853df02dd7034bdfe9555cbf70a77  hassette-0.68.0-py3-none-any.whl
4e0171f8b24b56d391318c27dc5370f186b4aef4ad06111944346cc6b9937ff1  hassette-0.69.0-py3-none-any.whl
```

```sh
wheelwitness hassette-0.68.0-py3-none-any.whl hassette-0.69.0-py3-none-any.whl --python 3.11 --python 3.12 --python 3.13 --python 3.14 --format json
```

Add `--show-asset-paths` to reproduce the 88-warning detailed report. WheelWitness only reads the two archives.
