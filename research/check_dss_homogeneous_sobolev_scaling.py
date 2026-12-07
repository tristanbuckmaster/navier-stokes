#!/usr/bin/env python3
"""Exact-rational dimension/scaling regressions for DSS homogeneous Sobolev tracking."""
from fractions import Fraction as Q


def gradient_similarity_exponent(d: int, p: Q) -> Q:
    return -Q(1) + Q(d, 2) / p


def critical_time_exponent(d: int, p: Q) -> Q:
    alpha = -gradient_similarity_exponent(d, p)
    if alpha <= 0:
        raise ValueError("critical time exponent requires p > d/2")
    return 1 / alpha


def homogeneous_sobolev_velocity_exponent(d: int) -> Q:
    if d <= 2:
        raise ValueError("homogeneous H1 Sobolev exponent requires d > 2")
    r = Q(2 * d, d - 2)
    return -Q(1, 2) + Q(d, 2) / r


def main() -> None:
    assert gradient_similarity_exponent(3, Q(2)) == -Q(1, 4)
    assert critical_time_exponent(3, Q(2)) == Q(4)
    assert critical_time_exponent(3, Q(3)) == Q(2)
    assert critical_time_exponent(3, Q(6)) == Q(4, 3)
    assert homogeneous_sobolev_velocity_exponent(3) == -Q(1, 4)
    assert homogeneous_sobolev_velocity_exponent(4) == 0
    assert homogeneous_sobolev_velocity_exponent(5) == Q(1, 4)
    assert homogeneous_sobolev_velocity_exponent(6) == Q(1, 2)
    try:
        critical_time_exponent(3, Q(3, 2))
    except ValueError:
        pass
    else:
        raise AssertionError("p=d/2 is not on the finite critical-time-exponent branch")
    print("PASS: exact dimension-general DSS/Sobolev scaling regressions")


if __name__ == "__main__":
    main()
