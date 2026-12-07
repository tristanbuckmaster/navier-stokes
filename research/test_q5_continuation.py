"""Exact structural checks for the regular-continuation observer bridge.

Polynomial scalar snapshots check calculus, not actual Navier--Stokes data.
The analytic Sobolev and nonextinction proofs are in the companion note.
"""
from fractions import Fraction as F
from math import isqrt
import unittest

from q5_curvature_debt import weighted_square_receipt


def add(*polys):
    result = [F(0)] * max(map(len, polys))
    for poly in polys:
        for k, value in enumerate(poly):
            result[k] += value
    return result


def scale(poly, value):
    return [value * x for x in poly]


def mul(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def power(poly, exponent):
    out = [F(1)]
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def derivative(poly):
    return [k * poly[k] for k in range(1, len(poly))] or [F(0)]


def integral(poly):
    return sum((2 * value / (k + 1) for k, value in enumerate(poly) if k % 2 == 0), F(0))


def sqrt_upper(value):
    """An independent rational upper bound used only by finite tests."""
    root = isqrt(value.numerator * value.denominator)
    if root * root < value.numerator * value.denominator:
        root += 1
    return F(root, value.denominator)


class ContinuationTests(unittest.TestCase):
    def test_laplacian_intertwining_on_regular_axis_monomials(self):
        # eta=r^(2k)z^ell, w_theta=r*eta. The angular vector Laplacian
        # has radial coefficient (2k+1)^2-1; r*Delta5 eta has 2k(2k+2).
        count = 0
        for k in range(9):
            for ell in range(7):
                vector_coefficients = ((2 * k + 1) ** 2 - 1, ell * (ell - 1))
                lifted_coefficients = ((2 * k) * (2 * k - 1) + 3 * (2 * k),
                                       ell * (ell - 1))
                self.assertEqual(vector_coefficients, lifted_coefficients)
                count += 1
        self.assertEqual(count, 63)

    def test_independent_polynomial_energy_and_quotient_derivatives(self):
        # 1D scalar fixture with U'=2A. Compact C3 zero extension makes all
        # displayed boundary terms vanish. It is not a physical 3D lift.
        bump = power([F(1), F(0), F(-1)], 4)
        count = 0
        for eta in (bump, mul(bump, [F(0), F(1)])):
            g, lap = derivative(eta), derivative(derivative(eta))
            energy = integral(power(eta, 2))
            dissipation = integral(power(g, 2))
            lap_square = integral(power(lap, 2))
            q = dissipation / energy
            self.assertGreater(energy, 0)
            self.assertGreater(q, 0)
            self.assertGreaterEqual(lap_square / energy - q * q, 0)
            for strain in ([F(0)], [F(2)], [F(0), F(0), F(1)],
                           [F(2), F(-3), F(1), F(2)]):
                strain_x = derivative(strain)
                velocity = [F(0)] + [2 * a / (k + 1) for k, a in enumerate(strain)]
                symmetric_gradient = derivative(velocity)
                self.assertEqual(symmetric_gradient, scale(strain, 2))
                for nu in (F(1, 5), F(2, 3)):
                    eta_t = add(scale(mul(velocity, g), -1),
                                scale(mul(strain, eta), -2), scale(lap, nu))
                    e_dot_direct = 2 * integral(mul(eta, eta_t))
                    d_dot_direct = 2 * integral(mul(g, derivative(eta_t)))
                    a_eta2 = integral(mul(strain, power(eta, 2)))
                    a_g2 = integral(mul(strain, power(g, 2)))
                    shear = integral(mul(symmetric_gradient, power(g, 2)))
                    cross = integral(mul(mul(eta, strain_x), g))
                    self.assertEqual(e_dot_direct, -2 * a_eta2 - 2 * nu * dissipation)
                    self.assertEqual(d_dot_direct, -2 * nu * lap_square - 2 * shear - 2 * a_g2 - 4 * cross)
                    q_dot_direct = d_dot_direct / energy - dissipation * e_dot_direct / energy ** 2
                    q_dot_identity = (-2 * nu * (lap_square / energy - q ** 2)
                                      - 2 * shear / energy
                                      - 2 * (a_g2 / energy - q * a_eta2 / energy)
                                      - 4 * cross / energy)
                    self.assertEqual(q_dot_direct, q_dot_identity)
                    alpha = sum(abs(x) for x in strain)
                    beta = sum(abs(x) for x in strain_x)
                    lipschitz = 2 * alpha
                    upper = (2 * lipschitz + 4 * alpha) * q + 4 * beta * sqrt_upper(q)
                    self.assertLessEqual(q_dot_direct, upper)
                    count += 1
        self.assertEqual(count, 16)

    def test_gaussian_normalization_and_heat_frequency_decay(self):
        # eta=c exp(-alpha |Y|²/2), dimension five. All pi/amplitude
        # factors cancel in the normalized moments. A=U=0 is heat-only.
        d = 5
        for alpha in (F(1, 7), F(1), F(13, 2)):
            for nu in (F(1, 5), F(2, 3)):
                q2 = d * alpha / 2
                normalized_lap_square = d * (d + 2) * alpha ** 2 / 4
                alpha_prime = -2 * nu * alpha ** 2
                q2_prime = d * alpha_prime / 2
                self.assertEqual(q2_prime, -2 * nu * (normalized_lap_square - q2 ** 2))
                q4 = d * alpha
                self.assertEqual(q4, 2 * q2)
                # In physical 3D measure: E[r²]=1/alpha, E[r⁴]=2/alpha²,
                # E[r² z²]=1/(2alpha²). Differentiate w=r*eta*e_theta.
                physical_gradient_coeff = 2 - 2 * alpha / alpha + 2 + F(1, 2)
                self.assertEqual(physical_gradient_coeff, F(d, 2))

    def test_constant_coefficient_root_comparison(self):
        # Equality solution Y=(Y0+2beta/k)e^(kt)-2beta/k; substitute
        # independent rational values for the exponential and check its ODE.
        for k, beta, y0 in ((F(1), F(2), F(3)), (F(3, 5), F(7, 9), F(2, 3))):
            for exponential in (F(1), F(3, 2), F(5)):
                y = (y0 + 2 * beta / k) * exponential - 2 * beta / k
                y_prime = k * (y0 + 2 * beta / k) * exponential
                self.assertEqual(y_prime, k * y + 2 * beta)
                self.assertEqual(2 * y * y_prime, 2 * k * y ** 2 + 4 * beta * y)
        # k=0 limit: Y=y0+2beta*t; integrate Y² as a polynomial.
        y0, beta = F(3, 4), F(2, 7)
        integral_y2 = [F(0), y0 ** 2, 2 * y0 * beta, F(4, 3) * beta ** 2]
        self.assertEqual(derivative(integral_y2), power([y0, 2 * beta], 2))

    def test_energy_upper_inequality_alone_does_not_prove_nonextinction(self):
        # E=(1-t)^2 has E'<=0 and extinguishes at t=1. If it were a
        # zero-drift heat energy with nu=1, D=1-t and q=1/(1-t), whose
        # positive q' violates the necessary nonincreasing heat quotient.
        for time in (F(0), F(1, 2), F(9, 10)):
            e_dot = -2 * (1 - time)
            q_dot = 1 / (1 - time) ** 2
            self.assertLessEqual(e_dot, 0)
            self.assertGreater(q_dot, 0)

    def test_quartic_curvature_norm_bounds_at_signed_polynomial_snapshot(self):
        eta = mul(power([F(1), F(0), F(-1)], 4), [F(0), F(1)])
        grad, lap = derivative(eta), derivative(derivative(eta))
        z4 = integral(power(eta, 4))
        d = integral(power(grad, 2))
        lap2 = integral(power(lap, 2))
        amplitude = sum(abs(x) for x in eta)
        gradient_upper = sum(abs(x) for x in grad)
        c_eta = add(scale(mul(eta, lap), 8), scale(power(grad, 2), 12))
        c_square = integral(power(c_eta, 2))
        norm_upper = 8 * amplitude * sqrt_upper(lap2) + 12 * gradient_upper * sqrt_upper(d)
        self.assertLessEqual(c_square, norm_upper ** 2)
        q4 = 4 * integral(mul(power(eta, 2), power(grad, 2))) / z4
        self.assertLessEqual(q4, 4 * amplitude ** 2 * d / z4)
        for strain, curvature in (([F(-2), F(1)], [F(3), F(-4)]),
                                  ([F(0), F(0)], [F(2), F(5)])):
            receipt = weighted_square_receipt([F(1), F(3)], strain, curvature)
            alpha = max(abs(x) for x in strain)
            self.assertLessEqual(receipt["positive_square"],
                                 14 * alpha ** 2 + receipt["curvature_variance"] / 14)


if __name__ == "__main__":
    unittest.main()
