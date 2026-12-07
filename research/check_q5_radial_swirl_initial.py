"""Exact controls for initial pure-swirl mean acceleration, not an evolution."""

import unittest

import sympy as sp


class RadialSwirlInitialChecks(unittest.TestCase):
    def test_leray_multiplier_and_horizontal_pairing(self):
        x, y, z = sp.symbols("x y z", real=True)
        xi = sp.Matrix((x, y, z))
        horizontal = sp.Matrix((x, y, 0))
        radius = x * x + y * y + z * z
        projection = sp.eye(3) - xi * xi.T / radius
        self.assertTrue(all(sp.cancel(value) == 0 for value in
                            projection * projection - projection))
        self.assertEqual(projection, projection.T)
        pairing = (horizontal.T * projection * horizontal)[0]
        self.assertEqual(sp.cancel(pairing - (x * x + y * y) * z * z / radius), 0)

    def test_exact_spherical_factor(self):
        mu = sp.symbols("mu", real=True)
        projected = sp.integrate((1 - mu * mu) * mu * mu, (mu, -1, 1))
        unprojected = sp.integrate(1 - mu * mu, (mu, -1, 1))
        self.assertEqual(projected, sp.Rational(4, 15))
        self.assertEqual(unprojected, sp.Rational(4, 3))
        self.assertEqual(projected / unprojected, sp.Rational(1, 5))

    def test_pure_swirl_acceleration_and_curl(self):
        x, y, z = sp.symbols("x y z", real=True)
        coordinates = (x, y, z)
        rho = x * x + y * y
        for profile in (sp.exp(-(rho + z * z)),
                        (1 + rho + z) * sp.exp(-(rho + 2 * z * z))):
            velocity = (-y * profile, x * profile, sp.S.Zero)
            force = sp.Matrix((x * profile ** 2, y * profile ** 2, 0))
            acceleration = sp.Matrix([sum(v * sp.diff(component, coordinate)
                                         for v, coordinate in zip(velocity, coordinates))
                                      for component in velocity])
            self.assertTrue(all(sp.simplify(value) == 0 for value in acceleration + force))
            curl_force = sp.Matrix((-sp.diff(force[1], z), sp.diff(force[0], z),
                                   sp.diff(force[1], x) - sp.diff(force[0], y)))
            expected = sp.Matrix((-y, x, 0)) * sp.diff(profile ** 2, z)
            self.assertTrue(all(sp.simplify(value) == 0 for value in curl_force - expected))
            # No singular division by r is used for these axis-regular fixtures.
            self.assertTrue(all(component.subs({x: 0, y: 0}) == 0 for component in velocity))

    def test_gaussian_moments_and_observer_values(self):
        c, alpha = sp.symbols("c alpha", positive=True)
        for p in (2, 4):
            mass = c ** p * (2 * sp.pi / (p * alpha)) ** sp.Rational(5, 2)
            higher = c ** (p + 2) * (2 * sp.pi / ((p + 2) * alpha)) ** sp.Rational(5, 2)
            expected = -c * c / 5 * sp.Rational(p, p + 2) ** sp.Rational(5, 2)
            self.assertEqual(sp.simplify(-higher / (5 * mass) - expected), 0)
        self.assertEqual(sp.simplify(sp.Rational(1, 5) * sp.Rational(1, 2)
                                     ** sp.Rational(5, 2) - 1 / (20 * sp.sqrt(2))), 0)

    def test_independent_unitary_fourier_gaussian_pairing(self):
        c, alpha = sp.symbols("c alpha", positive=True)
        for p in (2, 4):
            # Differentiating the unitary transform of each radial Gaussian
            # produces i*xi_h times these radial constants.
            prefactor = c ** (p + 2) / ((2 * alpha) ** sp.Rational(5, 2)
                                        * (p * alpha) ** sp.Rational(5, 2))
            beta = 1 / (4 * alpha) + 1 / (2 * p * alpha)
            fourier_unprojected = prefactor * sp.pi ** sp.Rational(3, 2) / beta ** sp.Rational(5, 2)
            physical_unprojected = (c ** (p + 2) * sp.pi ** sp.Rational(3, 2)
                                    / ((p + 2) * alpha / 2) ** sp.Rational(5, 2))
            self.assertEqual(sp.simplify(fourier_unprojected - physical_unprojected), 0)
            mass_lifted = c ** p * (2 * sp.pi / (p * alpha)) ** sp.Rational(5, 2)
            projected_slope = -sp.pi * fourier_unprojected / (5 * mass_lifted)
            expected = -c * c / 5 * sp.Rational(p, p + 2) ** sp.Rational(5, 2)
            self.assertEqual(sp.simplify(projected_slope - expected), 0)

    def test_viscosity_width_and_ns_scaling(self):
        c, alpha, nu, scale = sp.symbols("c alpha nu scale", positive=True)
        for p in (2, 4):
            slope = -c * c / 5 * sp.Rational(p, p + 2) ** sp.Rational(5, 2)
            self.assertEqual(sp.diff(slope, alpha), 0)
            self.assertEqual(sp.diff(slope, nu), 0)
            self.assertEqual(sp.expand(slope.subs(c, scale ** 2 * c)
                                       - scale ** 4 * slope), 0)

    def test_independent_pressure_harmonic_equations(self):
        radius = sp.symbols("radius", positive=True)
        integral = sp.Function("integral")(radius)
        g = sp.Function("g")(radius)
        degree_two = -2 * integral / (3 * radius ** 3)
        substitutions = {
            sp.diff(integral, radius, 2): 4 * radius ** 3 * g + radius ** 4 * sp.diff(g, radius),
            sp.diff(integral, radius): radius ** 4 * g,
        }
        residual = (sp.diff(degree_two, radius, 2)
                    + 2 * sp.diff(degree_two, radius) / radius
                    - 6 * degree_two / radius ** 2)
        self.assertEqual(sp.simplify(residual.subs(substitutions)
                                     + sp.Rational(2, 3) * radius * sp.diff(g, radius)), 0)
        degree_zero_derivative = sp.Rational(2, 3) * radius * g
        self.assertEqual(sp.simplify(sp.diff(degree_zero_derivative, radius)
                                     + 2 * degree_zero_derivative / radius
                                     - 2 * g - sp.Rational(2, 3) * radius * sp.diff(g, radius)), 0)
        pressure_average = (degree_zero_derivative / radius
                            - sp.diff(degree_two, radius) / (5 * radius)
                            - 3 * degree_two / (5 * radius ** 2))
        self.assertEqual(sp.simplify(pressure_average.subs(substitutions)
                                     - sp.Rational(4, 5) * g), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
