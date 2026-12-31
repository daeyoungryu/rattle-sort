# rattle-sort

Sort numbered labels or numeric release triples. Both functions return a new list and preserve the input order of items with equal sort keys.

```python
from rattle_sort import natural_labels, sort_releases

labels = ["file12", "file02", "file2", "file1"]
assert natural_labels(labels) == ["file1", "file02", "file2", "file12"]
assert sort_releases(["2.10.0", "2.9.1"]) == ["2.9.1", "2.10.0"]
```

Labels require 1–8 ASCII letters followed by 1–9 decimal digits. Prefixes are case-sensitive and suffixes may contain leading zeroes. Releases require exactly three numeric components in `X.Y.Z` form, each with 1–9 digits and no leading zeroes except for zero itself. Prerelease and build tags are unsupported. Pass a list or tuple of up to 500,000 strings within the 16 MiB request limit.

## Install

Use Python 3.10 or newer on Linux x86-64 with AVX2. For a source build, install the [pinned rattleup toolchain](https://github.com/mikamika06/rattleup/releases/tag/rattle-3237c1496) and put its `bin` directory on PATH. The expected SHA-256 of `rattle-x86_64-linux.tar.zst` is `71fce15c5c67b74e81a5236d9e5d1a3018adb6ad7244cd82bafa6cd810b3d78f`. Use the compiler and standard library from this same unofficial distribution.

From this directory in a virtual environment, run

```sh
python -m pip install .
```

The wheel contains a dedicated worker and its notices. It requires neither the compiler nor any other Python package at runtime. Use batches of trusted local data. Each call that reaches the worker starts a fresh process. Small inputs can be faster in Python.

## Test

The test extra installs reference implementations. Use CPython 3.12 for these tests. Some reference libraries require a newer version than the runtime minimum.

```sh
python -m pip install '.[test]'
python -I -m pytest --import-mode=importlib -q test_api.py
```

This worker uses the Rust dialect of Rattle. There are no function-level proof claims for this algorithm. Differential and boundary tests cover its behaviour. The build runs `rattle-run --proved --release`. A successful build does not establish end-to-end correctness.

This standalone distribution derives from [rattle-seqmetrics](https://github.com/daeyoungryu/rattle-seqmetrics/tree/d42950976fb83b676985e085d0d16c4b4dd2bd37). It has its own source, distribution name and executable. The project source is MIT licensed. Bundled runtime components retain their own notices.

## Runtime attribution

Rattle  
Copyright 2026 Anthropic PBC

This product includes software developed at Anthropic PBC.
