"""Independent polynomial balance checks for the weighted physical receiver."""
from fractions import Fraction as F
import unittest

try:
    from .q5_weighted_enstrophy import (
        square_variation, weighted_enstrophy_budget, check_enstrophy_picone_witness)
except ImportError:
    from q5_weighted_enstrophy import (
        square_variation, weighted_enstrophy_budget, check_enstrophy_picone_witness)


def product(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def integral(a, left=F(0), right=F(1)):
    return sum((c * (right ** (i + 1) - left ** (i + 1)) / (i + 1)
                for i, c in enumerate(a)), F(0))


class WeightedEnstrophyTests(unittest.TestCase):
    def baseline(self, **changes):
        data = dict(times=[0, F(1, 2), 1], values=[1, F(1, 2), 0],
                    initial_enstrophy_upper=1,
                    cell_enstrophy_lower=[F(1, 2), 0],
                    cell_enstrophy_upper=[1, F(1, 2)],
                    stretching_mass_upper=[0, 0], stretching_negative_caps=[0, 0])
        data.update(changes)
        return weighted_enstrophy_budget(**data)

    def test_independent_continuous_energy_balance_and_strict_improvement(self):
        # o=1-t, sigma=0, nu*d=1, phi=1-t. Direct polynomial integral=1/3.
        exact = integral(product([F(1), F(-1)], [F(1), F(-1)]))
        self.assertEqual(exact, F(1, 3))
        receipt = self.baseline()
        self.assertEqual(receipt.balance_upper, F(5, 8))
        self.assertEqual(receipt.coarse_upper, 1)
        self.assertGreaterEqual(receipt.weighted_viscous_dissipation_upper, exact)
        self.assertLess(receipt.weighted_viscous_dissipation_upper, receipt.coarse_upper)

    def test_refining_polynomial_envelopes_converges_to_actual_integral(self):
        previous = F(2)
        for n in (1, 2, 4, 8, 16, 32):
            times = [F(i, n) for i in range(n + 1)]
            values = [1 - t for t in times]
            receipt = weighted_enstrophy_budget(
                times, values, 1, values[1:], values[:-1], [0] * n, [0] * n)
            self.assertGreaterEqual(receipt.weighted_viscous_dissipation_upper, F(1, 3))
            self.assertLess(receipt.weighted_viscous_dissipation_upper, previous)
            previous = receipt.weighted_viscous_dissipation_upper
        self.assertLess(previous - F(1, 3), F(1, 32))

    def test_sign_crossing_requires_both_weight_variations(self):
        self.assertEqual(square_variation(1, -2), (F(4), F(1)))
        self.assertEqual(square_variation(-2, 1), (F(1), F(4)))
        self.assertEqual(square_variation(-2, -1), (F(0), F(3)))
        self.assertEqual(square_variation(0, 2), (F(4), F(0)))
        self.assertEqual(square_variation(2, 0), (F(0), F(4)))
        for left in map(F, range(-3, 4)):
            for right in map(F, range(-3, 4)):
                pos, neg = square_variation(left, right)
                self.assertEqual(pos - neg, right ** 2 - left ** 2)
                if left * right < 0:
                    crossing = -left / (right - left)
                    weight = product([left, right - left], [left, right - left])
                    self.assertEqual(-integral(derivative(weight), 0, crossing), neg)
                    self.assertEqual(integral(derivative(weight), crossing, 1), pos)

    def test_nonmonotone_witness_energy_identity_is_bounded(self):
        # Constant o=2, constant sigma=nu*d=3. No enstrophy derivative.
        times, values = [F(0), F(1, 3), F(2, 3), F(1)], [F(1), F(-2), F(3), F(0)]
        exact = F(0)
        for left, right in zip(values[:-1], values[1:]):
            exact += integral(product([left, right - left], [left, right - left]))
        # Each cell length 1/3 times dissipation density 3 cancels.
        result = weighted_enstrophy_budget(times, values, 2, [2] * 3, [2] * 3,
                                           [1] * 3, [0] * 3, terminal_enstrophy_lower=2)
        self.assertEqual(result.enstrophy_variation_upper, -2)
        self.assertGreaterEqual(result.weighted_viscous_dissipation_upper, exact)
        self.assertEqual(sum(result.positive_weight_variations)
                         - sum(result.negative_weight_variations), -1)

    def test_signed_stretching_needs_negative_part_information(self):
        # sigma=+1 on first half, -1 on second; signed mass is zero.
        weight = product([F(1), F(-1)], [F(1), F(-1)])
        actual_weighted_stretch = integral(weight, 0, F(1, 2)) - integral(weight, F(1, 2), 1)
        self.assertEqual(actual_weighted_stretch, F(1, 4))
        result = weighted_enstrophy_budget([0, 1], [1, 0], 1, [0], [2], [0], [F(1, 2)])
        self.assertEqual(result.weighted_stretching_upper, F(1, 2))
        self.assertGreaterEqual(result.weighted_stretching_upper, actual_weighted_stretch)

    def test_full_scalar_witness_improves_from_inconclusive_to_strict(self):
        # Hypothetical consistent energy data; not a Navier--Stokes solution.
        receipt = check_enstrophy_picone_witness(
            [0, F(1, 2), 1], [1, F(1, 2), 0], F(7, 4), 1, 1,
            1, [F(1, 2), 0], [1, F(1, 2)], [0, 0], [0, 0], [0, 0], 0)
        self.assertEqual(F(receipt["weighted_curvature_debt_upper"]), F(5, 8))
        self.assertEqual(F(receipt["strict_margin"]), F(1, 8))
        self.assertTrue(receipt["strict_margin_positive"])
        self.assertLess(F(7, 4) - (1 + 1), 0)  # Coarse debt cap has no margin.
        self.assertFalse(receipt["navier_stokes_blowup_proved"])
        self.assertFalse(receipt["same_trajectory_envelopes_verified"])
        self.assertFalse(receipt["curvature_factor_validated"])

    def test_navier_stokes_scaling_and_no_extra_cell_width_factor(self):
        scale = F(3, 2)
        original = self.baseline()
        scaled = self.baseline(
            times=[0, F(1, 2) / scale ** 2, 1 / scale ** 2],
            initial_enstrophy_upper=scale,
            cell_enstrophy_lower=[scale / 2, 0], cell_enstrophy_upper=[scale, scale / 2])
        self.assertEqual(scaled.weighted_viscous_dissipation_upper,
                         scale * original.weighted_viscous_dissipation_upper)
        base = check_enstrophy_picone_witness(
            [0, F(1, 2), 1], [1, F(1, 2), 0], 2, 1, 3,
            1, [F(1, 2), 0], [1, F(1, 2)], [0, 0], [0, 0], [0, 0], 0)
        changed = check_enstrophy_picone_witness(
            [0, F(1, 2) / scale ** 2, 1 / scale ** 2], [1, F(1, 2), 0],
            2 * scale ** 2, 1, 3 * scale,
            scale, [scale / 2, 0], [scale, scale / 2], [0, 0], [0, 0], [0, 0], 0)
        self.assertEqual(F(changed["strict_margin"]), scale ** 2 * F(base["strict_margin"]))

    def test_invalid_and_contradictory_data_fail_closed(self):
        cases = [dict(times=[0, 0, 1]), dict(values=[0, 1, 0]),
                 dict(values=[1, 1, 1]), dict(cell_enstrophy_lower=[-1, 0]),
                 dict(cell_enstrophy_upper=[F(1, 4), F(1, 2)]),
                 dict(stretching_mass_upper=[-1, 0]),
                 dict(stretching_negative_caps=[-1, 0]),
                 dict(initial_enstrophy_upper=F(1, 4)),
                 dict(terminal_enstrophy_lower=1),
                 dict(cell_enstrophy_lower=[1, 0], cell_enstrophy_upper=[2, F(1, 2)]),
                 dict(stretching_mass_upper=[-2, 0], stretching_negative_caps=[2, 0])]
        for changes in cases:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.baseline(**changes)
        # Total dissipation may be positive while the weighted balance is impossible.
        with self.assertRaisesRegex(ValueError, "nonnegative enstrophy"):
            weighted_enstrophy_budget([0, F(1, 2), 1], [1, F(1, 2), 0],
                                      1, [1, 1], [2, 2], [-F(1, 2), 0], [F(1, 2), 0])
        for value in (True, 0.5, "nan", "1e-3"):
            with self.assertRaises(ValueError):
                self.baseline(initial_enstrophy_upper=value)


if __name__ == "__main__":
    unittest.main(verbosity=2)
