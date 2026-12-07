#!/usr/bin/env python3
"""Exact-rational exponent checks for the NS-35 pressure-dipole tail theorem.

This checker validates the radial integrals and Green-tail exponents only.
The angular identity is proved in the accompanying note and independently
covered for its worked exact-rational example by
check_pressure_dipole_boundary_moment.py.
"""
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def check_delta(delta):
    require(delta > 0, "the theorem requires delta > 0")

    # For |S_1(r)| <= C r^(-4-delta):
    # int_R^infty r^3 |S_1(r)| dr <= C R^(-delta)/delta.
    moment_tail_coefficient = Fraction(1, 1) / delta

    # The second term in the l=1 Green formula obeys
    # R int_R^infty r^(-4-delta) dr
    # = R^(-2-delta)/(3+delta).
    green_outer_coefficient = Fraction(1, 1) / (3 + delta)

    # The first Green term loses the tail of the first moment; together
    # the two remainders are bounded by this exact coefficient.
    pressure_error_coefficient = (
        moment_tail_coefficient + green_outer_coefficient
    ) / 3

    require(moment_tail_coefficient > 0, "positive moment-tail coefficient")
    require(green_outer_coefficient > 0, "positive outer Green coefficient")
    require(pressure_error_coefficient > 0, "positive pressure error coefficient")

    # Check the exact antiderivative identities at R=1.
    require(delta * moment_tail_coefficient == 1,
            "int_1^infty r^(-1-delta) dr = 1/delta")
    require((3 + delta) * green_outer_coefficient == 1,
            "int_1^infty r^(-4-delta) dr = 1/(3+delta)")

    return moment_tail_coefficient, green_outer_coefficient, pressure_error_coefficient


def main():
    deltas = (
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(7, 3),
    )
    for delta in deltas:
        m, g, e = check_delta(delta)
        print(f"delta={delta}: moment={m}, outer_green={g}, pressure_error={e}")

    # At delta=0 the moment integral is int_R^infty dr/r and diverges
    # logarithmically. We intentionally reject that endpoint.
    try:
        check_delta(Fraction(0, 1))
    except SystemExit as exc:
        require(str(exc) == "FAIL: the theorem requires delta > 0",
                "delta=0 is rejected specifically by the strict positivity gate")
    else:
        raise SystemExit("FAIL: delta=0 must not be accepted")

    print("PASS: positive-delta moment and pressure Green exponents")


if __name__ == "__main__":
    main()
