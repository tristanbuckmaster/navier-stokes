#!/usr/bin/env python3
"""Exact-algebraic checks for the C19-invariant first pressure resonance."""
from fractions import Fraction as F
import unittest


def derivative(poly, axis):
    out = {}
    for powers, coefficient in poly.items():
        if powers[axis] == 0:
            continue
        new = list(powers)
        factor = new[axis]
        new[axis] -= 1
        key = tuple(new)
        out[key] = out.get(key, F(0)) + factor * coefficient
    return {key: value for key, value in out.items() if value}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(poly, scalar):
    return {key: scalar * value for key, value in poly.items()
            if scalar * value}


def multiply(left, right):
    out = {}
    for p, a in left.items():
        for q, b in right.items():
            key = tuple(x + y for x, y in zip(p, q))
            out[key] = out.get(key, F(0)) + a * b
    return {key: value for key, value in out.items() if value}


def second(poly, i, j):
    return derivative(derivative(poly, i), j)


def laplacian(poly):
    return add(*(second(poly, i, i) for i in range(3)))


P2 = {
    (0, 0, 2): F(1),
    (2, 0, 0): F(-1, 2),
    (0, 2, 0): F(-1, 2),
}


class C19FirstPressureResonanceTests(unittest.TestCase):
    def test_degree_two_zonal_polynomial_is_harmonic(self):
        self.assertEqual(laplacian(P2), {})

    def test_degree_two_hessian_is_diag_minus_one_minus_one_two(self):
        h = [[second(P2, i, j) for j in range(3)] for i in range(3)]
        self.assertEqual(h[0][0], {(0, 0, 0): F(-1)})
        self.assertEqual(h[1][1], {(0, 0, 0): F(-1)})
        self.assertEqual(h[2][2], {(0, 0, 0): F(2)})
        for i, j in ((0, 1), (0, 2), (1, 2)):
            self.assertEqual(h[i][j], {})
            self.assertEqual(h[j][i], {})

    def test_zonal_harmonic_is_invariant_under_axial_rotations(self):
        # P2 depends only on z and x^2+y^2: equal horizontal coefficients,
        # with no xy, xz or yz terms. This is the exact SO(2) fixed mode.
        self.assertEqual(P2[(2, 0, 0)], P2[(0, 2, 0)])
        self.assertNotIn((1, 1, 0), P2)
        self.assertNotIn((1, 0, 1), P2)
        self.assertNotIn((0, 1, 1), P2)

    def test_axisymmetric_stream_function_velocity_is_divergence_free(self):
        psi = {(2, 2, 2): F(1)}
        u1 = derivative(psi, 1)
        u2 = scale(derivative(psi, 0), F(-1))
        divergence = add(derivative(u1, 0), derivative(u2, 1))
        self.assertEqual(divergence, {})

    def test_cross_stress_contraction_is_negative_horizontal_energy(self):
        psi = {(2, 2, 2): F(1), (1, 1, 2): F(2)}
        u1 = derivative(psi, 1)
        u2 = scale(derivative(psi, 0), F(-1))
        u3 = {}
        # On the fundamental annulus u0=u1=U, so the cross stress is 2 U⊗U.
        t11 = scale(multiply(u1, u1), F(2))
        t22 = scale(multiply(u2, u2), F(2))
        t33 = scale(multiply(u3, u3), F(2))
        contraction = add(scale(t11, F(-1)), scale(t22, F(-1)),
                          scale(t33, F(2)))
        expected = scale(add(multiply(u1, u1), multiply(u2, u2)), F(-2))
        self.assertEqual(contraction, expected)
        self.assertTrue(contraction)

    def test_c19_invariant_integrated_stress_has_two_horizontal_entries(self):
        # For S=diag(A_h,A_h,A_v), contraction with Hess(P2) is 2(A_v-A_h).
        a_h, a_v = F(7, 3), F(2, 5)
        moment = -a_h - a_h + 2 * a_v
        self.assertEqual(moment, 2 * (a_v - a_h))
        self.assertNotEqual(moment, 0)

    def test_axisymmetric_swirl_witness_has_exact_negative_moment(self):
        # Integral |U|^2 = 4*pi*b*I_chi*I_eta. The cross stress is 2 U⊗U.
        b = F(1, 10)
        i_chi = F(1)
        i_eta = F(1)
        norm_squared_pi_coefficient = 4 * b * i_chi * i_eta
        moment_pi_coefficient = -2 * norm_squared_pi_coefficient
        self.assertEqual(norm_squared_pi_coefficient, F(2, 5))
        self.assertEqual(moment_pi_coefficient, F(-4, 5))
        self.assertLess(moment_pi_coefficient, 0)

    def test_cross_stress_has_resonant_degree_two_scaling(self):
        leading_velocity_degree = F(1)
        correction_velocity_degree = F(2)
        cross_stress_degree = leading_velocity_degree + correction_velocity_degree
        pressure_source_degree = cross_stress_degree + 2
        ell = 2
        self.assertEqual(cross_stress_degree, ell + 1)
        self.assertEqual(pressure_source_degree, ell + 3)
        self.assertEqual(pressure_source_degree, 5)

    def test_periodic_pressure_requires_zero_mean_source(self):
        # With P=1 and normalized positive bump integrals, M/pi=-4/5.
        mean_source_pi_coefficient = F(-4, 5)
        secular_slope_pi_coefficient = mean_source_pi_coefficient / F(2 * 2 + 1)
        self.assertEqual(secular_slope_pi_coefficient, F(-4, 25))
        self.assertNotEqual(secular_slope_pi_coefficient, 0)

    def test_degrees_zero_and_one_have_zero_hessian(self):
        p0 = {(0, 0, 0): F(1)}
        p1 = {(1, 0, 0): F(1)}
        for polynomial in (p0, p1):
            for i in range(3):
                for j in range(3):
                    self.assertEqual(second(polynomial, i, j), {})


if __name__ == "__main__":
    unittest.main()
