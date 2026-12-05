#!/usr/bin/env python3
"""Exact-rational tests for the sharp first-moment tail inequality."""
from fractions import Fraction as F


def tail_lower_bound(kappa: F, c: F, M: F) -> F:
    if M < kappa:
        raise ValueError("support cap M is incompatible with mean lower bound kappa")
    if c >= kappa:
        raise ValueError("threshold must be strictly below kappa")
    if M <= c:
        raise ValueError("support cap must exceed threshold")
    return (kappa - c) / (M - c)


def two_point_extremizer(kappa: F, c: F, M: F):
    p = tail_lower_bound(kappa, c, M)
    mean = (1 - p) * c + p * M
    tail = p  # the atom at M is strictly above c
    return p, mean, tail


def main():
    # A/B and nu chosen so kappa=3/4; M=5/4, c=1/4.
    kappa, c, M = F(3, 4), F(1, 4), F(5, 4)
    p = tail_lower_bound(kappa, c, M)
    assert p == F(1, 2)
    p_star, mean_star, tail_star = two_point_extremizer(kappa, c, M)
    assert p_star == F(1, 2)
    assert mean_star == kappa
    assert tail_star == p_star

    # A nontrivial second example verifies exact sharpness at arbitrary rationals.
    kappa, c, M = F(7, 6), F(1, 3), F(5, 3)
    p, mean, tail = two_point_extremizer(kappa, c, M)
    assert p == F(5, 8)
    assert mean == kappa
    assert tail == p

    for args in (
        (F(2), F(1), F(3, 2)),  # impossible cap
        (F(1), F(1), F(2)),     # threshold at kappa
        (F(1), F(0), F(0)),     # no interval
    ):
        try:
            tail_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("incompatible moment/support data accepted")

    print("PASS: sharp first-moment tail inequality and exact two-point extremizers")


if __name__ == "__main__":
    main()
