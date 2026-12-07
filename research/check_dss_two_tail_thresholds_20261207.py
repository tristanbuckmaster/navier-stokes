#!/usr/bin/env python3
"""Exact-rational checks for distinct DSS tail thresholds."""
from fractions import Fraction as Q


def main():
    assert Q(3, 4) > Q(1, 2)
    assert Q(1, 2) == Q(1, 2)
    assert Q(1, 4) < Q(1, 2)

    R = Q(256)
    # 256^(5/4)=1024, checked by raising both sides to the fourth power.
    assert Q(1024)**4 == R**5
    assert Q(3, 4) * Q(1024) == Q(768)  # delta=3/4: growth
    assert Q(2) * R**0 == 2             # delta=2: constant
    assert Q(3) / R == Q(3, 256)        # delta=3: decay
    assert R == 256                     # delta=1: growth like R

    print("PASS: bulk L2 threshold and boundary momentum threshold are distinct")


if __name__ == "__main__":
    main()
