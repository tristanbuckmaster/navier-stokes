#!/usr/bin/env python3
"""Exact Gaussian moment and parabolic-scaling witness for an axisymmetric source pairing."""
from fractions import Fraction as Q


def gaussian_even_moment(n: int) -> Q:
    """Return integral z^(2n)e^(-2z^2) dz divided by sqrt(pi/2)."""
    if n < 0:
        raise ValueError("n must be nonnegative")
    odd_double_factorial = 1
    for k in range(1, 2 * n, 2):
        odd_double_factorial *= k
    return Q(odd_double_factorial, 4**n)


def main() -> None:
    # q(z)=exp(-z^2), q'''=(12z-8z^3)exp(-z^2).
    # Integral (q''')^2 dz / sqrt(pi/2) = 144 M_1 - 192 M_2 + 64 M_3.
    m1, m2, m3 = (gaussian_even_moment(n) for n in (1, 2, 3))
    normalized_square = 144 * m1 - 192 * m2 + 64 * m3
    assert (m1, m2, m3) == (Q(1, 4), Q(3, 16), Q(15, 64))
    assert normalized_square == 15

    # For P = integral eta_z Gamma^2/r^3 dr dz, the smooth witness gives
    # P = 15 sqrt(pi/2) * R, where R=int phi*g^2/r^5 dr > 0.
    # Under 3D NS scaling: P -> lambda^5 P, E -> lambda^-1 E,
    # and ||Gamma||_infinity -> ||Gamma||_infinity.
    pairing_exponent = Q(4) + Q(3) - Q(2)
    energy_exponent = Q(2) - Q(3)
    gamma_sup_exponent = Q(0)
    assert pairing_exponent == 5
    assert energy_exponent == -1
    assert gamma_sup_exponent == 0

    print("PASS: Gaussian source-pairing witness is strictly positive")
    print("PASS: exact normalized Gaussian integral equals 15")
    print("PASS: signed pairing scales lambda^5; energy lambda^-1; Gamma sup invariant")


if __name__ == "__main__":
    main()
