#!/usr/bin/env python3
"""Exact rational regression checks for DSS residual-tail scaling.

This checks algebraic consequences of a hypothesized uniform annular bound.
It does not inspect the unreleased certificate or certify a profile.
"""
from fractions import Fraction
import unittest


def rank(rows):
    """Exact row rank over Q (small matrices only)."""
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    pivots = 0
    for col in range(n):
        pivot = next((r for r in range(pivots, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivots], a[pivot] = a[pivot], a[pivots]
        q = a[pivots][col]
        a[pivots] = [x / q for x in a[pivots]]
        for r in range(m):
            if r != pivots and a[r][col]:
                q = a[r][col]
                a[r] = [x - q*y for x, y in zip(a[r], a[pivots])]
        pivots += 1
        if pivots == m:
            break
    return pivots


def phase_constraint_residual(k, zeta_scaled, active_directions):
    """Check (k-4*pi*zeta) dot alpha using p=4*pi*zeta as zeta_scaled."""
    if len(k) != len(zeta_scaled):
        raise ValueError("k and zeta dimensions differ")
    delta = [Fraction(kj) - Fraction(pj)
             for kj, pj in zip(k, zeta_scaled)]
    return [sum((d*Fraction(x) for d, x in zip(delta, a)), Fraction(0))
            for a in active_directions]


def annular_tail_exponent(beta):
    """Return time-integrability and relative-signal power in 3D."""
    beta = Fraction(beta)
    return beta > 1, Fraction(3, 2) - beta


class TestDSSTailScaling(unittest.TestCase):
    def test_pairing_exponent(self):
        # L2 residual R^(3/2-beta) times test L2 norm R^-1/2.
        self.assertEqual(Fraction(3, 2) - Fraction(1, 2), Fraction(1))
        self.assertEqual(Fraction(3, 2) - Fraction(2), Fraction(-1, 2))

    def test_time_integrability_threshold(self):
        for beta in (Fraction(3, 2), Fraction(2), Fraction(7, 4)):
            self.assertTrue(annular_tail_exponent(beta)[0])
        for beta in (Fraction(1), Fraction(3, 4)):
            self.assertFalse(annular_tail_exponent(beta)[0])

    def test_relative_signal_threshold(self):
        self.assertEqual(annular_tail_exponent(2)[1], Fraction(-1, 2))
        self.assertEqual(annular_tail_exponent(Fraction(3, 2))[1], 0)
        self.assertEqual(annular_tail_exponent(Fraction(5, 4))[1],
                         Fraction(1, 4))

    def test_affine_phase_constraint_only_on_active_span(self):
        k, p = [2, 3], [2, 3]
        full = [[1, 0], [0, 1]]
        self.assertEqual(phase_constraint_residual(k, p, full), [0, 0])
        self.assertEqual(rank(full), 2)

        k, p = [2, 3], [5, 0]
        self.assertEqual(phase_constraint_residual(k, p, [[0, 1]]),
                         [Fraction(3)])
        # A lower-dimensional active direction can annihilate nonzero delta.
        self.assertEqual(phase_constraint_residual(k, p, [[1, 1]]), [0])
        self.assertEqual(rank([[1, 1]]), 1)

    def test_dimension_validation(self):
        with self.assertRaises(ValueError):
            phase_constraint_residual([1], [1, 2], [[1]])


if __name__ == "__main__":
    unittest.main(verbosity=2)
