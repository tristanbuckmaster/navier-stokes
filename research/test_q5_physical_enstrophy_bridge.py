"""Directed arithmetic and independent Cartesian controls for the bridge."""

from fractions import Fraction as F
from math import factorial
import unittest

try:
    from .q5_physical_enstrophy_bridge import curvature_budget_from_enstrophy
except ImportError:
    from q5_physical_enstrophy_bridge import curvature_budget_from_enstrophy


class PhysicalEnstrophyBridgeChecks(unittest.TestCase):
    def test_signed_stretch_and_terminal_lower_bound(self):
        receipt = curvature_budget_from_enstrophy(F(2, 3), 4, 3, 5, F(1, 2), F(-1, 3))
        self.assertEqual(receipt["reduced_viscous_enstrophy_dissipation_upper"], F(25, 6))
        self.assertEqual(receipt["curvature_debt_integral_upper"], 175)
        for key in ("input_enclosures_validated", "same_trajectory_validated",
                    "navier_stokes_solution_constructed", "blowup_claim"):
            self.assertFalse(receipt[key])

    def test_enclosure_directions(self):
        def debt(start=5, end=1, stretch=2, mass=3, amplitude=2):
            return curvature_budget_from_enstrophy(1, mass, amplitude, start, end,
                                                  stretch)["curvature_debt_integral_upper"]
        value = debt()
        self.assertGreater(debt(start=6), value)
        self.assertLess(debt(end=2), value)
        self.assertGreater(debt(stretch=3), value)
        self.assertLess(debt(mass=4), value)
        self.assertGreater(debt(amplitude=3), value)

    def test_ns_scaling_of_integrated_source(self):
        # In reduced measures: Z scales lambda^3, M lambda^2,
        # O and integral Sigma dt scale lambda. Source integral scales lambda^2.
        scale = F(7, 5)
        original = curvature_budget_from_enstrophy(F(2, 3), 3, 2, 5, 1, 2)
        transformed = curvature_budget_from_enstrophy(
            F(2, 3), 3 * scale ** 3, 2 * scale ** 2,
            5 * scale, scale, 2 * scale)
        self.assertEqual(transformed["curvature_debt_integral_upper"],
                         scale ** 2 * original["curvature_debt_integral_upper"])

    def test_invalid_and_inconsistent_enclosures(self):
        for values in ((0, 1, 1, 1, 0, 0), (1, 0, 1, 1, 0, 0),
                       (1, 1, -1, 1, 0, 0), (1, 1, 1, -1, 0, 0),
                       (1, 1, 1, 1, -1, 0), (1, 1, 1, 1, 2, 0)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                curvature_budget_from_enstrophy(*values)
        for invalid in (True, 0.5, "1e-4"):
            with self.subTest(value=invalid), self.assertRaises(ValueError):
                curvature_budget_from_enstrophy(invalid, 1, 1, 1, 0, 0)

    def test_gaussian_norm_normalizations(self):
        # E[r^(2j)] = j! in the transverse 2D Gaussian exp(-r^2)/pi.
        # E[z^(2j)] = (2j)!/(4^j j!) for exp(-z^2)/sqrt(pi).
        radial = lambda j: F(factorial(j))
        axial = lambda j: F(factorial(2 * j), 4 ** j * factorial(j))
        energy_3 = radial(1)
        gradient_3 = (2 - 2 * radial(1) + radial(2)
                      + radial(1) * axial(1))
        delta_3 = (radial(3) + 2 * radial(2) * axial(1)
                   + radial(1) * axial(2)
                   - 10 * (radial(2) + radial(1) * axial(1)) + 25 * radial(1))
        # Divide the 3D norms by pi^(3/2), and lifted norms by pi^(5/2).
        radius_mean_5, radius_second_5 = F(5, 2), F(35, 4)
        self.assertEqual(energy_3, 1)
        self.assertEqual(gradient_3, radius_mean_5)
        self.assertEqual(delta_3, radius_second_5 - 10 * radius_mean_5 + 25)
        self.assertEqual(delta_3, F(35, 4))

    def test_cartesian_vector_laplacian_and_orthogonality(self):
        # Optional symbolic control; production has no SymPy dependency.
        import sympy as s
        x, y, z = s.symbols("x y z", real=True)
        rho = x * x + y * y
        coordinates = (x, y, z)
        for polynomial in (s.S.One, rho + 2 * z, rho * z + z ** 2):
            eta = s.exp(-(rho + z * z) / 2) * polynomial
            swirl = s.Matrix((-y * eta, x * eta, 0))
            # The radial lift adds 2 eta_r/r to the ordinary 3D scalar Laplacian.
            radial_variable = s.symbols("rho", nonnegative=True)
            lifted_eta = s.exp(-(radial_variable + z * z) / 2) * polynomial.subs(y ** 2, radial_variable - x ** 2)
            lifted_eta = s.simplify(lifted_eta)
            lifted_delta = (4 * radial_variable * s.diff(lifted_eta, radial_variable, 2)
                            + 8 * s.diff(lifted_eta, radial_variable)
                            + s.diff(lifted_eta, z, 2)).subs(radial_variable, rho)
            direct = swirl.applyfunc(lambda component: sum(s.diff(component, c, 2)
                                                           for c in coordinates))
            expected = s.Matrix((-y * lifted_delta, x * lifted_delta, 0))
            self.assertTrue(all(s.simplify(value) == 0 for value in direct - expected))
        # A smooth axisymmetric meridional test field has radial/axial Laplacian.
        factor = s.exp(-(rho + z * z))
        meridional = s.Matrix((x * z * factor, y * z * factor, rho * factor))
        delta_meridional = meridional.applyfunc(lambda component: sum(
            s.diff(component, c, 2) for c in coordinates))
        self.assertEqual(s.simplify(s.Matrix((-y, x, 0)).dot(delta_meridional)), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
