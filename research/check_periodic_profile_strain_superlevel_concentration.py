#!/usr/bin/env python3
"""Exact-rational checks for threshold-excess enstrophy concentration."""
from fractions import Fraction as F


def excess_lower_bound(nu: F, enstrophy: F, vorticity: F, threshold: F) -> F:
    if nu <= 0 or enstrophy <= 0 or vorticity <= 0:
        raise ValueError("nu, enstrophy, and vorticity must be positive")
    return nu * enstrophy + (F(1, 4) - threshold) * vorticity


def superlevel_mass_fraction(
    nu: F, enstrophy: F, vorticity: F, threshold: F, strain_upper: F
) -> F:
    """Lower bound for enstrophy fraction on {lambda_max(S) > threshold}."""
    if strain_upper <= threshold:
        raise ValueError("strain upper bound must exceed threshold")
    numerator = excess_lower_bound(nu, enstrophy, vorticity, threshold)
    if numerator <= 0:
        raise ValueError("threshold gives no positive mass lower bound")
    return numerator / ((strain_upper - threshold) * vorticity)


def main() -> None:
    # At c=1/4, the weighted strain excess must pay at least nu*A.
    assert excess_lower_bound(F(1), F(2), F(3), F(1, 4)) == 2
    # Lowering c increases the required excess by (1/4-c)*B.
    assert excess_lower_bound(F(1), F(2), F(3), F(0)) == F(11, 4)
    # With nu*A/B=1/2 and M=5/4, at least half the enstrophy
    # must lie where lambda_max(S)>1/4.
    assert superlevel_mass_fraction(
        F(1), F(1, 2), F(1), F(1, 4), F(5, 4)
    ) == F(1, 2)
    # A bound exceeding one certifies incompatibility.
    assert superlevel_mass_fraction(
        F(1), F(2), F(1), F(1, 4), F(1, 2)
    ) == 8
    for bad in (
        (F(0), F(1), F(1), F(1, 4), F(1)),
        (F(1), F(0), F(1), F(1, 4), F(1)),
        (F(1), F(1), F(0), F(1, 4), F(1)),
        (F(1), F(1), F(1), F(1), F(1)),
        (F(1), F(1), F(1), F(1, 4), F(1, 4)),
        (F(1), F(1), F(1), F(2), F(3)),
    ):
        try:
            superlevel_mass_fraction(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("PASS: exact weighted strain-excess and superlevel enstrophy bounds")


if __name__ == "__main__":
    main()
