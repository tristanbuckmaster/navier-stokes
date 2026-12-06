#!/usr/bin/env python3
"""Regression checks for sharp log-modulated radial Lp tail thresholds."""
import unittest


def tail_integrable(p: float, alpha: float, beta: float) -> bool:
    """Whether r^(2-p*alpha) (log r)^(-p*beta) is integrable at infinity."""
    q = p * alpha
    if q > 3:
        return True
    if q < 3:
        return False
    return p * beta > 1


class TestLogModulatedTailThreshold(unittest.TestCase):
    def test_critical_power_log_threshold(self):
        self.assertFalse(tail_integrable(3, 1, 1 / 3))
        self.assertFalse(tail_integrable(3, 1, 0))
        self.assertTrue(tail_integrable(3, 1, 1 / 3 + 1e-6))

    def test_r_minus_one_never_has_finite_energy_by_log_correction(self):
        for beta in (-3, 0, 0.1, 0.5, 2, 100):
            self.assertFalse(tail_integrable(2, 1, beta))

    def test_r_minus_one_can_be_strong_l3(self):
        self.assertFalse(tail_integrable(3, 1, 1 / 3))
        self.assertTrue(tail_integrable(3, 1, 0.5))

    def test_energy_critical_r_minus_three_halves(self):
        self.assertFalse(tail_integrable(2, 1.5, 0.5))
        self.assertTrue(tail_integrable(2, 1.5, 0.500001))

    def test_power_dominates_any_fixed_log(self):
        for beta in (-100, 0, 100):
            self.assertTrue(tail_integrable(2, 1.5001, beta))
            self.assertFalse(tail_integrable(2, 1.4999, beta))


if __name__ == "__main__":
    unittest.main(verbosity=2)
