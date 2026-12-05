#!/usr/bin/env python3
"""Exact-rational checks for the peak strain-eigenvalue obstruction."""
from fractions import Fraction as F


def lower_bound(nu: F, enstrophy: F, vorticity: F) -> F:
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0:
        raise ValueError("nu, averaged enstrophy, and averaged vorticity must be positive")
    return F(1, 4) + nu * enstrophy / vorticity


def main() -> None:
    cases = (
        (F(1), F(1), F(1), F(5, 4)),
        (F(1, 2), F(3), F(2), F(1)),
        (F(2), F(1, 8), F(1), F(1, 2)),
        (F(3, 7), F(7), F(3), F(5, 4)),
    )
    for nu, a, b, expected in cases:
        bound = lower_bound(nu, a, b)
        assert bound == expected
        assert bound > F(1, 4)
    for invalid in ((F(0), F(1), F(1)), (F(1), F(0), F(1)),
                    (F(1), F(1), F(0))):
        try:
            lower_bound(*invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("nonpositive input accepted")
    print("PASS: peak strain eigenvalue must exceed the 1/4 similarity threshold")


if __name__ == "__main__":
    main()
