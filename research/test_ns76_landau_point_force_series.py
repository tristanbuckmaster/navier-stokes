"""Exact-rational enclosures for the Landau point-force series."""
from fractions import Fraction as Q
import unittest


def coefficient(n: int) -> Q:
    if n < 1:
        raise ValueError("n must be positive")
    return Q(4, 3) - Q(1, 2 * n + 1)


def partial_sum(x: Q, N: int) -> Q:
    if not Q(0) < x < Q(1) or N < 0:
        raise ValueError("require 0 < x < 1 and N >= 0")
    return sum((coefficient(n) * x ** (2 * n - 1) for n in range(1, N + 1)), Q(0))


def tail_bounds(x: Q, N: int) -> tuple[Q, Q]:
    if not Q(0) < x < Q(1) or N < 0:
        raise ValueError("require 0 < x < 1 and N >= 0")
    power = x ** (2 * N + 1)
    return coefficient(N + 1) * power, Q(4, 3) * power / (1 - x * x)


class LandauForceSeriesTests(unittest.TestCase):
    def test_coefficients_positive_and_increasing(self):
        values = [coefficient(n) for n in range(1, 257)]
        self.assertEqual(values[0], Q(1))
        self.assertTrue(all(v > 0 for v in values))
        self.assertTrue(all(a < b for a, b in zip(values, values[1:])))
        self.assertTrue(all(v < Q(4, 3) for v in values))

    def test_first_four_coefficients(self):
        self.assertEqual([coefficient(n) for n in range(1, 5)],
                         [Q(1), Q(17, 15), Q(25, 21), Q(11, 9)])

    def test_positive_partial_sums_and_global_bounds(self):
        for x in (Q(1, 5), Q(1, 2), Q(2, 3), Q(3, 4), Q(9, 10), Q(99, 100)):
            lower, upper = x, Q(4, 3) * x / (1 - x * x)
            for N in (1, 2, 5, 10, 32, 100):
                s = partial_sum(x, N)
                self.assertGreater(s, 0)
                self.assertGreaterEqual(s, lower)
                self.assertLess(s, upper)

    def test_exact_two_sided_tail_enclosures(self):
        for x in (Q(1, 7), Q(2, 5), Q(3, 4), Q(19, 20)):
            for N in (0, 1, 2, 7, 20, 64):
                lo, hi = tail_bounds(x, N)
                self.assertGreater(lo, 0)
                self.assertLessEqual(lo, hi)
                # The first omitted term is the lower certificate; replacing
                # every later coefficient by 4/3 gives the geometric upper.
                self.assertEqual(lo, coefficient(N + 1) * x ** (2 * N + 1))
                self.assertEqual(hi, Q(4, 3) * x ** (2 * N + 1) / (1 - x * x))

    def test_partial_sums_monotone_in_truncation(self):
        for x in (Q(1, 4), Q(1, 2), Q(4, 5)):
            sums = [partial_sum(x, N) for N in range(0, 40)]
            self.assertTrue(all(a < b for a, b in zip(sums, sums[1:])))

    def test_invalid_domains_fail_closed(self):
        for x in (Q(0), Q(1), Q(-1, 2), Q(3, 2)):
            with self.assertRaises(ValueError):
                partial_sum(x, 2)
        with self.assertRaises(ValueError):
            coefficient(0)
        with self.assertRaises(ValueError):
            tail_bounds(Q(1, 2), -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
