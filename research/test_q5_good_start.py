"""Independent exact checks for the averaged good-start scalar certificate."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import comb
import unittest

from q5_good_start import (
    MAX_INPUT_BITS, check_good_start, check_quartic_moment_ceiling,
    fisher_action_upper, log_interval,
    source_kernel, source_kernel_max,
)
from q5_curvature_debt import weighted_square_receipt


def monomial_integral(power, left, right):
    return (right ** (power + 1) - left ** (power + 1)) / (power + 1)


def kernel_monomial_integral(horizon, window, power):
    """Integrate the explicit piecewise polynomial K(t)*t**power exactly."""
    left = (monomial_integral(power + 1, F(0), window)
            - monomial_integral(power + 2, F(0), window) / horizon)
    right = window / (horizon * (horizon - window)) * (
        horizon ** 2 * monomial_integral(power, window, horizon)
        - 2 * horizon * monomial_integral(power + 1, window, horizon)
        + monomial_integral(power + 2, window, horizon))
    return left + right


def nested_monomial_integral(horizon, window, power):
    """Independent double-integral expansion, without evaluating K.

    Set t=s+x, h=T-s, expand (s+x)^r, and integrate x first:
    integral_0^h (h-x)^2*x^k/h^2 dx=2*h^(k+1)/((k+1)(k+2)(k+3)).
    Then expand h^(k+1) and integrate the resulting polynomial in s.
    """
    total = F(0)
    for k in range(power + 1):
        outer = F(2 * comb(power, k), (k + 1) * (k + 2) * (k + 3))
        for j in range(k + 2):
            coefficient = outer * comb(k + 1, j) * (-1) ** j * horizon ** (k + 1 - j)
            total += coefficient * window ** (power - k + j + 1) / (power - k + j + 1)
    return total


def j_monomial_integral(horizon, window, power):
    """Integrate J(t)*t**power independently from its two linear pieces."""
    return (monomial_integral(power + 1, F(0), window) / horizon
            + window / (horizon * (horizon - window))
            * (horizon * monomial_integral(power, window, horizon)
               - monomial_integral(power + 1, window, horizon)))


class GoodStartTests(unittest.TestCase):
    def test_independent_fubini_monomial_source_audit(self):
        count = 0
        for horizon in (F(1), F(7, 3), F(2, 5)):
            for fraction in (F(1, 5), F(1, 2), F(4, 5)):
                window = horizon * fraction
                for power in range(7):
                    self.assertEqual(kernel_monomial_integral(horizon, window, power),
                                     nested_monomial_integral(horizon, window, power))
                    count += 1
        self.assertEqual(count, 63)

    def test_kernel_global_maximum_and_attainment(self):
        for horizon in (F(1), F(3, 2), F(7, 5)):
            for fraction in (F(1, 5), F(1, 2), F(4, 5)):
                window = fraction * horizon
                peak_time = min(window, horizon / 2)
                expected = (window * (horizon - window) / horizon
                            if window <= horizon / 2 else horizon / 4)
                self.assertEqual(source_kernel_max(horizon, window), expected)
                self.assertEqual(source_kernel(horizon, window, peak_time), expected)
                for k in range(101):
                    self.assertLessEqual(source_kernel(horizon, window, horizon * F(k, 100)), expected)

    def test_source_cell_maxima_include_kink_and_vertex(self):
        self.assertEqual(source_kernel_max(1, F(1, 4), 0, F(1, 2)), F(3, 16))
        self.assertEqual(source_kernel_max(1, F(3, 4), F(1, 4), F(2, 3)), F(1, 4))
        self.assertEqual(source_kernel_max(1, F(1, 2), F(3, 4), 1), F(1, 16))
        self.assertEqual(source_kernel(1, F(1, 2), 0), 0)
        self.assertEqual(source_kernel(1, F(1, 2), 1), 0)

    def test_exact_log_interval_range_reduction_and_nesting(self):
        self.assertEqual(log_interval(1), (F(0), F(0)))
        lo2, hi2 = log_interval(2, 3)
        self.assertEqual(log_interval(2 ** 40, 3), (40 * lo2, 40 * hi2))
        with localcontext() as ctx:
            ctx.prec = 90
            for value in (F(1), F(17, 16), F(3, 2), F(2), F(8, 3), F(1000), F(2 ** 80 + 1)):
                previous = log_interval(value, 1)
                reference = (Decimal(value.numerator) / Decimal(value.denominator)).ln()
                for terms in (2, 4, 8, 12):
                    current = log_interval(value, terms)
                    self.assertGreaterEqual(current[0], previous[0])
                    self.assertLessEqual(current[1], previous[1])
                    self.assertLessEqual(Decimal(current[0].numerator) / Decimal(current[0].denominator), reference)
                    self.assertGreaterEqual(Decimal(current[1].numerator) / Decimal(current[1].denominator), reference)
                    previous = current
        # A small fully rational threshold suffices for the synthetic certificate.
        self.assertLess(log_interval(2, 2)[1], F(7, 10))
        for value in (F(1, 2), F(2, 3), F(1, 1000)):
            lo, hi = log_interval(1 / value, 8)
            self.assertEqual(log_interval(value, 8), (-hi, -lo))

    def test_averaged_good_start_exceeds_uniform_selection_fixture(self):
        receipt = check_good_start(1, F(1, 2), 1, F(1, 4), [0, 1], [0], 2)
        self.assertTrue(receipt.strict_margin_positive)
        self.assertGreater(receipt.margin_lower, F(1, 20))
        # (sqrt(2)-1)^2 < 1/4 follows from 11/8<sqrt(2).
        self.assertLess(F(11, 8) ** 2, 2)
        self.assertEqual(receipt.as_dict()["conclusion"], "conditional_scalar_noncontinuation")
        self.assertFalse(receipt.as_dict()["same_trajectory_bounds_verified"])
        self.assertFalse(receipt.as_dict()["navier_stokes_blowup_proved"])

    def test_localized_source_budget_and_no_cell_width_factor(self):
        localized = check_good_start(1, F(1, 2), 1, F(1, 8),
                                     [0, F(3, 4), 1], [0, 1], 3)
        collapsed = check_good_start(1, F(1, 2), 1, F(1, 8), [0, 1], [1], 3)
        self.assertEqual(localized.adverse_source_cost_upper, F(1, 16))
        self.assertEqual(collapsed.adverse_source_cost_upper, F(1, 4))
        self.assertTrue(localized.strict_margin_positive)
        self.assertFalse(collapsed.strict_margin_positive)

    def test_observer_explicit_fisher_conversion(self):
        p, nu, q = F(365), F(1, 20), F(461725, 7280000)
        self.assertEqual(fisher_action_upper(p, nu, q), F(253, 14560000))
        self.assertEqual(fisher_action_upper(4, 0, q), 0)
        self.assertNotEqual(fisher_action_upper(4, nu, q), fisher_action_upper(p, nu, q))

    def test_time_scaling_preserves_dimensionless_receipt(self):
        # t_new=c*t: m,b scale as 1/c; F as 1/c^2; source masses as 1/c.
        original = check_good_start(1, F(1, 3), F(7, 9), F(1, 7),
                                    [0, F(2, 3), 1], [F(1, 4), F(1, 6)], 5)
        factor = F(7, 2)
        scaled = check_good_start(factor, factor / 3, F(7, 9), F(1, 7),
                                  [0, factor * F(2, 3), factor],
                                  [F(1, 4) / factor, F(1, 6) / factor], 5)
        self.assertEqual(original.margin_lower, scaled.margin_lower)
        self.assertEqual(original.adverse_source_cost_upper, scaled.adverse_source_cost_upper)

    def test_finite_negative_a_trajectory_is_not_rejected(self):
        # a=-b0, m=0, F=0 satisfies a'=0>=a^2+2*b0*a=-b0^2.
        for b0 in (F(0), F(1, 4), F(100)):
            receipt = check_good_start(1, F(3, 4), 0, F(3, 4) * b0, [0, 1], [0])
            self.assertFalse(receipt.strict_margin_positive)
        # a=m=1/(2-t), b=F=0 is finite on [0,1]; delta/2 is a valid
        # lower bound for integral_0^delta m, and must not trigger the test.
        receipt = check_good_start(1, F(1, 2), F(1, 4), 0, [0, 1], [0])
        self.assertFalse(receipt.strict_margin_positive)

    def test_reject_invalid_bounds_and_ambiguous_numeric_inputs(self):
        bad_calls = [
            lambda: log_interval(0), lambda: log_interval(-1), lambda: log_interval(2, True),
            lambda: log_interval(2, 0), lambda: log_interval(2, 129),
            lambda: log_interval(F(2 ** (MAX_INPUT_BITS + 1))),
            lambda: source_kernel(1, 0, 0), lambda: source_kernel(1, 1, 0),
            lambda: source_kernel(1, F(1, 2), F(3, 2)),
            lambda: source_kernel_max(1, F(1, 2), F(3, 4), F(1, 4)),
            lambda: fisher_action_upper(1, 1, 1),
            lambda: fisher_action_upper(2, -1, 1),
            lambda: check_good_start(1.0, F(1, 2), 1, 0, [0, 1], [0]),
            lambda: check_good_start(1, F(1, 2), True, 0, [0, 1], [0]),
            lambda: check_good_start(1, F(1, 2), 1, -1, [0, 1], [0]),
            lambda: check_good_start(1, F(1, 2), 1, 0, [0, 1], [-1]),
            lambda: check_good_start(1, F(1, 2), 1, 0, [0, F(1, 2)], [0]),
            lambda: check_good_start(1, F(1, 2), 1, 0, [0, 0, 1], [0, 0]),
            lambda: check_good_start(1, F(1, 2), 1, 0, [0, 1], []),
        ]
        for call in bad_calls:
            with self.assertRaises(ValueError):
                call()

    def test_quartic_defect_identity_on_polynomial_histories(self):
        # This checker integrates the K and J pieces; it does not use the
        # production envelope adapter. The kinetic log cancels on both sides.
        histories = ([F(1)], [F(-2), F(3)], [F(1, 3), F(-2, 5), F(7, 4)])
        for horizon in (F(1), F(7, 3)):
            for delta in (horizon / 4, horizon / 2, horizon * F(3, 4)):
                for coefficients in histories:
                    m_integral = sum((a * monomial_integral(k, F(0), delta)
                                      for k, a in enumerate(coefficients)), F(0))
                    derivative_integral = sum((k * a * kernel_monomial_integral(horizon, delta, k - 1)
                                               for k, a in enumerate(coefficients) if k), F(0))
                    j_m = sum((a * j_monomial_integral(horizon, delta, k)
                               for k, a in enumerate(coefficients)), F(0))
                    k_m2 = sum((a * b * kernel_monomial_integral(horizon, delta, i + j)
                                for i, a in enumerate(coefficients)
                                for j, b in enumerate(coefficients)), F(0))
                    self.assertEqual(m_integral + derivative_integral, 2 * j_m)
                    # P=m'-m²+C-R, with nonnegative constant C,R.
                    k_one = kernel_monomial_integral(horizon, delta, 0)
                    c, residual = F(3, 7), F(2, 9)
                    k_p = derivative_integral - k_m2 + (c - residual) * k_one
                    nu, q = F(1, 5), F(4, 3)
                    growth_log = 6 * m_integral - 3 * nu * q * delta
                    defect_without_log = k_m2 - 2 * j_m
                    self.assertEqual(growth_log / 6 + nu * q * delta / 2
                                     + k_p + residual * k_one + defect_without_log,
                                     c * k_one)

    def test_quartic_finite_riccati_histories_and_growth_threshold(self):
        horizon, delta = F(1), F(1, 2)
        for n in range(1, 21):
            c = horizon + F(1, n)
            ratio = (c / (c - delta)) ** 6
            receipt = check_quartic_moment_ceiling(horizon, delta, ratio, 0, 0,
                                                  [0, 1], [0], [0], [0], 10)
            self.assertFalse(receipt.strict_margin_positive)
            self.assertLess(ratio, 64)
        above = check_quartic_moment_ceiling(horizon, delta, 128, 0, 0,
                                             [0, 1], [0], [0], [0], 6)
        self.assertTrue(above.strict_margin_positive)
        self.assertGreater(above.margin_lower, F(1, 10))
        self.assertFalse(above.as_dict()["navier_stokes_blowup_proved"])
        self.assertFalse(above.as_dict()["same_trajectory_bounds_verified"])

    def test_quartic_preserves_localized_signed_pressure_and_curvature(self):
        receipt = check_quartic_moment_ceiling(1, F(1, 2), 64, F(1, 20), 0,
                    [0, F(1, 4), F(1, 2), F(3, 4), 1],
                    [0, F(1, 2), 0, 0], [0, 0, 0, 0], [0, 0, 0, 7], 5)
        self.assertEqual(receipt.pressure_credit_lower, F(3, 32))
        self.assertEqual(receipt.curvature_debt_upper, F(1, 64))
        self.assertTrue(receipt.strict_margin_positive)
        self.assertGreater(receipt.margin_lower, F(3, 40))
        collapsed = check_quartic_moment_ceiling(1, F(1, 2), 64, F(1, 20), 0,
                    [0, 1], [F(1, 2)], [0], [7], 5)
        self.assertEqual(collapsed.pressure_credit_lower, 0)
        self.assertFalse(collapsed.strict_margin_positive)

    def test_quartic_fisher_is_lower_credit_and_gaussian_uncertainty(self):
        zero = check_quartic_moment_ceiling(1, F(1, 2), 1, 1, 0, [0, 1], [0], [0], [0])
        positive = check_quartic_moment_ceiling(1, F(1, 2), 1, 1, 3, [0, 1], [0], [0], [0])
        self.assertEqual(positive.margin_lower - zero.margin_lower, F(3, 2))
        for alpha in (F(1, 7), F(1), F(9, 2)):
            q, second_moment = 5 * alpha, F(5) / (4 * alpha)
            self.assertEqual(q * second_moment, F(25, 4))
        for rates in ((F(1),) * 5, (F(1), F(2), F(3), F(4), F(5))):
            q = sum(rates)
            second_moment = sum(F(1) / (4 * rate) for rate in rates)
            self.assertGreaterEqual(q * second_moment, F(25, 4))

    def test_pure_swirl_launch_curvature_cancels(self):
        for curvature in ((F(1), F(3)), (F(-3), F(2)), (F(5), F(5))):
            result = weighted_square_receipt([F(1), F(2)], [0, 0], curvature)
            self.assertEqual(result["positive_square"], result["curvature_debt"])
            self.assertEqual(result["absorbed_source"], 0)
            nu, q = F(1, 20), F(5, 3)
            self.assertLess(-3 * nu * q, 0)

    def test_quartic_rejects_missing_horizon_or_wrong_bound_signs(self):
        default = dict(horizon=1, start_window=F(1, 2), moment_ratio_lower=2,
                       viscosity=1, fisher_integral_lower=0, source_times=[0, 1],
                       pressure_signed_masses=[0], pressure_negative_caps=[0],
                       curvature_variance_masses=[0])
        invalid = ({"moment_ratio_lower": 0}, {"moment_ratio_lower": 1.5},
                   {"viscosity": -1}, {"fisher_integral_lower": -1},
                   {"source_times": [0, F(3, 4)]}, {"source_times": [0, 0, 1]},
                   {"pressure_signed_masses": []}, {"pressure_negative_caps": [-1]},
                   {"curvature_variance_masses": [-1]}, {"pressure_negative_caps": [True]})
        for change in invalid:
            with self.assertRaises(ValueError):
                check_quartic_moment_ceiling(**(default | change))


if __name__ == "__main__":
    unittest.main()
