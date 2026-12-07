#!/usr/bin/env python3
"""Exact-rational checks for the fractional unitary-Floquet angular gain."""
from fractions import Fraction as F
import unittest


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def verify():
    periods = [F(1, 10), F(1, 2), F(1), F(2), F(3), F(4)]
    thetas = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
    phases = [F(0), F(1, 7), F(1, 3), F(1, 2), F(6, 7)]

    for w in periods:
        for theta in thetas:
            p, q = theta.numerator, theta.denominator
            # f_theta(x) <= f_theta(2) is equivalent, after raising
            # positive quantities to q, to this integer inequality.
            for ell in range(1, 500):
                x = ell * (ell + 1)
                require(9**q * (1 + x)**p <= 3**p * (4*x + 1)**q, "fractional endpoint monotonicity inequality")

            # Degree zero: the twist is trivial and mean removal leaves
            # |lambda| >= omega_1. Check the first 200 harmonics exactly.
            for n in range(1, 200):
                lam = n * w
                require(F(1, 1 + lam*lam) <= F(1, 1 + w*w), "degree-zero mean-removal gap")

            # For all sampled nonconstant phases and nonzero frequencies,
            # the squared multiplier is bounded by 3^theta/9. Compare
            # after raising positive rationals to q (no floating point).
            for ell in range(1, 80):
                x = F(ell * (ell + 1))
                den0 = F(4 * int(x) + 1)
                for alpha in phases:
                    for n in range(-3, 4):
                        lam = w * (n + alpha)
                        if lam == 0:
                            continue
                        lhs = (1 + x)**p * 9**q
                        rhs = 3**p * (den0 + lam*lam)**q
                        require(lhs <= rhs, "unitary-Floquet nonconstant-mode bound")

    # An arbitrary commuting unitary may phase-shift constants. Without
    # U|_{H_0}=I, the degree-zero n=0 mode can approach lambda=0 and
    # violate the claimed uniform constant. Normalize omega_1=1 and
    # choose alpha_0=1/100: multiplier squared exceeds 1/2.
    alpha0 = F(1, 100)
    lambda0 = alpha0
    degree_zero_ratio2 = F(1, 1) / (1 + lambda0*lambda0)
    require(degree_zero_ratio2 > F(1, 2), "constant-mode phase counterexample")

    # No gain above one derivative: choose theta=3/2 and lambda -> 0;
    # the squared ratio grows without bound with ell.
    theta = F(3, 2)
    values = []
    for ell in (10, 100, 1000):
        x = F(ell * (ell + 1))
        # Square the square-root weight ratio once more to avoid radicals:
        # R^4=(1+x)^(3)/(4x+1)^2.
        values.append((1 + x)**3 / (4*x + 1)**2)
    require(values[0] < values[1] < values[2], "supercritical gain divergence")

    print("PASS: exact rational monotonic endpoint inequality for theta in {0,1/4,1/2,3/4,1}")
    print("PASS: degree-zero mean-removal gap across sampled periods")
    print("PASS: unitary-Floquet phase-uniform nonconstant-mode bound")
    print("PASS: arbitrary constant-mode phase is a counterexample without U|H0=I")
    print("PASS: supercritical angular gain theta>1 is unbounded")
    print("Scope: abstract scalar Floquet resolvent; no profile or blow-up construction")


class FractionalFloquetAngularGainTests(unittest.TestCase):
    def test_exact_rational_regressions(self):
        verify()


if __name__ == "__main__":
    unittest.main()
