#!/usr/bin/env python3
"""Exact-rational checks for the full integrated strain-excess moment hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(nu: F, enstrophy: F, vorticity: F, delta: F, k: int) -> F:
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0 or delta <= 0:
        raise ValueError("nu, A, B, and delta must be positive")
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")
    return (k + 1) * nu * enstrophy * delta**k - k * vorticity * delta**(k + 1)


def main() -> None:
    # k=1 agrees with the previously checked second-moment formula.
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 1) == F(3, 16)
    # k=2 gives a positive cubic-moment lower bound.
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 2) == F(1, 16)
    # k=3 gives the fourth-moment lower bound from the same threshold family.
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 3) == F(5, 256)
    # For k=2 the positivity threshold is delta < 3/4.
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(3, 4), 2) == 0
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1), 2) == F(-1, 2)
    for args in (
        (F(0), F(1), F(1), F(1, 4), 1),
        (F(1), F(0), F(1), F(1, 4), 1),
        (F(1), F(1), F(0), F(1, 4), 1),
        (F(1), F(1), F(1), F(0), 1),
        (F(1), F(1), F(1), F(1), 0),
        (F(1), F(1), F(1), F(1), True),
    ):
        try:
            moment_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact strain-excess moment hierarchy for k=1,2,3")


if __name__ == "__main__":
    main()
