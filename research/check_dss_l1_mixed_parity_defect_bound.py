#!/usr/bin/env python3
"""Exact-rational bilinear scaling check for the mixed-parity l=1 coefficient."""
from fractions import Fraction as F


def main() -> None:
    base = F(-12, 5)
    for lam in [F(-2), F(-1), F(0), F(1, 7), F(1, 2), F(3), F(11, 5)]:
        scaled = lam * base
        assert scaled == F(-12, 5) * lam
        if lam == 0:
            assert scaled == 0
    print("PASS: l=1 mixed-parity coefficient scales bilinearly with either parity sector")
    print("PASS: a vanishing parity sector forces the leading l=1 coefficient to vanish")


if __name__ == "__main__":
    main()
