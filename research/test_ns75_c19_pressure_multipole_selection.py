#!/usr/bin/env python3
"""Exact modular-arithmetic checks for C19 pressure multipole selection."""
import math
import unittest


def fixed_modes(ell, order):
    return tuple(m for m in range(-ell, ell + 1) if m % order == 0)


def fixed_dimension(ell, order):
    return 1 + 2 * (ell // order)


class C19PressureMultipoleSelectionTests(unittest.TestCase):
    def test_c19_degrees_below_19_have_only_zonal_mode(self):
        for ell in range(19):
            self.assertEqual(fixed_modes(ell, 19), (0,))

    def test_first_nonaxisymmetric_c19_modes_appear_at_degree_19(self):
        self.assertEqual(fixed_modes(18, 19), (0,))
        self.assertEqual(fixed_modes(19, 19), (-19, 0, 19))
        self.assertEqual(fixed_modes(37, 19), (-19, 0, 19))

    def test_degree_38_contains_second_nonaxisymmetric_pair(self):
        self.assertEqual(fixed_modes(38, 19), (-38, -19, 0, 19, 38))

    def test_dimension_formula_for_c19_fixed_space(self):
        for ell in range(101):
            modes = fixed_modes(ell, 19)
            self.assertEqual(len(modes), fixed_dimension(ell, 19))

    def test_fixed_modes_are_exactly_multiples_of_19(self):
        for ell in range(101):
            for m in range(-ell, ell + 1):
                self.assertEqual(m in fixed_modes(ell, 19), m % 19 == 0)

    def test_independent_halfturn_refines_c19_to_c38(self):
        # 19 is odd, so 19 | m and 2 | m iff 38 | m.
        self.assertEqual(math.lcm(19, 2), 38)
        for ell in range(101):
            combined = tuple(
                m for m in fixed_modes(ell, 19) if m % 2 == 0
            )
            self.assertEqual(combined, fixed_modes(ell, 38))

    def test_c38_has_only_zonal_mode_below_degree_38(self):
        for ell in range(38):
            self.assertEqual(fixed_modes(ell, 38), (0,))

    def test_first_nonaxisymmetric_c38_modes_appear_at_degree_38(self):
        self.assertEqual(fixed_modes(37, 38), (0,))
        self.assertEqual(fixed_modes(38, 38), (-38, 0, 38))

    def test_dimension_formula_for_c38_fixed_space(self):
        for ell in range(151):
            self.assertEqual(len(fixed_modes(ell, 38)),
                             fixed_dimension(ell, 38))

    def test_pressure_moment_checks_begin_at_degree_two(self):
        # Solid harmonics of degrees zero and one have zero Hessian.
        # Degree two is the first degree where a stress-moment condition
        # can be nontrivial; its m=0 mode is C19-invariant.
        self.assertEqual(fixed_modes(2, 19), (0,))
        self.assertEqual(fixed_modes(0, 19), (0,))
        self.assertEqual(fixed_modes(1, 19), (0,))


if __name__ == "__main__":
    unittest.main()
