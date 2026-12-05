#!/usr/bin/env python3
"""Exact-rational checks for the strain-excess moment hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(nu: F, enstrophy: F, vorticity: F,
                       delta: F, q: int) -> F:
    """Lower bound for avg integral (lambda-1/4)_+**q |Omega|**2."""
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0 or delta <= 0:
        raise ValueError("nu, A, B, and delta must be positive")
    if type(q) is not int or q < 2:
        raise ValueError("q must be an integer >= 2 for this exact test")
    return q * nu * enstrophy * delta ** (q - 1) - (
        q - 1
    ) * vorticity * delta ** q


def main() -> None:
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 2) == F(3, 16)
    assert moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4), 3) == F(1, 16)
    for q in range(2, 9):
        boundary = F(q, q - 1) * F(1) * F(1, 2) / F(1)
        assert moment_lower_bound(F(1), F(1, 2), F(1), boundary, q) == 0
        assert moment_lower_bound(F(1), F(1, 2), F(1), boundary / 2, q) > 0
        assert moment_lower_bound(F(1), F(1, 2), F(1), boundary * 2, q) < 0
    base = moment_lower_bound(F(2), F(3), F(4), F(1, 8), 4)
    scaled = moment_lower_bound(F(2), F(15), F(20), F(1, 8), 4)
    assert scaled == 5 * base
    for args in (
        (F(0), F(1), F(1), F(1, 4), 2),
        (F(1), F(0), F(1), F(1, 4), 2),
        (F(1), F(1), F(0), F(1, 4), 2),
        (F(1), F(1), F(1), F(0), 2),
        (F(1), F(1), F(1), F(1, 4), 1),
        (F(1), F(1), F(1), F(1, 4), True),
    ):
        try:
            moment_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact-rational strain-excess moment hierarchy (q=2..8)")


if __name__ == "__main__":
    main()
