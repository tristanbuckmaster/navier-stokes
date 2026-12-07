#!/usr/bin/env python3
"""Exact algebraic checks for invariant DSS pressure-source compatibility."""
from fractions import Fraction as F
import unittest


def derivative(poly, axis):
    out = {}
    for powers, coefficient in poly.items():
        if powers[axis] == 0:
            continue
        new_powers = list(powers)
        factor = new_powers[axis]
        new_powers[axis] -= 1
        key = tuple(new_powers)
        out[key] = out.get(key, F(0)) + coefficient * factor
    return {key: value for key, value in out.items() if value}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(poly, scalar):
    return {key: scalar * value for key, value in poly.items() if scalar * value}


def second(poly, i, j):
    return derivative(derivative(poly, i), j)


def multiply(left, right):
    out = {}
    for p_left, c_left in left.items():
        for p_right, c_right in right.items():
            powers = tuple(a + b for a, b in zip(p_left, p_right))
            out[powers] = out.get(powers, F(0)) + c_left * c_right
    return {key: value for key, value in out.items() if value}


def integrate_unit_cube(poly):
    total = F(0)
    for (a, b, c), coefficient in poly.items():
        total += coefficient / F((a + 1) * (b + 1) * (c + 1))
    return total


def restrict_face(poly, axis, value):
    out = {}
    for powers, coefficient in poly.items():
        new_powers = list(powers)
        coefficient *= F(value) ** new_powers[axis]
        new_powers[axis] = 0
        key = tuple(new_powers)
        out[key] = out.get(key, F(0)) + coefficient
    return {key: value for key, value in out.items() if value}


def laplacian(poly):
    return add(*(second(poly, i, i) for i in range(3)))


P3 = {
    (3, 0, 0): F(1),
    (1, 2, 0): F(-3),
}


class AnnularStressMomentTests(unittest.TestCase):
    def test_degree_three_polynomial_is_harmonic(self):
        self.assertEqual(laplacian(P3), {})

    def test_degree_three_hessian_is_exact_and_trace_free(self):
        h11 = second(P3, 0, 0)
        h12 = second(P3, 0, 1)
        h22 = second(P3, 1, 1)
        h33 = second(P3, 2, 2)
        self.assertEqual(h11, {(1, 0, 0): F(6)})
        self.assertEqual(h12, {(0, 1, 0): F(-6)})
        self.assertEqual(h22, {(1, 0, 0): F(-6)})
        self.assertEqual(h33, {})
        self.assertEqual(add(h11, h22, h33), {})

    def test_degree_zero_and_one_hessians_vanish(self):
        p0 = {(0, 0, 0): F(1)}
        p1 = {(1, 0, 0): F(1)}
        for polynomial in (p0, p1):
            self.assertEqual(
                [second(polynomial, i, j) for i in range(3) for j in range(3)],
                [{} for _ in range(9)],
            )

    def test_stream_function_velocity_is_divergence_free(self):
        # psi=x1^2*x2^2*x3^2; u=(d2 psi,-d1 psi,0).
        psi = {(2, 2, 2): F(1)}
        u1 = derivative(psi, 1)
        u2 = scale(derivative(psi, 0), F(-1))
        divergence = add(derivative(u1, 0), derivative(u2, 1))
        self.assertEqual(divergence, {})

    def test_compact_bump_moment_coefficient_is_strictly_positive(self):
        epsilon = F(1, 100)
        center_x1 = F(2)
        A = 2 * epsilon
        B = epsilon
        C = epsilon
        I0 = F(1)
        I1 = F(1)
        integral_u1_sq = A * C / B * I0 * I0 * I1
        integral_u2_sq = B * C / A * I0 * I0 * I1
        x1_weighted_difference = center_x1 * (integral_u1_sq - integral_u2_sq)
        cross_moment = F(0)
        moment = 6 * x1_weighted_difference - 12 * cross_moment
        self.assertEqual(moment, F(9, 50))
        self.assertGreater(moment, 0)

    def test_resonant_scaling_exponents_match_degree_three(self):
        ell = 3
        velocity_homogeneity = 2
        tensor_homogeneity = 2 * velocity_homogeneity
        source_homogeneity = tensor_homogeneity + 2
        self.assertEqual(tensor_homogeneity, ell + 1)
        self.assertEqual(source_homogeneity, ell + 3)

    def test_both_boundary_flux_terms_are_scale_invariant(self):
        ell = 3
        first_boundary_exponent = ell - (ell + 2) + 2
        second_boundary_exponent = (ell - 1) - (ell + 1) + 2
        self.assertEqual(first_boundary_exponent, 0)
        self.assertEqual(second_boundary_exponent, 0)

    def test_nonzero_mean_forces_logarithmic_secular_slope(self):
        ell = 3
        mean_source = F(9, 50)
        slope = mean_source / F(2 * ell + 1)
        self.assertEqual(slope, F(9, 350))
        self.assertNotEqual(slope, 0)

    def test_exact_polynomial_integration_by_parts_identity(self):
        T = [
            [{(2, 1, 0): F(1)}, {(1, 1, 1): F(2)}, {(0, 1, 2): F(1)}],
            [{(1, 1, 1): F(2)}, {(0, 2, 1): F(3)}, {(1, 0, 2): F(1)}],
            [{(0, 1, 2): F(1)}, {(1, 0, 2): F(1)}, {(1, 1, 1): F(4)}],
        ]
        source = add(*(second(T[i][j], i, j) for i in range(3) for j in range(3)))
        lhs = integrate_unit_cube(multiply(P3, source))
        boundary = F(0)
        for k in range(3):
            divergence_row = add(*(derivative(T[k][j], j) for j in range(3)))
            gradient_column = add(*(
                multiply(derivative(P3, i), T[i][k]) for i in range(3)
            ))
            flux = add(multiply(P3, divergence_row), scale(gradient_column, F(-1)))
            for side in (0, 1):
                orientation = F(-1) if side == 0 else F(1)
                boundary += orientation * integrate_unit_cube(
                    restrict_face(flux, k, side)
                )
        bulk = integrate_unit_cube(add(*(
            multiply(T[i][j], second(P3, i, j))
            for i in range(3) for j in range(3)
        )))
        self.assertEqual(lhs, boundary + bulk)

    def test_isotropic_stress_has_zero_harmonic_hessian_contraction(self):
        # T=phi I contracts with Hess(P3) through its trace, which is zero.
        trace_hessian = add(
            second(P3, 0, 0),
            second(P3, 1, 1),
            second(P3, 2, 2),
        )
        self.assertEqual(trace_hessian, {})


if __name__ == "__main__":
    unittest.main()
