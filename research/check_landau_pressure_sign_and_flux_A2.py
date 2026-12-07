#!/usr/bin/env python3
"""Exact A=2 Landau pressure-sign and stress-flux regression.

Only Python's standard library is used. Integrals are evaluated as exact
Laurent-polynomial antiderivatives on x=2-mu in [1,3], with log(3) kept as a
formal exact coefficient. This checks one normalization point, not a PDE
existence or blow-up theorem.
"""
from fractions import Fraction as Q


def integrate_laurent(coefficients):
    """Integrate sum_k c_k x^k from 1 to 3 as (rational, log(3) coeff)."""
    rational = Q(0)
    logarithm = Q(0)
    for power, coefficient in coefficients.items():
        coefficient = Q(coefficient)
        if power == -1:
            logarithm += coefficient
        else:
            exponent = power + 1
            rational += coefficient * (Q(3) ** exponent - Q(1)) / exponent
    return rational, logarithm


def add(*pairs):
    return (sum((p[0] for p in pairs), Q(0)),
            sum((p[1] for p in pairs), Q(0)))


def main():
    # At A=2, x=2-mu:
    # a=6/x^2-2, b^2=-12/x^2+16/x-4,
    # q=12/x^2-8/x, A_z=12/x^2-12/x+4.
    radial_velocity = { -2: Q(6), 0: Q(-2) }
    tangential_speed_sq = { -2: Q(-12), -1: Q(16), 0: Q(-4) }
    pressure = { -2: Q(12), -1: Q(-8) }
    axial_velocity = { -2: Q(12), -1: Q(-12), 0: Q(4) }

    # Exact angular integrals (the 2*pi sphere factor is applied afterward).
    mean_a = integrate_laurent(radial_velocity)
    mean_q = integrate_laurent(pressure)
    mean_b2 = integrate_laurent(tangential_speed_sq)
    assert mean_a == (Q(0), Q(0))
    assert add(mean_q, (mean_b2[0] / 2, mean_b2[1] / 2)) == (Q(0), Q(0))

    # Products for the three axial stress-flux channels.
    # a*A_z = 72/x^4 -72/x^3 +24/x -8.
    convective = integrate_laurent({-4: 72, -3: -72, -1: 24, 0: -8})
    # q*mu = 24/x^2 -28/x +8, with mu=2-x.
    pressure_flux = integrate_laurent({-2: 24, -1: -28, 0: 8})
    viscous = integrate_laurent(axial_velocity)

    assert convective == (Q(-224, 9), Q(24))
    assert pressure_flux == (Q(32), Q(-28))
    assert viscous == (Q(16), Q(-12))
    total = add(convective, pressure_flux, viscous)
    assert total == (Q(208, 9), Q(-16))

    # beta(2)=16*pi*(26/9 - 2 log(3)); stress flux is 2*pi*total.
    assert (2 * total[0], 2 * total[1]) == (Q(416, 9), Q(-32))

    # Radial angular equation at mu=0: a=-1/2, b=-1,
    # d_theta a=-3/2, Delta_S a=9/4, and q=-1.
    lhs_correct = Q(3, 2) - Q(1) - Q(1, 4) - 2 * Q(-1)
    lhs_opposite_sign = Q(3, 2) - Q(1) - Q(1, 4) - 2 * Q(1)
    rhs = Q(9, 4)
    assert lhs_correct == rhs
    assert lhs_opposite_sign - rhs == Q(-4)

    print("PASS: exact pressure-mean identity at A=2")
    print("PASS: exact convective, pressure, and viscous flux coefficients")
    print("PASS: total stress flux equals beta(2)")
    print("PASS: opposite pressure sign leaves radial residual -4")


if __name__ == "__main__":
    main()
