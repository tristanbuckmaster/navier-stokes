#!/usr/bin/env python3
"""Exact-rational regression for the degreewise unitary-Floquet gap theorem."""
from fractions import Fraction as F
import unittest


def phase_distance(alpha):
    alpha = alpha % 1
    return min(alpha, 1 - alpha)


def degree_gap(omega, phases):
    if not phases:
        raise ValueError("a spherical-harmonic block must have an eigenphase")
    candidates = []
    for alpha in phases:
        distance = phase_distance(alpha)
        candidates.append(F(1) if distance == 0 else distance)
    return omega * min(candidates)


def q_value_ratio_sq(ell, lam, sigma=1):
    if lam == 0:
        raise ValueError("zero Floquet mode is a compatibility/gauge mode")
    L = F(1 + ell * (ell + 1))
    a = F(2 * ell + 1)
    return L**sigma / (lam * lam * (a * a + lam * lam))


def q_prime_ratio_sq(ell, lam, sigma=1):
    L = F(1 + ell * (ell + 1))
    a = F(2 * ell + 1)
    return L**sigma / (a * a + lam * lam)


def q_value_gap_bound_sq(ell, delta, sigma=1):
    L = F(1 + ell * (ell + 1))
    a = F(2 * ell + 1)
    return L**sigma / (delta * delta * (a * a + delta * delta))


def q_prime_gap_bound_sq(ell, delta, sigma=1):
    L = F(1 + ell * (ell + 1))
    a = F(2 * ell + 1)
    return L**sigma / (a * a + delta * delta)


class UnitaryMonodromyGapTests(unittest.TestCase):
    def test_degree_gap_is_exact_minimum_nonzero_frequency(self):
        omega = F(3, 2)
        phases = [F(0), F(1, 7), F(1, 3), F(1, 2), F(5, 6)]
        delta = degree_gap(omega, phases)
        observed = min(
            abs(omega * (n + alpha))
            for alpha in phases
            for n in range(-3, 4)
            if omega * (n + alpha) != 0
        )
        self.assertEqual(delta, observed)

    def test_exact_value_and_derivative_bounds(self):
        phase_pool = [F(0), F(1, 7), F(1, 3), F(1, 2), F(5, 6)]
        for omega in (F(1, 5), F(1), F(2)):
            for ell in range(0, 24):
                phases = phase_pool[: min(2 * ell + 1, len(phase_pool))]
                delta = degree_gap(omega, phases)
                for alpha in phases:
                    for n in range(-5, 6):
                        lam = omega * (n + alpha)
                        if lam == 0:
                            continue
                        for sigma in (0, 1):
                            self.assertLessEqual(
                                q_value_ratio_sq(ell, lam, sigma),
                                q_value_gap_bound_sq(ell, delta, sigma),
                            )
                            self.assertLessEqual(
                                q_prime_ratio_sq(ell, lam, sigma),
                                q_prime_gap_bound_sq(ell, delta, sigma),
                            )

    def test_gap_mode_attains_degreewise_bound(self):
        omega = F(4, 3)
        cases = [
            ([F(0)], F(1)),
            ([F(1, 7), F(1, 3)], F(1, 7)),
            ([F(5, 6), F(1, 4)], F(1, 6)),
            ([F(1, 2), F(1, 5)], F(1, 5)),
        ]
        for phases, expected_distance in cases:
            delta = degree_gap(omega, phases)
            self.assertEqual(delta, omega * expected_distance)
            alpha = min(phases, key=lambda a: F(1) if phase_distance(a) == 0 else phase_distance(a))
            if alpha % 1 == 0:
                n = 1
            elif phase_distance(alpha) == alpha % 1:
                n = 0
            else:
                n = -1
            lam = omega * (n + alpha)
            self.assertEqual(abs(lam), delta)
            self.assertEqual(
                q_value_ratio_sq(3, lam),
                q_value_gap_bound_sq(3, delta),
            )

    def test_periodic_identity_reduces_to_known_pressure_value_constant(self):
        omega = F(1)
        for ell in range(0, 300):
            delta = degree_gap(omega, [F(0)])
            self.assertEqual(delta, omega)
            value_sq = q_value_gap_bound_sq(ell, delta, sigma=1)
            known_sq = max(
                F(1, 1) / (omega * omega * (1 + omega * omega)),
                F(1, 4) / (omega * omega),
            )
            self.assertLessEqual(value_sq, known_sq)
        self.assertEqual(
            q_value_gap_bound_sq(0, omega, sigma=1),
            F(1, 2),
        )

    def test_rational_rotation_has_omega_over_q_gap(self):
        omega = F(5, 4)
        for q in (2, 3, 4, 5, 7):
            for p in range(1, q):
                if any(p % d == 0 and q % d == 0 for d in range(2, q + 1)):
                    continue
                for ell in range(1, q + 4):
                    phases = [F(m * p, q) % 1 for m in range(-ell, ell + 1)]
                    delta = degree_gap(omega, phases)
                    self.assertGreaterEqual(delta, omega / q)
                    if ell >= q - 1:
                        self.assertEqual(delta, omega / q)

    def test_arbitrary_degree_zero_phase_invalidates_identity_constant(self):
        omega = F(1)
        alpha0 = F(1, 1000)
        delta0 = degree_gap(omega, [alpha0])
        self.assertEqual(delta0, F(1, 1000))
        actual_derivative_sq = q_prime_ratio_sq(0, delta0, sigma=1)
        identity_twist_constant_sq = max(F(1, 2), F(1, 3))
        self.assertGreater(actual_derivative_sq, identity_twist_constant_sq)
        actual_value_sq = q_value_ratio_sq(0, delta0, sigma=1)
        self.assertGreater(actual_value_sq, F(999000))

    def test_zero_frequency_requires_compatibility_and_is_removed(self):
        omega = F(7, 3)
        self.assertEqual(degree_gap(omega, [F(0)]), omega)
        with self.assertRaises(ValueError):
            q_value_ratio_sq(0, F(0))
        with self.assertRaises(ValueError):
            q_value_ratio_sq(2, F(0))

    def test_source_restricted_phase_list_can_only_improve_the_gap(self):
        omega = F(2)
        all_phases = [F(0), F(1, 100), F(1, 3)]
        active_phases = [F(0), F(1, 3)]
        self.assertLessEqual(
            degree_gap(omega, all_phases),
            degree_gap(omega, active_phases),
        )


if __name__ == "__main__":
    unittest.main()
