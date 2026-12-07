from decimal import Decimal, localcontext
from fractions import Fraction as F
import unittest

from q5_geometric_fisher_action import geometric_fisher_action
from q5_good_start import check_quartic_moment_ceiling, log_interval


def dec(q):
    q = F(q)
    return Decimal(q.numerator) / Decimal(q.denominator)


class GeometricFisherTests(unittest.TestCase):
    def test_directed_nested_logs_against_independent_decimal(self):
        with localcontext() as ctx:
            ctx.prec = 200
            for delta in [F(1, 20), F(1, 2), 2]:
                for nu in [F(1, 10), 1, 3]:
                    for spread in [F(1, 3), 2, 9]:
                        for distortion in [1, 2, 8]:
                            r = geometric_fisher_action(delta, nu, spread, distortion, 18)
                            inner = (1 + 10 * dec(nu) * dec(delta) / dec(spread)).ln()
                            exact = (1 + Decimal(15) * inner / (8 * dec(distortion))).ln() / 6
                            self.assertGreater(r.fisher_credit_lower, 0)
                            self.assertLessEqual(dec(r.fisher_credit_lower), exact)
                            self.assertLess(exact - dec(r.fisher_credit_lower), Decimal('1e-16'))

    def test_exact_gaussian_heat_action_not_overestimated(self):
        # eta=C(t) exp(-alpha(t)|Y|²/2), alpha=alpha0/(1+2nu alpha0 t).
        # Q=5alpha and S=5/(4alpha). Credit=(5/4)log(1+2nu alpha0 delta).
        for alpha in [F(1, 7), 1, 5]:
            for nu in [F(1, 5), 1, 4]:
                for delta in [F(1, 8), 1, 3]:
                    spread = F(5, 4) / alpha
                    r = geometric_fisher_action(delta, nu, spread, 1, 20)
                    actual_lower = F(5, 4) * log_interval(1 + 2 * nu * alpha * delta, 24)[0]
                    self.assertLessEqual(r.fisher_credit_lower, actual_lower)
                    self.assertEqual(r.fisher_credit_lower, nu * r.fisher_action_lower / 2)

    def test_relaxed_feedback_saturating_control(self):
        # S=s+(115/4)nu*t, Q=25/(4*S), G=0 solves the relaxed ODE
        # S'=10nu+3nuQS exactly and SQ=25/4. It is not a PDE trajectory.
        for spread in [F(1, 4), 1, 7]:
            for delta in [F(1, 5), 1, 5]:
                nu = F(3, 7)
                r = geometric_fisher_action(delta, nu, spread, 1, 20)
                actual_lower = F(5, 46) * log_interval(1 + F(115, 4) * nu * delta / spread, 24)[0]
                self.assertLessEqual(r.fisher_credit_lower, actual_lower)

    def test_reaction_covariance_bound_with_independent_weights(self):
        for weights in [(F(1, 4), F(3, 4)), (F(2, 3), F(1, 3))]:
            for a in [(-4, 3), (0, 1), (3, 3), (5, -2)]:
                for radii_squared in [(0, 7), (3, 0), (1, 4)]:
                    mean_a = sum(w * v for w, v in zip(weights, a))
                    spread = sum(w * v for w, v in zip(weights, radii_squared))
                    covariance = sum(w * (v - mean_a) * radius for w, v, radius in zip(weights, a, radii_squared))
                    self.assertLessEqual(-covariance, (max(a) - min(a)) * spread)

    def test_scaling_monotonicity_and_precision(self):
        r = geometric_fisher_action(F(1, 2), F(2, 3), 2, 3, 12)
        scaled = geometric_fisher_action(F(1, 18), F(2, 3), F(2, 9), 3, 12)
        self.assertEqual(r.fisher_credit_lower, scaled.fisher_credit_lower)
        self.assertGreaterEqual(r.fisher_credit_lower, geometric_fisher_action(F(1, 2), F(2, 3), 4, 3, 12).fisher_credit_lower)
        self.assertGreaterEqual(r.fisher_credit_lower, geometric_fisher_action(F(1, 2), F(2, 3), 2, 6, 12).fisher_credit_lower)
        self.assertGreaterEqual(geometric_fisher_action(F(1, 2), F(2, 3), 2, 3, 24).fisher_credit_lower, r.fisher_credit_lower)

    def test_zero_viscosity_and_scope_flags(self):
        r = geometric_fisher_action(2, 0, 5, 2)
        self.assertEqual(r.fisher_action_lower, F(5, 4))
        self.assertEqual(r.fisher_credit_lower, 0)
        for flag in ['same_trajectory_bounds_verified', 'distortion_factor_verified', 'navier_stokes_blowup_proved']:
            self.assertFalse(r.as_dict()[flag])

    def test_credit_composes_with_moment_ceiling_lower_input(self):
        # Supplied hypothetical bounds, not certified NS data. Without credit
        # the growth term exactly meets the kinetic threshold and is inconclusive.
        args = (1, F(1, 2), 64, 1)
        r = geometric_fisher_action(F(1, 2), 1, 1, 1)
        baseline = check_quartic_moment_ceiling(*args, 0, [0, 1], [0], [0], [0])
        improved = check_quartic_moment_ceiling(*args, r.fisher_action_lower,
                                               [0, 1], [0], [0], [0])
        self.assertFalse(baseline.strict_margin_positive)
        self.assertTrue(improved.strict_margin_positive)
        self.assertEqual(improved.fisher_credit_lower, r.fisher_credit_lower)
        self.assertFalse(improved.as_dict()['navier_stokes_blowup_proved'])

    def test_reject_invalid_or_ambiguous_inputs(self):
        for args in [(0, 1, 1, 1), (1, -1, 1, 1), (1, 1, 0, 1), (1, 1, 1, F(1, 2)), (1.0, 1, 1, 1), (True, 1, 1, 1), (1, 1, 1 << 4097, 1)]:
            with self.assertRaises((TypeError, ValueError)):
                geometric_fisher_action(*args)
        for terms in [0, 129, True, 2.0]:
            with self.assertRaises((TypeError, ValueError)):
                geometric_fisher_action(1, 0, 1, 1, terms)


if __name__ == '__main__':
    unittest.main()
