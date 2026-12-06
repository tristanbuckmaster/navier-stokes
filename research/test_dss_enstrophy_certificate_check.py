import unittest
from fractions import Fraction

from exact_rational_interval import RationalInterval
from dss_enstrophy_certificate_check import (
    balance_defect_contains_zero,
    enstrophy_balance_defect,
    residual_corrected_max_strain_lower_bound,
    strain_upper_bound_contradicts,
)


class DSSEnstrophyCertificateGateTests(unittest.TestCase):
    def test_exact_profile_balance_has_zero_defect(self):
        defect = enstrophy_balance_defect(
            RationalInterval(4, 4),
            RationalInterval(9, 9),
            RationalInterval(10, 10),
            RationalInterval(0, 0),
        )
        self.assertEqual((defect.lo, defect.hi), (Fraction(0), Fraction(0)))
        self.assertTrue(balance_defect_contains_zero(defect))

    def test_residual_pairing_enters_with_plus_sign_on_rhs(self):
        # 1/4*4 + 9 = 12 + (-2), so the residual-corrected defect is zero.
        defect = enstrophy_balance_defect(
            RationalInterval(4, 4),
            RationalInterval(9, 9),
            RationalInterval(12, 12),
            RationalInterval(-2, -2),
        )
        self.assertEqual((defect.lo, defect.hi), (Fraction(0), Fraction(0)))

    def test_disjoint_defect_interval_contradicts_certificate_data(self):
        defect = enstrophy_balance_defect(
            RationalInterval(4, 4),
            RationalInterval(9, 9),
            RationalInterval(8, 8),
            RationalInterval(0, 0),
        )
        self.assertEqual((defect.lo, defect.hi), (Fraction(2), Fraction(2)))
        self.assertFalse(balance_defect_contains_zero(defect))

    def test_overlapping_defect_interval_is_only_not_falsified(self):
        defect = enstrophy_balance_defect(
            RationalInterval(4, 4),
            RationalInterval(9, 9),
            RationalInterval(9, 11),
            RationalInterval(-1, 1),
        )
        self.assertEqual((defect.lo, defect.hi), (Fraction(-2), Fraction(2)))
        self.assertTrue(balance_defect_contains_zero(defect))

    def test_negative_enstrophy_enclosure_is_rejected(self):
        with self.assertRaises(ValueError):
            enstrophy_balance_defect(
                RationalInterval(-1, 4),
                RationalInterval(0, 1),
                RationalInterval(0, 1),
                RationalInterval(-1, 1),
            )

    def test_strain_lower_bound_uses_conservative_interval_endpoints(self):
        required = residual_corrected_max_strain_lower_bound(
            RationalInterval(2, 3),
            RationalInterval(4, 5),
            RationalInterval(1, 2),
        )
        self.assertEqual(required, Fraction(37, 36))

    def test_strain_upper_bound_below_required_value_is_contradiction(self):
        required = Fraction(37, 36)
        self.assertTrue(
            strain_upper_bound_contradicts(RationalInterval(0, 1), required)
        )

    def test_strain_upper_bound_above_required_value_is_not_ruled_out(self):
        required = Fraction(37, 36)
        self.assertFalse(
            strain_upper_bound_contradicts(RationalInterval(1, 2), required)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
