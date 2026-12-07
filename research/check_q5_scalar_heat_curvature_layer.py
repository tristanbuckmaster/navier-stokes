"""Optional exact checks for a scalar heat curvature comparator.

This is not the coupled Navier--Stokes evolution. Analytic uniform bounds
and the weak-measure limit are proved in the accompanying research note.
"""
import unittest

import sympy as sp


class ScalarHeatCurvatureChecks(unittest.TestCase):
    def test_linear_stokes_lift_and_nonlinear_scope(self):
        a, damping, k = sp.symbols("a damping k", positive=True)
        x, y, z = sp.symbols("x y z", real=True)
        coordinates = (x, y, z)
        eta = sp.exp(-(x * x + y * y + z * z) / (2 * a))
        eta *= 1 + damping * sp.cos(k * z / a) / k
        rotation = (-y, x, sp.S.Zero)
        velocity = tuple(component * eta for component in rotation)
        self.assertEqual(sp.simplify(sum(sp.diff(v, coord)
                         for v, coord in zip(velocity, coordinates))), 0)
        lap3_eta = sum(sp.diff(eta, coord, 2) for coord in coordinates)
        lap5_eta = lap3_eta - 2 * eta / a
        for v, component in zip(velocity, rotation):
            lap3_v = sum(sp.diff(v, coord, 2) for coord in coordinates)
            self.assertEqual(sp.simplify(lap3_v - component * lap5_eta), 0)
        nonlinear = tuple(sum(v * sp.diff(component, coord)
                              for v, coord in zip(velocity, coordinates))
                          for component in velocity)
        expected = (-x * eta ** 2, -y * eta ** 2, sp.S.Zero)
        for actual, target in zip(nonlinear, expected):
            self.assertEqual(sp.simplify(actual - target), 0)
        curl_x = sp.diff(nonlinear[2], y) - sp.diff(nonlinear[1], z)
        self.assertEqual(sp.simplify(curl_x - 2 * y * eta * sp.diff(eta, z)), 0)

    def test_gaussian_and_modulation_solve_the_scalar_heat_equation(self):
        t, nu, k = sp.symbols("t nu k", positive=True)
        z, r2 = sp.symbols("z r2", real=True)
        a = 1 + 2 * nu * t
        damping = sp.exp(-nu * k * k * t / a)
        b = 1 + damping * sp.cos(k * z / a) / k
        residual = sp.diff(b, t) - nu * sp.diff(b, z, 2)
        residual += 2 * nu * z / a * sp.diff(b, z)
        self.assertEqual(sp.simplify(residual), 0)
        gaussian = a ** (-sp.Rational(5, 2)) * sp.exp(-r2 / (2 * a))
        self.assertEqual(sp.simplify(sp.diff(gaussian, t) / gaussian
                                     - nu * (r2 / a ** 2 - 5 / a)), 0)

    def test_cartesian_gradient_and_laplacian(self):
        a, damping, k = sp.symbols("a damping k", positive=True)
        coordinates = sp.symbols("x1 x2 x3 x4 z", real=True)
        z = coordinates[-1]
        r2 = sum(x * x for x in coordinates)
        gaussian = a ** (-sp.Rational(5, 2)) * sp.exp(-r2 / (2 * a))
        b = 1 + damping * sp.cos(k * z / a) / k
        eta = gaussian * b
        for index, coordinate in enumerate(coordinates):
            expected = -gaussian * (b * coordinate / a
                        + (damping * sp.sin(k * z / a) / a if index == 4 else 0))
            self.assertEqual(sp.simplify(sp.diff(eta, coordinate) - expected), 0)
        laplacian = sum(sp.diff(eta, coordinate, 2) for coordinate in coordinates)
        expected = gaussian * ((r2 / a ** 2 - 5 / a) * b
                    + 2 * damping * z / a ** 2 * sp.sin(k * z / a)
                    - k * damping / a ** 2 * sp.cos(k * z / a))
        self.assertEqual(sp.simplify(laplacian - expected), 0)

    def test_curvature_decomposition_is_an_exact_polynomial_identity(self):
        a, damping, k = sp.symbols("a damping k", positive=True)
        r2, z, cosine, sine, fisher = sp.symbols("r2 z cosine sine fisher", real=True)
        b = 1 + damping * cosine / k
        gradient_square = (b * b * r2 + 2 * b * damping * z * sine
                           + damping ** 2 * sine ** 2) / a ** 2
        laplacian = ((r2 / a ** 2 - 5 / a) * b
                     + 2 * damping * z * sine / a ** 2
                     - k * damping * cosine / a ** 2)
        curvature = 12 * gradient_square + 8 * b * laplacian + 12 * fisher * b * b
        leading = -8 * k * damping * cosine / a ** 2
        remainder = ((20 * r2 / a ** 2 - 40 / a) * b * b
                     + 40 * damping * z * b * sine / a ** 2
                     + 12 * damping ** 2 * sine ** 2 / a ** 2
                     - 8 * damping ** 2 * cosine ** 2 / a ** 2
                     + 12 * fisher * b * b)
        self.assertEqual(sp.expand(curvature - leading - remainder), 0)

    def test_gaussian_normalization_and_baseline_curvature(self):
        a, nu, terminal = sp.symbols("a nu terminal", positive=True)
        t = sp.symbols("t", nonnegative=True)
        pi = sp.pi
        mass = a ** -10 * (pi * a / 2) ** sp.Rational(5, 2)
        self.assertEqual(sp.simplify(mass / ((pi / 2) ** sp.Rational(5, 2))
                                     - a ** (-sp.Rational(15, 2))), 0)
        mean_r2 = 5 * a / 4
        mean_r4 = 35 * a ** 2 / 16
        baseline = (400 * mean_r4 / a ** 4 - 1000 * mean_r2 / a ** 3
                    + 625 / a ** 2)
        self.assertEqual(sp.simplify(baseline), 250 / a ** 2)
        integral = sp.integrate(250 / (1 + 2 * nu * t) ** 2, (t, 0, terminal))
        self.assertEqual(sp.simplify(integral
                    - 125 / nu * (1 - 1 / (1 + 2 * nu * terminal))), 0)

    def test_characteristic_function_and_uniform_fisher_constant(self):
        a, k, A = sp.symbols("a k A", positive=True)
        # Coordinate variance is a/4; frequency in cos² is 2k/a.
        characteristic = sp.exp(-(a / 4) * (2 * k / a) ** 2 / 2)
        self.assertEqual(sp.simplify(characteristic - sp.exp(-k * k / (2 * a))), 0)
        bound = 16 * (sp.Rational(81, 8) * (5 * A / 4) + sp.Rational(9, 2))
        self.assertEqual(sp.expand(bound), 72 + sp.Rational(405, 2) * A)
        self.assertEqual(16 * 4 * sp.Rational(3, 2) ** 3, 216)

    def test_exact_layer_primitive_and_limit(self):
        k, nu, terminal = sp.symbols("k nu terminal", positive=True)
        t = sp.symbols("t", nonnegative=True)
        a = 1 + 2 * nu * t
        # This equivalent form exposes the positive exponential rate to
        # SymPy; no numerical positivity inference is involved.
        exponent = 2 * nu * k * k * t / a
        primitive = 16 / nu * (1 - 2 / k ** 2 + 2 / k ** 4
                    - sp.exp(-exponent) * (a ** -2 - 2 / (a * k ** 2) + 2 / k ** 4))
        integrand = 32 * k * k / a ** 4 * sp.exp(-2 * nu * k * k * t / a)
        self.assertEqual(sp.simplify(sp.diff(primitive, t) - integrand), 0)
        self.assertEqual(sp.simplify(primitive.subs(t, 0)), 0)
        self.assertEqual(sp.simplify(sp.limit(primitive.subs(t, terminal), k, sp.oo)
                                     - 16 / nu), 0)

    def test_cross_term_time_integral_is_order_inverse_frequency(self):
        k, nu, upper = sp.symbols("k nu upper", positive=True)
        tau = sp.symbols("tau", nonnegative=True)
        integral = sp.integrate(k * sp.exp(-nu * k * k * tau), (tau, 0, upper))
        exact = (1 - sp.exp(-nu * k * k * upper)) / (nu * k)
        self.assertEqual(sp.simplify(integral - exact), 0)
        self.assertEqual(sp.limit(integral, k, sp.oo), 0)

    def test_first_and_second_time_moments_of_layer_vanish(self):
        k, nu, terminal = sp.symbols("k nu terminal", positive=True)
        tau = sp.symbols("tau", nonnegative=True)
        upper = terminal / (1 + 2 * nu * terminal)
        for degree in (1, 2):
            # Under tau=t/a, t^j a^-4 dt = tau^j(1-2nu*tau)^(2-j) d tau.
            transformed = (32 * k * k * tau ** degree
                           * (1 - 2 * nu * tau) ** (2 - degree)
                           * sp.exp(-2 * nu * k * k * tau))
            exact = sp.integrate(transformed, (tau, 0, upper))
            self.assertEqual(sp.limit(exact, k, sp.oo), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
