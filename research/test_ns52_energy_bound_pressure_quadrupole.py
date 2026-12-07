"""Exact-rational checks for the PSD stress quadrupole energy bound."""
from fractions import Fraction as Q
import unittest


def numerator(eigenvalues, omega):
    trace = sum(eigenvalues)
    rayleigh = sum(eigenvalues[i] * omega[i] ** 2 for i in range(3))
    return 3 * rayleigh - trace


class EnergyBoundQuadrupoleTests(unittest.TestCase):
    def test_psd_extremizer_attains_universal_bound(self):
        S = (Q(7), Q(0), Q(0))
        omega = (Q(1), Q(0), Q(0))
        self.assertEqual(numerator(S, omega), Q(14))
        self.assertEqual(2 * sum(S), Q(14))

    def test_isotropic_integrated_stress_has_zero_quadrupole(self):
        for m in (Q(1), Q(2, 3), Q(5)):
            S = (m, m, m)
            for omega in ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(3, 5), Q(4, 5), Q(0))):
                self.assertEqual(numerator(S, omega), 0)

    def test_bound_for_rational_psd_tensors_and_unit_directions(self):
        tensors = ((Q(1), Q(2), Q(3)), (Q(0), Q(4), Q(7)), (Q(2, 3), Q(5, 3), Q(8, 3)), (Q(9), Q(1), Q(1)))
        directions = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(3, 5), Q(4, 5), Q(0)), (Q(1, 3), Q(2, 3), Q(2, 3)))
        for S in tensors:
            bound = 2 * sum(S)
            for omega in directions:
                self.assertLessEqual(abs(numerator(S, omega)), bound)

    def test_energy_normalization_gives_E_over_pi_r3(self):
        trace = Q(12)  # ||u||_2^2 = 2E
        energy = trace / 2
        numerator_bound = 2 * trace
        pressure_coefficient_bound = numerator_bound / (4 * 1)  # factor 4*pi*r^3; pi omitted
        self.assertEqual(pressure_coefficient_bound, energy)


if __name__ == "__main__":
    unittest.main()
