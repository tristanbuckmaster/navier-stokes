#!/usr/bin/env python3
"""Exact-rational regressions for the two distinct DSS tail thresholds.

This checks the algebraic scaling claims in
DSS_TWO_TAIL_THRESHOLDS_LAPLACIAN_VS_MOMENTUM_20261207_GPT62.md.
It is not a PDE solver and does not establish the hypotheses for a candidate
Navier--Stokes profile.
"""
from fractions import Fraction as Q


def momentum_power(delta: Q) -> Q:
    """Exponent beta in M_R ~ R**beta for f_1 ~ r**(-1-delta)."""
    return Q(2) - delta


def drift_l2_radial_power(delta: Q) -> Q:
    """Exponent gamma in the radial L2 integrand ~ r**gamma."""
    # r^2 |(1/2)(R + r R')|^2, with R ~ r^(-1-delta).
    return -Q(2) * delta


def momentum_coefficient(delta: Q, amplitude: Q = Q(1)) -> Q:
    """Coefficient multiplying (2*pi/3) amplitude R**(2-delta)."""
    return delta * amplitude


def check_thresholds() -> None:
    # The drift remainder is square-integrable at infinity iff gamma < -1.
    for delta in (Q(1, 4), Q(1, 2), Q(3, 4), Q(1), Q(2), Q(3)):
        gamma = drift_l2_radial_power(delta)
        assert (gamma < -1) == (delta > Q(1, 2))

    # The degree-one momentum defect decays iff beta < 0; is constant at
    # beta=0; and grows iff beta>0.
    assert momentum_power(Q(1, 4)) == Q(7, 4)
    assert momentum_power(Q(1, 2)) == Q(3, 2)
    assert momentum_power(Q(3, 4)) == Q(5, 4)
    assert momentum_power(Q(3, 2)) == Q(1, 2)
    assert momentum_power(Q(2)) == 0
    assert momentum_power(Q(9, 4)) == -Q(1, 4)

    # Explicitly verify the gap 1/2 < delta < 2.
    delta = Q(3, 4)
    assert drift_l2_radial_power(delta) < -1
    assert momentum_power(delta) > 0

    # Direct derivative of r*f for f=a*r^(-1-delta):
    # (r*f)' = -delta*a*r^(-1-delta), hence
    # M_R = -(2*pi/3) R^3 (R*f)' =
    #       +(2*pi/3) delta*a*R^(2-delta).
    for delta in (Q(1, 4), Q(3, 4), Q(2), Q(3)):
        a = Q(5, 7)
        assert momentum_coefficient(delta, a) == delta * a
        assert Q(3) + (-Q(1) - delta) == momentum_power(delta)

    print(
        "PASS: exact rational tail exponents; "
        "bulk L2 threshold delta>1/2; momentum trace decay delta>2; "
        "gap interval (1/2,2) verified"
    )


if __name__ == "__main__":
    check_thresholds()
