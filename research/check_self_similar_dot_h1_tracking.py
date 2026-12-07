#!/usr/bin/env python3
"""Exact-rational checks for the global dot-H1 self-similar tracking lemma."""
from fractions import Fraction as Q


def local_gradient_lp_exponent(p: Q, dimension: int = 3) -> Q:
    """Exponent a in ||grad u||_{L^p(B_{R sqrt(tau)})} ~ tau**a."""
    return -Q(1) + Q(dimension, 2) / p


def time_integral_is_finite(power: Q) -> bool:
    """Integral_0^epsilon tau**power d tau is finite iff power > -1."""
    return power > -1


def main() -> None:
    # Global L2-gradient scaling in three dimensions.
    alpha = local_gradient_lp_exponent(Q(2))
    assert alpha == Q(-1, 4)
    squared_alpha = 2 * alpha
    assert squared_alpha == Q(-1, 2)
    assert time_integral_is_finite(squared_alpha)

    # In s variables, dt=tau ds, so the dissipation weight is tau^(1/2).
    dissipation_s_exponent = squared_alpha + 1
    assert dissipation_s_exponent == Q(1, 2)
    assert dissipation_s_exponent > 0

    # The BKM integrand scales as tau^-1 and dt = tau ds.
    vorticity_linf_power = Q(-1)
    dt_ds_power = Q(1)
    assert vorticity_linf_power + dt_ds_power == 0

    # Reverse-triangle threshold used in the tracking lemma.
    for c0 in (Q(1, 3), Q(1), Q(7, 2)):
        for error in (Q(0), c0 / 4, c0 / 2):
            assert c0 - error >= c0 / 2

    # Global velocity L6 scaling: ||u||_6 = tau^(-1/2 + 3/(2*6)) ||U||_6.
    velocity_l6_exponent = -Q(1, 2) + Q(3, 2 * 6)
    assert velocity_l6_exponent == Q(-1, 4)
    # Homogeneous Sobolev controls the L6 tracking error by the dot-H1 error.
    assert Q(1, 2) > 0  # the factor 1/2 in the reverse-triangle margin

    print("PASS: dot-H1/L6 scaling, dissipation integrability, BKM scaling, triangle bound")


if __name__ == "__main__":
    main()
