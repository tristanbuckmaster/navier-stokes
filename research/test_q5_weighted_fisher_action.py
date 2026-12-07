"""Exact spatial identities and lower-action controls, not PDE certificates."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
import unittest

from q5_good_start import check_quartic_moment_ceiling, log_interval
from q5_optimal_geometric_fisher import optimal_geometric_fisher_action
from q5_weighted_fisher_action import weighted_geometric_fisher_action


def dec(value):
    value = F(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


def multiply(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


class WeightedFisherTests(unittest.TestCase):
    def test_directed_single_log_against_independent_decimal(self):
        with localcontext() as ctx:
            ctx.prec = 200
            for delta in [F(1, 20), F(1, 2), 2]:
                for nu in [F(1, 10), 1, 3]:
                    for spread in [F(1, 3), 2, 9]:
                        for distortion in [1, 2, 8]:
                            r = weighted_geometric_fisher_action(delta, nu, spread, distortion, 18)
                            exact = (1 + Decimal(75) * dec(nu) * dec(delta)
                                     / (4 * dec(distortion) * dec(spread))).ln() / 6
                            self.assertGreater(r.fisher_credit_lower, 0)
                            self.assertLessEqual(dec(r.fisher_credit_lower), exact)
                            self.assertLess(exact - dec(r.fisher_credit_lower), Decimal('1e-16'))
                            self.assertEqual(r.fisher_credit_lower, nu * r.fisher_action_lower / 2)

    def test_strictly_beats_upper_enclosure_of_prior_scalar_optimum(self):
        for delta in [F(1, 10), F(1, 2), 2]:
            for spread in [F(1, 3), 2, 9]:
                for distortion in [1, 2, 8]:
                    r = weighted_geometric_fisher_action(delta, 1, spread, distortion, 20)
                    old_upper = F(5, 46) * log_interval(
                        1 + F(115, 4) * delta / (distortion * spread), 20)[1]
                    self.assertGreater(r.fisher_credit_lower, old_upper)

    def test_gaussian_weighted_sink_coefficient_and_heat_action(self):
        # eta=C(t)*exp(-alpha(t)|Y|²/2); f=eta². These are exact
        # dimension-five Gaussian integrals, not coupled NS histories.
        for alpha in [F(1, 7), F(1), F(5)]:
            second_moment = F(5, 4) / alpha
            fourth_moment = F(35, 16) / alpha**2
            q = 4 * alpha**2 * second_moment
            w = 4 * alpha**2 * fourth_moment
            self.assertEqual(second_moment * q, F(25, 4))
            self.assertEqual(w, F(35, 4))
            for nu in [F(1, 5), 1, 4]:
                # S'=5nu/2 matches normalized diffusion including its sink.
                self.assertEqual(10 * nu - 3 * nu * w + 3 * nu * q * second_moment,
                                 F(5, 2) * nu)
                for delta in [F(1, 8), 1, 3]:
                    r = weighted_geometric_fisher_action(delta, nu, second_moment, 1, 20)
                    actual_lower = F(5, 4) * log_interval(1 + 2 * nu * alpha * delta, 24)[0]
                    self.assertLessEqual(r.fisher_credit_lower, actual_lower)

    def test_sign_changing_swirl_zeros_need_no_division(self):
        # eta=(|Y|²-a)*exp(-alpha*|Y|²/2), sign-changing for a>0.
        # f=p(q)*exp(-alpha*q), p(q)=(q-a)². Integrals of polynomial
        # multiples of exp(-2alpha*q) reduce to exact radial moments.
        for alpha in [F(1, 5), F(1), F(4)]:
            moments = [F(1)]
            for j in range(1, 7):
                moments.append(moments[-1] * (5 + 2 * (j - 1)) / (4 * alpha))

            def integral(poly):
                return sum((coefficient * moments[j] for j, coefficient in enumerate(poly)), F(0))

            for a in [F(0), F(1, 3), F(2)]:
                p = multiply([-a, 1], [-a, 1])
                density = multiply(p, p)
                derivative = [-2 * a - alpha * a**2, 2 + 2 * alpha * a, -alpha]
                gradient_factor = multiply(derivative, derivative)
                z = integral(density)
                s = integral([0] + density) / z
                q = 4 * integral([0] + gradient_factor) / z
                w = 4 * integral([0, 0] + gradient_factor) / z
                self.assertGreater(z, 0)
                self.assertGreaterEqual(s * q, F(25, 4))
                self.assertGreaterEqual(w, F(25, 4))
                self.assertLessEqual(10 - 3 * w, -F(35, 4))

    def test_old_scalar_extremizer_does_not_satisfy_new_spatial_constraint(self):
        c, nu = F(25, 4), F(3, 7)
        old_spread_derivative = nu * (3 * c + 10)
        maximal_derivative_with_weighted_constraint = 3 * nu * c + 10 * nu - 3 * nu * c
        self.assertGreater(old_spread_derivative, maximal_derivative_with_weighted_constraint)
        self.assertEqual(maximal_derivative_with_weighted_constraint, 10 * nu)

    def test_synthetic_moment_ceiling_uses_lower_slot_and_keeps_pde_flags_false(self):
        # Curvature debt=1/3 lies between the prior and new credits.
        old = optimal_geometric_fisher_action(F(1, 2), 1, 1, 1)
        new = weighted_geometric_fisher_action(F(1, 2), 1, 1, 1)
        old_check = check_quartic_moment_ceiling(1, F(1, 2), 64, 1,
                                                old.fisher_action_lower, [0, 1], [0], [0], [F(112, 3)])
        new_check = check_quartic_moment_ceiling(1, F(1, 2), 64, 1,
                                                new.fisher_action_lower, [0, 1], [0], [0], [F(112, 3)])
        self.assertFalse(old_check.strict_margin_positive)
        self.assertTrue(new_check.strict_margin_positive)
        self.assertEqual(new_check.fisher_credit_lower, new.fisher_credit_lower)
        self.assertFalse(new_check.as_dict()['navier_stokes_blowup_proved'])

    def test_scaling_precision_zero_viscosity_and_scope(self):
        r = weighted_geometric_fisher_action(F(1, 2), F(2, 3), 2, 3)
        scaled = weighted_geometric_fisher_action(F(1, 18), F(2, 3), F(2, 9), 3)
        self.assertEqual(r.fisher_credit_lower, scaled.fisher_credit_lower)
        refined = weighted_geometric_fisher_action(F(1, 2), F(2, 3), 2, 3, 24)
        self.assertGreaterEqual(refined.fisher_credit_lower, r.fisher_credit_lower)
        zero = weighted_geometric_fisher_action(2, 0, 5, 2)
        self.assertEqual(zero.fisher_action_lower, F(5, 4))
        self.assertEqual(zero.fisher_credit_lower, 0)
        self.assertEqual(zero.log_argument, 1)
        self.assertEqual(zero.log_lower, 0)
        self.assertEqual(zero.as_dict()['weighted_spatial_fisher_lower'], '25/4')
        for flag in ['same_trajectory_bounds_verified', 'weighted_spatial_identity_verified',
                     'distortion_factor_verified', 'optimality_claimed', 'navier_stokes_blowup_proved']:
            self.assertFalse(zero.as_dict()[flag])

    def test_invalid_inputs_and_zero_viscosity_precision_validation(self):
        for args in [(0, 1, 1, 1), (1, -1, 1, 1), (1, 1, 0, 1),
                     (1, 1, 1, F(1, 2)), (1.0, 1, 1, 1),
                     (True, 1, 1, 1), (1, 1, 1 << 4097, 1)]:
            with self.assertRaises((TypeError, ValueError)):
                weighted_geometric_fisher_action(*args)
        for terms in [0, 129, True, 2.0]:
            with self.assertRaises((TypeError, ValueError)):
                weighted_geometric_fisher_action(1, 0, 1, 1, terms)


if __name__ == '__main__':
    unittest.main()
