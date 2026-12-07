# Contributing

Run from the root with Python 3.10+:

```sh
python -m pip install .
python -m unittest discover -s tests -v
```

For a new rule, include: the packaging field it observes, a minimal baseline/candidate pair, a rationale for failure vs. review warning, and a test that asserts the exact diagnostic. Add tests for retained and intentionally changed contracts. Do not execute code from compared artifacts or allow fixtures to silently contact a package index. Use fake package names and endpoints in fixtures instead of real credentials or private metadata.

If reporting an issue, share the Python version and a minimal pair of synthetic wheels. Package URLs and entry points can be sensitive. Avoid posting private artifacts in public issues.

## Troubleshooting

If `wheelwitness` exits with code `2`:

- **`different distribution`**: The baseline and candidate wheels belong to different package names (for example, comparing a renamed package or mismatched build artifacts). Pass two wheels from the same distribution.
- **`no overlapping wheel tag`**: The two wheels do not share any Python/ABI/platform tag (for example, comparing a `win_amd64` wheel against a `manylinux` wheel, or incompatible `cp311` vs `cp312` builds). Compare wheels built for the same platform variant, and compare every release-matrix variant separately.
