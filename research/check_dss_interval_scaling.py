#!/usr/bin/env python3
"""Exact scaling checks for interval-wise DSS critical-norm lower bounds."""

from fractions import Fraction


def main() -> None:
    # Navier-Stokes criticality: 2/q + 3/p = 1.
    serrin_6_4 = Fraction(2, 4) + Fraction(3, 6)
    serrin_inf_2 = Fraction(2, 2)  # 3 / infinity = 0
    assert serrin_6_4 == 1
    assert serrin_inf_2 == 1

    # Physical lower-bound exponents and time Jacobian dt = mu ds.
    l6_amplitude = Fraction(-1, 4)
    linfty_amplitude = Fraction(-1, 2)
    time_jacobian = Fraction(1, 1)
    assert 4 * l6_amplitude + time_jacobian == 0
    assert 2 * linfty_amplitude + time_jacobian == 0

    print("L6 critical pair (p=6,q=4):", serrin_6_4)
    print("Linf critical pair (p=infinity,q=2):", serrin_inf_2)
    print("L6 band-integrand exponent:", 4 * l6_amplitude + time_jacobian)
    print("Linf band-integrand exponent:", 2 * linfty_amplitude + time_jacobian)


if __name__ == "__main__":
    main()
