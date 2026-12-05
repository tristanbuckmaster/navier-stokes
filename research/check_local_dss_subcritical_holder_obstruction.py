#!/usr/bin/env python3
"""Exact exponent checks for the Holder obstruction below p=6."""
from fractions import Fraction as F


def lp_exponent(p: F) -> F:
    return F(3, 1) / p - F(1, 2)


def main() -> None:
    for p in (F(4), F(9, 2), F(5), F(6), F(8), F(12)):
        exponent = lp_exponent(p)
        q = 2 * p / (p - 3)
        assert 2 / q + 3 / p == 1
        if p < 6:
            assert exponent > 0
        elif p == 6:
            assert exponent == 0
        else:
            assert exponent < 0
        print(f"p={p}, Serrin q={q}, fixed-L6 Lp exponent={exponent}")

    print("PASS: concentration defeats Lp lower bounds for 3<p<6")
    print("PASS: p=6 is the exact Holder threshold")


if __name__ == "__main__":
    main()
