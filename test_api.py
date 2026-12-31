import random

import pytest
from natsort import natsorted
from rattle_sort import natural_labels, sort_releases
from semver import Version


def test_stable_sorting():
    rng = random.Random(5)
    labels = ["a001", "a1", "a01", "abcdefgh999999999", "ABC0", "AA1", "A12"]
    labels += [
        rng.choice(("p", "Z", "item", "aA")) + f"{rng.randrange(100):03d}"
        for _ in range(2500)
    ]
    assert natural_labels(labels) == natsorted(labels)
    releases = ["0.0.0", "999999999.1.0", "2.10.1", "2.9.12", "2.9.12"]
    releases += [
        f"{rng.randrange(3)}.{rng.randrange(100)}.{rng.randrange(10)}"
        for _ in range(2000)
    ]
    assert sort_releases(releases) == sorted(releases, key=Version.parse)


@pytest.mark.parametrize("fn", [natural_labels, sort_releases])
def test_empty(fn):
    assert fn([]) == []


@pytest.mark.parametrize(
    "fn,bad",
    [
        (
            natural_labels,
            ["a", "aa0x", "11", "a1b2", "é9", "a1234567890", "Z" * 9 + "0", "x\n2", ""],
        ),
        (
            sort_releases,
            ["1.01.2", "1.2", "3.4.5.", ".2.3", "1.2.3-a", "1.2.3+b", "0.1.1234567890"],
        ),
    ],
)
def test_invalid(fn, bad):
    for item in bad:
        with pytest.raises(ValueError):
            fn([item])


def test_reject_foreign_operation():
    import struct

    import pytest
    import rattle_sort as local

    with pytest.raises(local.InvalidInput):
        local._send(bytearray(struct.pack("<III", 9999, 0, 0)))
