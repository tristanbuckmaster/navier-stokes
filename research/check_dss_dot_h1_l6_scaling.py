#!/usr/bin/env python3
"""Exact-rational scaling regression for the DSS dot-H1 -> global L6 corollary."""
from fractions import Fraction as Q


def velocity_lp_exponent(p: Q, dimension: int = 3) -> Q:
    """Exponent a in ||u(t)||_Lp = tau**a ||U(s)||_Lp."""
    return -Q(1, 2) + Q(dimension, 2) / p


def gradient_lp_exponent(p: Q, dimension: int = 3) -> Q:
    """Exponent a in ||grad u(t)||_Lp = tau**a ||grad U(s)||_Lp."""
    return -Q(1) + Q(dimension, 2) / p


def time_integral_is_finite(power: Q) -> bool:
    """Integral_0^epsilon tau**power d tau is finite iff power > -1."""
    return power > -1


def main() -> None:
    assert velocity_lp_exponent(Q(6)) == Q(-1, 4)
    assert gradient_lp_exponent(Q(2)) == Q(-1, 4)
    # Squared global L2-gradient blow-up remains integrable in physical time.
    assert time_integral_is_finite(2 * gradient_lp_exponent(Q(2)))
    # In similarity time dt=tau ds, the dissipation weight is tau^(1/2).
    assert 2 * gradient_lp_exponent(Q(2)) + 1 == Q(1, 2)
    # L6 is not the critical velocity exponent: L3 is scale invariant.
    assert velocity_lp_exponent(Q(3)) == 0
    print("PASS: velocity L6, gradient L2, dissipation, and critical L3 scaling")


if __name__ == "__main__":
    main()
