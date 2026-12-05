#!/usr/bin/env python3
"""Exact-rational regression checks for the strain-excess moment hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(p: int, nu: F, enstrophy: F, vorticity: F, delta: F) -> F:
    """Cutoff-integrated lower bound for avg integral X**p |Omega|**2."""
    if not isinstance(p, int) or p <= 1:
        raise ValueError("p must be an integer greater than one")
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0 or delta <= 0:
        raise ValueError("nu, A, B, and delta must be positive")
    return p * nu * enstrophy * delta ** (p - 1) - (p - 1) * vorticity * delta**p


def main() -> None:
    # p=2 recovers the previously recorded second-moment inequality.
    assert moment_lower_bound(2, F(1), F(1, 2), F(1), F(1, 4)) == F(3, 16)
    # p=3 gives 3 nu A delta^2 - 2 B delta^3.
    assert moment_lower_bound(3, F(1), F(1, 2), F(1), F(1, 4)) == F(1, 16)
    # At delta=nu*A/B, the hierarchy agrees with Jensen for p=2,3,4,7.
    for p in (2, 3, 4, 7):
        nu, A, B = F(2, 3), F(5, 2), F(7, 4)
        delta = nu * A / B
        jensen = B * delta**p
        assert moment_lower_bound(p, nu, A, B, delta) == jensen
    # The normalized cutoff bound is never greater than Jensen's bound.
    for p in (2, 3, 5, 8):
        for r in (F(1, 4), F(1, 2), F(1), F(3, 2), F(2), F(4)):
            normalized = p * r ** (p - 1) - (p - 1) * r**p
            assert normalized <= 1
        assert p * F(1) ** (p - 1) - (p - 1) * F(1) ** p == 1
    # Positivity boundary is delta = p/(p-1) * nu*A/B.
    for p in (2, 3, 5):
        nu, A, B = F(1), F(1, 2), F(1)
        boundary = F(p, p - 1) * nu * A / B
        assert moment_lower_bound(p, nu, A, B, boundary) == 0
        assert moment_lower_bound(p, nu, A, B, boundary / 2) > 0
        assert moment_lower_bound(p, nu, A, B, boundary * 2) < 0
    for args in (
        (1, F(1), F(1), F(1), F(1)),
        (2, F(0), F(1), F(1), F(1)),
        (2, F(1), F(0), F(1), F(1)),
        (2, F(1), F(1), F(0), F(1)),
        (2, F(1), F(1), F(1), F(0)),
    ):
        try:
            moment_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact-rational moment hierarchy and Jensen redundancy")


if __name__ == "__main__":
    main()
