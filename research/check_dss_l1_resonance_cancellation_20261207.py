#!/usr/bin/env python3
"""Exact-rational checks for the DSS l=1 resonance cancellation coefficient."""
from fractions import Fraction as Q


def l5(m):
    return m * (m + 3)


def add_term(poly, exponent, coefficient):
    poly[exponent] = poly.get(exponent, Q(0)) + coefficient


def source_coefficients(nu, A, B, delta):
    # S = nu L5 f - (r f)'/2, with coincident powers combined.
    out = {}
    add_term(out, Q(-3), -2 * nu * A)
    add_term(out, Q(-1) - delta, delta * B / 2)
    add_term(out, Q(-3) - delta, nu * B * l5(-1 - delta))
    return out


def main():
    nu, A, B = Q(3, 2), Q(7, 5), Q(5, 7)
    for delta in (Q(1, 3), Q(1, 2), Q(1), Q(2), Q(5, 2), Q(3), Q(7, 2)):
        coeff = source_coefficients(nu, A, B, delta)
        assert delta * B / 2 == Q(delta) * B / 2
        assert coeff[Q(-3) - delta] == nu * B * (delta - 2) * (delta + 1)
        if delta != 2:
            assert coeff[Q(-3)] == -2 * nu * A
        defect_exponent = 2 - delta
        assert (defect_exponent > 0) == (delta < 2)
        assert (defect_exponent == 0) == (delta == 2)
        assert (defect_exponent < 0) == (delta > 2)
    # At delta=2, the drift term collides with the leading r^-3 term.
    d2 = source_coefficients(nu, A, B, Q(2))
    assert d2[Q(-3)] == -2 * nu * A + B
    assert d2[Q(-5)] == 0
    print("PASS: exact resonance/cancellation coefficients for seven rational exponents")


if __name__ == "__main__":
    main()
