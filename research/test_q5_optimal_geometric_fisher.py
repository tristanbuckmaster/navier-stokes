"""Controls for the conditional scalar optimum, not PDE certificates."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
import unittest

from q5_geometric_fisher_action import geometric_fisher_action
from q5_good_start import check_quartic_moment_ceiling, log_interval
from q5_optimal_geometric_fisher import optimal_geometric_fisher_action


def dec(value):
    value = F(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


class OptimalGeometricFisherTests(unittest.TestCase):
    def test_single_log_lower_against_independent_decimal(self):
        with localcontext() as ctx:
            ctx.prec = 200
            for delta in [F(1, 20), F(1, 2), 2]:
                for nu in [F(1, 10), 1, 3]:
                    for spread in [F(1, 3), 2, 9]:
                        for distortion in [1, 2, 8]:
                            r = optimal_geometric_fisher_action(delta, nu, spread, distortion, 18)
                            exact = Decimal(5) / 46 * (
                                1 + Decimal(115) * dec(nu) * dec(delta)
                                / (4 * dec(distortion) * dec(spread))).ln()
                            self.assertGreater(r.fisher_credit_lower, 0)
                            self.assertLessEqual(dec(r.fisher_credit_lower), exact)
                            self.assertLess(exact - dec(r.fisher_credit_lower), Decimal('1e-16'))
                            self.assertEqual(r.fisher_credit_lower, nu * r.fisher_action_lower / 2)

    def test_strict_improvement_over_upper_enclosure_of_old_bound(self):
        # Comparing to an UPPER enclosure of the old analytic bound verifies
        # a strict improvement rather than merely differing truncation errors.
        for delta in [F(1, 10), F(1, 2), 2]:
            for spread in [F(1, 3), 2, 9]:
                for distortion in [1, 2, 8]:
                    r = optimal_geometric_fisher_action(delta, 1, spread, distortion, 20)
                    inner_upper = log_interval(1 + F(10) * delta / spread, 20)[1]
                    old_upper = log_interval(1 + F(15, 8) * inner_upper / distortion, 20)[1] / 6
                    self.assertGreater(r.fisher_credit_lower, old_upper)

    def test_exact_bellman_residual_and_constraint_sign(self):
        # X=D*exp(-G)*T, E=D*exp(-G)>=1. V_h=C/(X+k*h),
        # V_X=-C*h/(X*(X+k*h)), X'=3nu*Q*X+10nu*E.
        c = F(25, 4)
        for nu in [F(1, 7), 1, 4]:
            k = nu * (3 * c + 10)
            for h in [0, F(1, 10), 3]:
                for x in [F(1, 3), 2, 9]:
                    for e in [1, 2, 7]:
                        for slack in [1, F(5, 4), 2]:
                            q = c * e * slack / x
                            vh = c / (x + k * h)
                            vx = -c * h / (x * (x + k * h))
                            residual = q - vh + vx * (3 * nu * q * x + 10 * nu * e)
                            factored = ((x + 10 * nu * h) * (q - c * e / x)
                                        + c * (e - 1)) / (x + k * h)
                            self.assertEqual(residual, factored)
                            self.assertGreaterEqual(residual, 0)
                            if e == slack == 1:
                                self.assertEqual(residual, 0)
        # The uncertainty constraint is essential, not a dispensable label.
        q, x, h, nu = c / 2, F(1), F(1), F(1)
        k = nu * (3 * c + 10)
        residual = q - c / (x + k * h) - c * h * (3 * nu * q * x + 10 * nu) / (x * (x + k * h))
        self.assertLess(residual, 0)

    def test_relaxed_frontloaded_distortion_approaches_infimum(self):
        # These are scalar controls only, with S'=g*S+k and Q=C/S.
        with localcontext() as ctx:
            ctx.prec = 100
            c, nu, spread, distortion, delta = map(dec, [F(25, 4), F(3, 7), 2, 3, 2])
            k = nu * (3 * c + 10)
            log_d = distortion.ln()
            optimum = c / k * (1 + k * delta / (distortion * spread)).ln()
            previous_gap = Decimal('Infinity')
            for epsilon in map(dec, [F(1, 2), F(1, 8), F(1, 32), F(1, 128)]):
                spread_epsilon = distortion * spread + k * epsilon * (distortion - 1) / log_d
                spread_end = spread_epsilon + k * (delta - epsilon)
                action = c / k * (spread_end / (distortion * spread)).ln()
                time_resolved = epsilon * (1 - 1 / distortion) / log_d + (delta - epsilon) / distortion
                exact_time_bound = c / k * (1 + k * time_resolved / spread).ln()
                self.assertLess(abs(action - exact_time_bound), Decimal('1e-95'))
                self.assertGreater(action, optimum)
                self.assertLess(action - optimum, previous_gap)
                previous_gap = action - optimum
            # D=1 has actual equality in the admissible scalar class.
            for time in map(dec, [0, F(1, 7), 2]):
                s = spread + k * time
                q = c / s
                self.assertLess(abs((3 * nu * q * s + 10 * nu) - k), Decimal('1e-95'))

    def test_gaussian_scalar_heat_history_has_at_least_claimed_action(self):
        # Q=5alpha, S=5/(4alpha), alpha=alpha0/(1+2nu*alpha0*t).
        # The coupled finite-energy NS equations are not asserted here.
        for alpha in [F(1, 7), 1, 5]:
            for nu in [F(1, 5), 1, 4]:
                for delta in [F(1, 8), 1, 3]:
                    r = optimal_geometric_fisher_action(delta, nu, F(5, 4) / alpha, 1, 20)
                    actual_lower = F(5, 4) * log_interval(1 + 2 * nu * alpha * delta, 24)[0]
                    self.assertLessEqual(r.fisher_credit_lower, actual_lower)

    def test_improvement_can_close_a_synthetic_moment_ceiling_gap(self):
        # Same hypothetical scalar inputs; curvature debt=30/112 lies between
        # the old and new Fisher credits. Neither input bundle is PDE verified.
        old = geometric_fisher_action(F(1, 2), 1, 1, 1)
        new = optimal_geometric_fisher_action(F(1, 2), 1, 1, 1)
        old_check = check_quartic_moment_ceiling(1, F(1, 2), 64, 1,
                                                old.fisher_action_lower, [0, 1], [0], [0], [30])
        new_check = check_quartic_moment_ceiling(1, F(1, 2), 64, 1,
                                                new.fisher_action_lower, [0, 1], [0], [0], [30])
        self.assertFalse(old_check.strict_margin_positive)
        self.assertTrue(new_check.strict_margin_positive)
        self.assertEqual(new_check.fisher_credit_lower, new.fisher_credit_lower)
        self.assertFalse(new_check.as_dict()['navier_stokes_blowup_proved'])

    def test_scaling_distortion_and_directed_precision(self):
        r = optimal_geometric_fisher_action(F(1, 2), F(2, 3), 2, 3)
        scaled = optimal_geometric_fisher_action(F(1, 18), F(2, 3), F(2, 9), 3)
        self.assertEqual(r.fisher_credit_lower, scaled.fisher_credit_lower)
        wider = optimal_geometric_fisher_action(F(1, 2), F(2, 3), 4, 3)
        distorted = optimal_geometric_fisher_action(F(1, 2), F(2, 3), 2, 6)
        self.assertEqual(wider.fisher_credit_lower, distorted.fisher_credit_lower)
        self.assertLess(wider.fisher_credit_lower, r.fisher_credit_lower)
        refined = optimal_geometric_fisher_action(F(1, 2), F(2, 3), 2, 3, 24)
        self.assertGreaterEqual(refined.fisher_credit_lower, r.fisher_credit_lower)

    def test_zero_viscosity_and_explicit_scope(self):
        r = optimal_geometric_fisher_action(2, 0, 5, 2)
        self.assertEqual(r.fisher_action_lower, F(5, 4))
        self.assertEqual(r.fisher_credit_lower, 0)
        self.assertEqual(r.log_argument, 1)
        self.assertEqual(r.log_lower, 0)
        self.assertEqual(r.as_dict()['optimality_scope'], 'scalar_moment_uncertainty_relaxation_only')
        for flag in ['same_trajectory_bounds_verified', 'distortion_factor_verified',
                     'coupled_pde_sharpness_claimed', 'navier_stokes_blowup_proved']:
            self.assertFalse(r.as_dict()[flag])

    def test_reject_invalid_or_ambiguous_inputs(self):
        for args in [(0, 1, 1, 1), (1, -1, 1, 1), (1, 1, 0, 1),
                     (1, 1, 1, F(1, 2)), (1.0, 1, 1, 1),
                     (True, 1, 1, 1), (1, 1, 1 << 4097, 1)]:
            with self.assertRaises((TypeError, ValueError)):
                optimal_geometric_fisher_action(*args)
        for terms in [0, 129, True, 2.0]:
            with self.assertRaises((TypeError, ValueError)):
                optimal_geometric_fisher_action(1, 0, 1, 1, terms)


if __name__ == '__main__':
    unittest.main()
