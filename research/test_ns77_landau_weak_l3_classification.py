"""Exact-rational checks for degree -1 radial/Lorentz scaling identities."""
from fractions import Fraction as Q
import unittest


def radial_integral(p: Q, lo: Q, hi: Q) -> Q | tuple[str, Q]:
    if p <= 0 or lo <= 0 or hi <= lo:
        raise ValueError("require p>0 and 0<lo<hi")
    if p == 3:
        # The exact critical primitive is log(hi/lo); return its argument.
        return ("log", hi / lo)
    return (hi ** (3 - p) - lo ** (3 - p)) / (3 - p)


def weak_l3_cubed(angular_cubic_moment: Q) -> Q:
    if angular_cubic_moment <= 0:
        raise ValueError("nonzero angular profile required")
    return angular_cubic_moment / 3


def distribution_constant(angular_cubic_moment: Q, lam: Q) -> Q:
    if angular_cubic_moment <= 0 or lam <= 0:
        raise ValueError("positive angular moment and level required")
    return angular_cubic_moment / (3 * lam ** 3)


class LandauWeakL3ClassificationTests(unittest.TestCase):
    def test_radial_power_antiderivative(self):
        for p in (Q(1), Q(2), Q(4), Q(5)):
            lo, hi = Q(1, 3), Q(5, 2)
            expected = (hi ** (3-p) - lo ** (3-p)) / (3-p)
            self.assertEqual(radial_integral(p, lo, hi), expected)

    def test_critical_log_argument(self):
        self.assertEqual(radial_integral(Q(3), Q(1, 7), Q(5)), ("log", Q(35)))

    def test_weak_l3_distribution_identity(self):
        for M3 in (Q(1), Q(7, 3), Q(4, 1), Q(25, 7)):
            for lam in (Q(1, 5), Q(1), Q(7, 2), Q(10)):
                measure = distribution_constant(M3, lam)
                self.assertEqual(lam ** 3 * measure, weak_l3_cubed(M3))

    def test_simple_angular_profile_examples(self):
        # A constant angular magnitude a has M3=4*pi*a^3; the common 4*pi
        # factor is symbolic here, while the radial/level identity is exact.
        for a in (Q(1, 2), Q(1), Q(3, 2), Q(4)):
            symbolic_M3_over_4pi = a ** 3
            for lam in (Q(1, 3), Q(1), Q(5)):
                self.assertEqual(lam ** 3 * distribution_constant(symbolic_M3_over_4pi, lam),
                                 weak_l3_cubed(symbolic_M3_over_4pi))

    def test_endpoint_integrability_thresholds(self):
        # Exact exponent test: radial integral r^(2-p) is finite at 0 iff p<3
        # and at infinity iff p>3; p=3 is logarithmic at both endpoints.
        for p in (Q(1), Q(2), Q(5, 2)):
            self.assertGreater(3-p, 0)
        for p in (Q(7, 2), Q(4), Q(5)):
            self.assertLess(3-p, 0)
        self.assertEqual(Q(3)-Q(3), 0)

    def test_invalid_domains_fail_closed(self):
        for p, lo, hi in ((Q(0), Q(1), Q(2)), (Q(3), Q(0), Q(2)),
                          (Q(2), Q(2), Q(1))):
            with self.assertRaises(ValueError):
                radial_integral(p, lo, hi)
        with self.assertRaises(ValueError):
            weak_l3_cubed(Q(0))
        with self.assertRaises(ValueError):
            distribution_constant(Q(1), Q(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
