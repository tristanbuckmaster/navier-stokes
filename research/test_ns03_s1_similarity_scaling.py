"""Exact exponent checks for NS-03-S1; not a proof of the PDE theorem."""
from fractions import Fraction
import unittest


def physical_time_lp_exponent(p):
    """Exponent for ||u(T-tau/lambda^2)||_p / ||u(T-tau)||_p."""
    return Fraction(1, 1) if p is None else Fraction(1, 1) - Fraction(3, p)


def spatial_dss_shell_lp_exponent(p):
    """Exponent for shell Lp norm of a fixed-time spatial DSS field."""
    return Fraction(-1, 1) if p is None else Fraction(3, p) - Fraction(1, 1)


def profile_tail_beta_factor(p):
    """Integral factor B(3,p-3) for integer p>3."""
    if not isinstance(p, int) or p <= 3:
        raise ValueError("p must be an integer greater than 3")
    return Fraction(2, (p - 1) * (p - 2) * (p - 3))


class SimilarityScalingTests(unittest.TestCase):
    def test_physical_lp_exponents(self):
        self.assertEqual(physical_time_lp_exponent(2), Fraction(-1, 2))
        self.assertEqual(physical_time_lp_exponent(3), Fraction(0, 1))
        self.assertEqual(physical_time_lp_exponent(6), Fraction(1, 2))
        self.assertEqual(physical_time_lp_exponent(None), Fraction(1, 1))

    def test_gradient_l2_exponent(self):
        similarity_tau_exponent = Fraction(-1, 4)
        physical_lambda_exponent = -2 * similarity_tau_exponent
        self.assertEqual(physical_lambda_exponent, Fraction(1, 2))

    def test_spatial_and_time_scalings_are_distinct(self):
        for p in (2, 3, 4, 6, 12, None):
            self.assertEqual(
                physical_time_lp_exponent(p),
                -spatial_dss_shell_lp_exponent(p),
            )

    def test_profile_tail_integrals(self):
        self.assertEqual(profile_tail_beta_factor(6), Fraction(1, 30))
        self.assertEqual(profile_tail_beta_factor(4), Fraction(1, 3))


if __name__ == "__main__":
    unittest.main()
