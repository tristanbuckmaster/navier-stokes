#!/usr/bin/env python3
"""Exact-rational checks for the pointwise cutoff and peak-threshold algebra.

This checks power counting and one-variable minimization only. It does not
verify a Navier-Stokes profile, the analytic Sobolev constant, or a blow-up.
"""
from fractions import Fraction as F


def annulus_power(*factor_powers: int) -> F:
    """Power of R for a product integrated on a 3D annulus."""
    return sum((F(p) for p in factor_powers), F(0)) + 3


def radial_tail_power(pointwise_decay: int) -> F:
    """Power in the tail integral of O(r^-m) over R^3."""
    return F(3 - pointwise_decay)


def check_cutoff_orders() -> None:
    # G_R-G and the time-pairing tail are O(R^-1):
    assert radial_tail_power(4) == -1
    # The viscous and cubic-gradient tails are O(R^-3):
    assert radial_tail_power(6) == -3

    errors = {
        "time derivative cutoff": (-1, -1, -2),
        "dilation gradient cutoff": (-1, -1, -2),
        "dilation divergence cutoff": (0, -4),
        "amplitude cutoff": (-1, -1, -2),
        "nonlinear cutoff": (-1, -1, -2, -2),
        "nonlinear divergence": (-1, -1, -4),
        "pressure cutoff": (-2, -1, -3),
    }
    for name, factors in errors.items():
        power = annulus_power(*factors)
        assert power < 0, (name, power)


def check_peak_minimizer() -> None:
    # With z = r^2, minimize g(z)=(nu*z+1/4)*z^(-3/4).
    for nu in (F(1, 4), F(2, 3), F(1), F(3, 2), F(7, 4)):
        z_star = F(3, 4) / nu
        assert nu * z_star / 4 - F(3, 16) == 0
        assert nu * (z_star / 2) / 4 - F(3, 16) < 0
        assert nu * (2 * z_star) / 4 - F(3, 16) > 0
        assert nu * z_star + F(1, 4) == 1

        # Exact AM-GM form of g(z)^4 >= (4*nu/3)^3.
        # x=(4*nu/3)*z; equality occurs at x=1.
        for scale in (F(1, 16), F(1, 4), F(1, 2), F(1), F(2), F(4), F(16)):
            x = scale
            assert (3 * x + 1) ** 4 >= 256 * x ** 3

    # Replacing the generic cubic constant 1 by the sharp 1/sqrt(6)
    # multiplies the peak-amplitude lower bound by sqrt(6).
    assert F(1, 1) / F(1, 6) == 6


def main() -> None:
    check_cutoff_orders()
    check_peak_minimizer()
    print("PASS: pointwise enstrophy cutoff powers and sharp peak-threshold algebra")


if __name__ == "__main__":
    main()
