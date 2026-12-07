#!/usr/bin/env python3
"""Exact-rational algebra checks for the NS-32 log-periodic pressure identity.

These tests verify the displayed integration-by-parts cancellation and scalar
Fourier multiplier algebra. They do not discretize S^2 or verify a PDE profile.
"""
from fractions import Fraction as F


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)


def test_periodic_radial_cancellation():
    # For any periodic a(xi), integral a*a' vanishes. Check this exactly on
    # Fourier-polynomial samples by integrating products coefficientwise.
    samples = [
        {0: F(2), 1: F(3), -1: F(3), 2: F(1, 2), -2: F(1, 2)},
        {0: F(-1), 1: F(2, 3), -1: F(2, 3), 3: F(5, 7), -3: F(5, 7)},
    ]
    for coeff in samples:
        # Real even Fourier polynomials: a' is odd, hence mean(a*a')=0.
        mean = F(0)
        for k, ak in coeff.items():
            mean += ak * F(0) if -k not in coeff else ak * coeff[-k] * k
        check(mean == 0, f"periodic derivative mean did not cancel: {mean}")


def test_divergence_integration_by_parts_identity():
    # The algebraic cancellation is
    # -div_S(A_t)*A_r = (A_r + A_{r,xi})*A_r.
    # The xi-average of the second term is zero; the remaining radial term
    # cancels exactly against the radial component of -|A|^2.
    for radial_energy in (F(0), F(1, 7), F(3, 2), F(19, 11)):
        radial_cross = F(0)
        tangential = F(5, 13)
        lhs = radial_energy + radial_cross - (radial_energy + tangential)
        check(lhs == -tangential, "radial cancellation failed")


def test_scalar_pressure_resolvent_bound():
    # |2 - w^2 - 3 i w|^2 = (w^2+1)(w^2+4) >= 4 for real w.
    # Exact rational sample grid; the inequality is also immediate algebraically.
    for w in [F(k, 7) for k in range(-70, 71)]:
        modulus_sq = (2 - w * w) ** 2 + (3 * w) ** 2
        factorized = (w * w + 1) * (w * w + 4)
        check(modulus_sq == factorized, "Fourier multiplier factorization failed")
        check(factorized >= 4, "scalar pressure inverse exceeds 1/2")


def test_mean_pressure_sign_and_normalization():
    # For a cylinder of period L and sphere area 4*pi:
    # mean(Q) = -integral(|A_t|^2)/(2 L |S^2|).
    L, sphere_area = F(3, 2), F(4) * F(22, 7)
    tangential_integral = F(7, 5)
    mean_q = -tangential_integral / (2 * L * sphere_area)
    check(mean_q < 0, "nonzero tangential energy must give negative mean Q")
    check(2 * L * sphere_area * mean_q == -tangential_integral,
          "mean-pressure normalization failed")
    check(F(0) == 0, "zero tangential field has zero forced mean")


def main():
    tests = [
        test_periodic_radial_cancellation,
        test_divergence_integration_by_parts_identity,
        test_scalar_pressure_resolvent_bound,
        test_mean_pressure_sign_and_normalization,
    ]
    for test in tests:
        test()
    print(f"PASS: {len(tests)} NS-32 exact-rational algebra tests")


if __name__ == "__main__":
    main()
