#!/usr/bin/env python3
"""Exact scaling check: bounded H1 does not imply a subcritical Lp floor."""
from fractions import Fraction as F


def main() -> None:
    l6 = F(-1, 2) + F(3, 6)
    l2 = F(-1, 2) + F(3, 2)
    grad_l2 = F(-1, 2) + F(3, 2) - 1
    assert l6 == 0
    assert l2 == 1
    assert grad_l2 == 0

    for p in (F(4), F(9, 2), F(5)):
        lp = F(-1, 2) + F(3, 1) / p
        assert lp > 0
        print(f"p={p}: Lp exponent={lp} > 0, so norm tends to zero")

    print("PASS: L6 and grad-L2 fixed, L2 vanishes, and 3<p<6 Lp vanishes")


if __name__ == "__main__":
    main()
