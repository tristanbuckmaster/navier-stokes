"""Exact corrected-observer identities, finite models and action-cap limits."""
from fractions import Fraction as F
import unittest

from signed_picone_fisher_action import (
    check_fisher_action_witness,
    conditional_first_passage_action_upper,
    demo,
    p1_fisher_geometry,
)


def add(left, right):
    n = max(len(left), len(right))
    return tuple((left[i] if i < len(left) else F(0))
                 + (right[i] if i < len(right) else F(0)) for i in range(n))


def scale(poly, value):
    return tuple(value * coefficient for coefficient in poly)


def multiply(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def derivative(poly):
    return tuple(i * poly[i] for i in range(1, len(poly))) or (F(0),)


def integral(poly, left=F(0), right=F(1)):
    return sum((F(coefficient) * (right ** (i + 1) - left ** (i + 1)) / (i + 1)
                for i, coefficient in enumerate(poly)), F(0))


def global_budget(n, cap):
    return [{"weights": [[i, 1] for i in range(n)], "upper": cap}]


def zero_source(**changes):
    inputs = dict(
        times=[0, F(1, 2), 1], signed_mass_lower=[0, 0],
        budgets=global_budget(2, 0), values=[1, F(1, 2), 0],
        initial_lower=F(5, 4), multipliers=[1],
        fisher_action_upper=F(1, 10), fisher_initial_lower=0,
        negative_masses=[0, 0])
    inputs.update(changes)
    return check_fisher_action_witness(**inputs)


class FisherActionTests(unittest.TestCase):
    def test_exact_geometry_on_nonuniform_translated_mesh(self):
        geometry = p1_fisher_geometry([2, F(5, 2), 4], [1, F(1, 2), 0])
        self.assertEqual(geometry.kinetic_cost, F(2, 3))
        self.assertEqual(geometry.cell_weight_suprema, (F(2), F(1, 3)))
        self.assertEqual(geometry.weight_supremum, 2)
        self.assertEqual(geometry.cell_square_ranges,
                         ((F(1, 4), F(1)), (F(0), F(1, 4))))
        # Integrate each affine weight directly, independently of its maximum.
        total = F(0)
        for i, (left, right) in enumerate(zip(geometry.values, geometry.values[1:])):
            width = geometry.times[i + 1] - geometry.times[i]
            slope = (right - left) / width
            total += integral((-2 * left * slope, -2 * slope * slope), 0, width)
        self.assertEqual(total, 1)

    def test_flat_cell_and_interior_derivative_jump(self):
        geometry = p1_fisher_geometry(
            [0, F(1, 2), F(3, 4), 1], [1, 1, F(1, 2), 0])
        self.assertEqual(geometry.kinetic_cost, 2)
        self.assertEqual(geometry.cell_weight_suprema, (0, 4, 2))
        self.assertEqual(geometry.weight_supremum, 4)

    def test_independent_polynomial_corrected_picone_identity(self):
        # A finite manufactured scalar continuation with nonconstant b:
        # m=1+t, b=1/3+t^2, n'=m^2+F, F=-t^2.
        m, b, phi = (F(1), F(1)), (F(1, 3), F(0), F(1)), (F(1), F(-1))
        n = add(m, b)
        source = add(derivative(n), scale(multiply(m, m), -1))
        self.assertEqual(source, (0, 0, -1))
        weight = scale(multiply(phi, derivative(phi)), -2)
        square = multiply(add(multiply(phi, m), derivative(phi)),
                          add(multiply(phi, m), derivative(phi)))
        kinetic = integral(multiply(derivative(phi), derivative(phi)))
        source_action = integral(multiply(multiply(phi, phi), source))
        correction = integral(multiply(weight, add(b, (-b[0],))))
        self.assertEqual(source_action, -F(1, 30))
        self.assertEqual(correction, F(1, 6))
        self.assertEqual(integral(square), F(1, 5))
        self.assertEqual(m[0] + integral(square), kinetic - source_action + correction)
        # Replacing m^2 by n^2 breaks the actual scalar evolution.
        self.assertNotEqual(add(multiply(n, n), source), derivative(n))

    def test_finite_manufactured_continuation_is_not_excluded(self):
        result = check_fisher_action_witness(
            [0, 1], [-F(1, 3)], global_budget(1, F(1, 3)),
            [1, 0], 1, [1], fisher_action_upper=F(2, 3),
            fisher_initial_lower=F(1, 3), negative_masses=[F(1, 3)])
        self.assertEqual(result["witness_cost"], "7/3")
        self.assertEqual(result["strict_margin"], "-4/3")
        self.assertEqual(result["conclusion"], "inconclusive")

    def test_finite_constant_m_linear_b_family_has_no_false_margin(self):
        # For every member n'=a and F=a-c^2, so these are known finite models.
        # Source integrals and negative masses are evaluated independently.
        times, values = [0, F(1, 3), 1], [1, F(2, 3), 0]
        cases = 0
        for c in (F(-1, 2), F(0), F(1, 2), F(2)):
            for d in (F(0), F(1, 3)):
                for a in (F(0), F(1, 5), F(3)):
                    source = a - c * c
                    masses = [source / 3, source * F(2, 3)]
                    negative = [max(F(0), -mass) for mass in masses]
                    result = check_fisher_action_witness(
                        times, masses, global_budget(2, sum(negative)),
                        values, c, [1], fisher_action_upper=d + a / 2,
                        fisher_initial_lower=d, negative_masses=negative)
                    self.assertLessEqual(F(result["strict_margin"]), 0)
                    cases += 1
        self.assertEqual(cases, 24)

    def test_synthetic_strict_margin_is_explicitly_conditional(self):
        result = zero_source()
        self.assertEqual(result["witness_cost"], "6/5")
        self.assertEqual(result["strict_margin"], "1/20")
        self.assertTrue(result["strict_margin_positive"])
        self.assertEqual(result["conclusion"], "conditional_scalar_noncontinuation")
        self.assertEqual(result["observer_identity"], "n=m+b; n'=m^2+F")
        self.assertEqual(result["initial_lower_applies_to"], "m(s)")
        self.assertEqual(result["source_budget_applies_to"], "complete corrected source F")
        for key in ("same_trajectory_envelopes_verified",
                    "same_trajectory_corrected_identity_verified",
                    "same_trajectory_fisher_bounds_verified",
                    "pde_realizability_of_extremizers_verified",
                    "navier_stokes_blowup_proved"):
            self.assertIs(result[key], False)

    def test_opening_lower_and_zero_action_cases(self):
        result = zero_source(fisher_initial_lower=F(1, 20))
        self.assertEqual(result["fisher_correction_upper"], "3/20")
        self.assertEqual(result["strict_margin"], "1/10")
        result = zero_source(fisher_action_upper=0)
        self.assertEqual(result["fisher_correction_upper"], "0")
        self.assertEqual(result["witness_cost"], "1")
        with self.assertRaisesRegex(ValueError, "zero action"):
            zero_source(fisher_action_upper=0, fisher_initial_lower=F(1, 100))

    def test_using_n_start_in_place_of_m_start_can_give_false_contradiction(self):
        # m=0, b=3, F=0 is a finite continuation. The bound is 71/25<3=n(0).
        # Entering n(0) would assert a false initial premise, not a PDE result.
        result = zero_source(values=[1, F(3, 5), 0], initial_lower=0,
                             fisher_action_upper=3, fisher_initial_lower=3)
        self.assertEqual(result["witness_cost"], "71/25")
        self.assertFalse(result["strict_margin_positive"])
        self.assertLess(F(result["witness_cost"]), 3)

    def test_action_cap_is_sharp_for_continuous_nonnegative_pulses(self):
        # Triangular b_epsilon vanishes at both endpoints, has fixed mass B,
        # and concentrates near the maximum of w=2(1-t).
        action, weight = F(3, 7), (F(2), F(-2))
        gaps = []
        for epsilon in (F(1, 2), F(1, 4), F(1, 8)):
            rising = (F(0), 4 * action / epsilon ** 2)
            falling = (4 * action / epsilon, -4 * action / epsilon ** 2)
            mass = (integral(rising, 0, epsilon / 2)
                    + integral(falling, epsilon / 2, epsilon))
            weighted = (integral(multiply(weight, rising), 0, epsilon / 2)
                        + integral(multiply(weight, falling), epsilon / 2, epsilon))
            self.assertEqual(mass, action)
            gap = 2 * action - weighted
            self.assertEqual(gap, action * epsilon)
            gaps.append(gap)
        self.assertTrue(all(left > right > 0 for left, right in zip(gaps, gaps[1:])))

    def test_nonnegative_b_is_a_necessary_hypothesis(self):
        # Signed b=1-2t has zero integral but positive integral(w*b)=1/3.
        b, weight = (F(1), F(-2)), (F(2), F(-2))
        self.assertEqual(integral(b), 0)
        self.assertEqual(integral(multiply(weight, b)), F(1, 3))
        self.assertGreater(integral(multiply(weight, b)), 2 * integral(b))

    def test_first_passage_constant_and_peak_dominance_requirement(self):
        self.assertEqual(conditional_first_passage_action_upper(365, F(253, 20000)),
                         F(253, 14560000))
        # Without m<=K: p=2, m=b=1, K=0 gives D'=0 but integral(b)=1.
        p, m, b, peak = F(2), F(1), F(1), F(0)
        deficit = 2 * (p - 1) * (peak - m + b)
        self.assertEqual(deficit, 0)
        self.assertGreater(b, conditional_first_passage_action_upper(p, deficit))
        info = demo()["p365_first_passage_arithmetic_only"]
        self.assertIs(info["first_passage_pde_premises_verified"], False)
        self.assertIs(info["used_in_synthetic_witness"], False)

    def test_source_dual_is_checked_and_never_trusted_as_an_opaque_number(self):
        with self.assertRaisesRegex(ValueError, "unbounded marginal"):
            zero_source(multipliers=[0])
        with self.assertRaisesRegex(ValueError, "violates a joint budget"):
            zero_source(negative_masses=[1, 0])
        result = zero_source(negative_masses=None)
        self.assertIs(result["joint_source_certificate"]["finite_optimality_certified"], False)

    def test_invalid_witness_shapes_and_exact_inputs_are_rejected(self):
        cases = (
            dict(times=[0]), dict(times=[0, 1, 1]), dict(times=[0, -1, 1]),
            dict(values=[0, F(1, 2), 0]), dict(values=[1, F(1, 2), 1]),
            dict(values=[1, -1, 0]), dict(values=[1, 2, 0]),
            dict(values=[1, 0, F(1, 2), 0], times=[0, F(1, 3), F(2, 3), 1]),
            dict(times="012"), dict(values="100"), dict(signed_mass_lower="00"),
            dict(multipliers="1"), dict(negative_masses="00"),
            dict(fisher_action_upper=-1), dict(fisher_initial_lower=-1),
            dict(fisher_action_upper=True), dict(fisher_initial_lower=0.0),
            dict(initial_lower=float("nan")), dict(initial_lower="1.25"),
        )
        for changes in cases:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                zero_source(**changes)
        for p, delta in ((1, 1), (0, 0), (2, -1), (True, 1), (2, 0.5)):
            with self.subTest(p=p, delta=delta), self.assertRaises(ValueError):
                conditional_first_passage_action_upper(p, delta)


if __name__ == "__main__":
    unittest.main()
