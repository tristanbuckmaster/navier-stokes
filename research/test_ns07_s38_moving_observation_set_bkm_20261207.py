#!/usr/bin/env python3
"""Exact-rational regression for the moving-observation BKM inequality."""
from fractions import Fraction as F
from math import isqrt
import unittest


def sqrt_exact(value):
    value = F(value)
    if value < 0:
        raise ValueError("negative square root")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        raise ValueError("test data must have an exact rational square root")
    return F(n, d)


def moving_window_bound(volumes, profile_l2, error_grad):
    if not (len(volumes) == len(profile_l2) == len(error_grad)) or not volumes:
        raise ValueError("nonempty arrays of equal length required")
    if any(F(m) <= 0 for m in volumes):
        raise ValueError("observation volumes must be positive")
    if any(F(x) < 0 for x in profile_l2) or any(F(x) < 0 for x in error_grad):
        raise ValueError("norm data must be nonnegative")
    weighted_profile = sum(
        (F(f) / sqrt_exact(F(m)) for m, f in zip(volumes, profile_l2)),
        F(0),
    )
    inverse_volume = sum((F(1, 1) / F(m) for m in volumes), F(0))
    error_energy = sum((F(e) ** 2 for e in error_grad), F(0))
    deficit = weighted_profile - sqrt_exact(inverse_volume * error_energy)
    return max(F(0), deficit)


class MovingObservationBKMTests(unittest.TestCase):
    def test_fixed_window_reduces_to_fixed_set_barrier(self):
        volumes = [F(4)] * 4
        profile = [F(2)] * 4
        error = [F(1)] * 4
        got = moving_window_bound(volumes, profile, error)
        fixed = (sum(profile) - sqrt_exact(F(4) * sum(F(x) ** 2 for x in error))) / F(2)
        self.assertEqual(got, fixed)
        self.assertEqual(got, F(2))

    def test_variable_volume_window(self):
        volumes = [F(1), F(4), F(4), F(1)]
        profile = [F(4)] * 4
        error = [F(1), F(1, 2), F(1, 2), F(1)]
        self.assertEqual(moving_window_bound(volumes, profile, error), F(19, 2))

    def test_volume_preserving_motion_keeps_original_floor(self):
        volumes = [F(9)] * 4
        profile = [F(3), F(6), F(3), F(6)]
        error = [F(1), F(1), F(1), F(1)]
        got = moving_window_bound(volumes, profile, error)
        fixed = (sum(profile) - sqrt_exact(F(4) * sum(F(x) ** 2 for x in error))) / F(3)
        self.assertEqual(got, fixed)

    def test_cauchy_threshold_is_sharp(self):
        volumes = [F(1), F(4), F(4), F(1)]
        rho = [F(1), F(1, 2), F(1, 2), F(1)]
        self.assertEqual(moving_window_bound(volumes, rho, rho), F(0))

    def test_monotonicity(self):
        volumes = [F(1), F(4), F(4), F(1)]
        profile = [F(4)] * 4
        error = [F(1), F(1, 2), F(1, 2), F(1)]
        base = moving_window_bound(volumes, profile, error)
        stronger_profile = moving_window_bound(volumes, [F(5)] * 4, error)
        larger_error = moving_window_bound(volumes, profile, [F(2), F(1), F(1), F(2)])
        self.assertGreaterEqual(stronger_profile, base)
        self.assertLessEqual(larger_error, base)

    def test_uniform_volume_bounds_corollary(self):
        volumes = [F(1), F(4), F(4), F(1)]
        profile = [F(1)] * 4
        time = F(4)
        alpha = sum(
            (F(f) / sqrt_exact(F(m)) for m, f in zip(volumes, profile)),
            F(0),
        ) / time
        beta = sum((F(1) / F(m) for m in volumes), F(0)) / time
        exact_floor = alpha * alpha / beta
        a = sum(profile) / time
        coarse_floor = min(volumes) * a * a / max(volumes)
        self.assertEqual(exact_floor, F(9, 10))
        self.assertGreaterEqual(exact_floor, coarse_floor)
        self.assertEqual(coarse_floor, F(1, 4))

    def test_rejects_zero_volume_and_shape_mismatch(self):
        with self.assertRaises(ValueError):
            moving_window_bound([F(0)], [F(1)], [F(1)])
        with self.assertRaises(ValueError):
            moving_window_bound([F(1)], [], [F(1)])


if __name__ == "__main__":
    unittest.main()
