#!/usr/bin/env python3
"""Exact-rational checks for distinct DSS tail thresholds."""
from fractions import Fraction as Q


def main():
    assert Q(3, 4) > Q(1, 2)
    assert Q(1, 2) == Q(1, 2)
    assert Q(1, 4) < Q(1, 2)

    R = Q(4)
    assert Q(3, 4) * R ** (2 - Q(3, 4)) > 1
    assert Q(2) * R ** (2 - Q(2)) == 2
    assert Q(3) * R ** (2 - Q(3)) == Q(3, 4)

    delta = Q(1)
    assert delta > Q(1, 2)
    assert delta * R ** (2 - delta) == 4
    print("PASS: bulk L2 threshold and boundary momentum threshold are distinct")


if __name__ == "__main__":
    main()
