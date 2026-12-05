#!/usr/bin/env python3
"""Exact-rational checks for the integrated strain-excess second moment."""
from fractions import Fraction as F


def second_moment_lower_bound(nu: F, enstrophy: F, vorticity: F, delta: F) -> F:
    """Lower bound for average integral (lambda-1/4)_+^2 |Omega|^2."""
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0 or delta <= 0:
        raise ValueError("nu, A, B, and delta must be positive")
    return 2 * nu * enstrophy * delta - vorticity * delta**2


def main() -> None:
    # nu*A/B = 1/2 and delta = 1/4 gives normalized lower bound 3/16.
    assert second_moment_lower_bound(F(1), F(1, 2), F(1), F(1, 4)) == F(3, 16)
    # The bound is positive exactly for 0 < delta < 2 nu*A/B.
    assert second_moment_lower_bound(F(1), F(1, 2), F(1), F(1)) == 0
    assert second_moment_lower_bound(F(1), F(1, 2), F(1), F(3, 2)) == F(-3, 4)
    # Scaling A and B together preserves the normalized estimate.
    lhs = second_moment_lower_bound(F(2), F(3), F(4), F(1, 4))
    assert lhs / F(4) == F(11, 16)
    for args in (
        (F(0), F(1), F(1), F(1, 4)),
        (F(1), F(0), F(1), F(1, 4)),
        (F(1), F(1), F(0), F(1, 4)),
        (F(1), F(1), F(1), F(0)),
    ):
        try:
            second_moment_lower_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact integrated strain-excess second-moment bound")


if __name__ == "__main__":
    main()
