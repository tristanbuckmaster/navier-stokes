"""Conditional quartic Fisher-action credit from initial spread and distortion.

The exact arithmetic verifies the budget conversion, not the PDE hypotheses.
The analytic derivation is in NS-11-FISHER-ACTION_INITIAL_SPREAD_20261207.md.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from q5_good_start import MAX_INPUT_BITS, log_interval
from signed_picone import rational


def _bounded_rational(value):
    value = rational(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > MAX_INPUT_BITS:
        raise ValueError("rational input exceeds supported bit length")
    return value


@dataclass(frozen=True)
class GeometricFisherReceipt:
    start_window: F
    viscosity: F
    initial_second_moment_upper: F
    distortion_factor_upper: F
    inner_log_lower: F
    outer_log_lower: F
    fisher_action_lower: F
    fisher_credit_lower: F

    def as_dict(self):
        return {
            "task": "NS-11-FISHER-ACTION", "observer_power": 4,
            "start_window": str(self.start_window),
            "viscosity": str(self.viscosity),
            "initial_second_moment_upper": str(self.initial_second_moment_upper),
            "distortion_factor_upper": str(self.distortion_factor_upper),
            "inner_log_lower": str(self.inner_log_lower),
            "outer_log_lower": str(self.outer_log_lower),
            "fisher_action_lower": str(self.fisher_action_lower),
            "fisher_credit_lower": str(self.fisher_credit_lower),
            "same_trajectory_bounds_verified": False,
            "distortion_factor_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def geometric_fisher_action(start_window, viscosity, initial_second_moment_upper,
                            distortion_factor_upper, log_terms=12):
    """Return lower bounds for integral Q4 and (nu/2)*integral Q4.

    Require S(0)<=s, with S the normalized eta^4 spatial second moment about
    a transported center, and D>=exp(integral(2*L+6*osc(A))) on [0,delta].
    L>=0 bounds the one-sided spatial expansion of the lifted drift at that
    center. These are separate same-trajectory hypotheses, not verified here.

    This output is a LOWER Fisher action bound for check_quartic_moment_ceiling;
    it cannot be supplied as GOOD-START's UPPER Fisher-action input.
    """
    delta, nu, spread, distortion = map(_bounded_rational, (
        start_window, viscosity, initial_second_moment_upper, distortion_factor_upper))
    if delta <= 0 or nu < 0 or spread <= 0 or distortion < 1:
        raise ValueError("require delta>0, nu>=0, spread>0 and distortion>=1")
    # Validate log_terms even at nu=0, so the limit does not bypass the API contract.
    inner = log_interval(1 + 10 * nu * delta / spread, log_terms)[0]
    outer = log_interval(1 + F(15, 8) * inner / distortion, log_terms)[0]
    action = outer / (3 * nu) if nu else F(25, 4) * delta / (distortion * spread)
    return GeometricFisherReceipt(delta, nu, spread, distortion, inner, outer,
                                  action, nu * action / 2)
