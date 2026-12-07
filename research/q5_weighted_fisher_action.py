"""Conditional Fisher credit retaining the quartic weighted-gradient sink.

The spatial weighted-Fisher constraint is additional to the earlier scalar
relaxation. No PDE trajectory or distortion budget is verified by this code.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from q5_good_start import MAX_INPUT_BITS, log_interval
from signed_picone import rational


@dataclass(frozen=True)
class WeightedFisherReceipt:
    start_window: F
    viscosity: F
    initial_second_moment_upper: F
    distortion_factor_upper: F
    log_argument: F
    log_lower: F
    fisher_action_lower: F
    fisher_credit_lower: F

    def as_dict(self):
        return {
            "task": "NS-11-WEIGHTED-FISHER", "observer_power": 4,
            "start_window": str(self.start_window),
            "viscosity": str(self.viscosity),
            "initial_second_moment_upper": str(self.initial_second_moment_upper),
            "distortion_factor_upper": str(self.distortion_factor_upper),
            "log_argument": str(self.log_argument),
            "log_lower": str(self.log_lower),
            "fisher_action_lower": str(self.fisher_action_lower),
            "fisher_credit_lower": str(self.fisher_credit_lower),
            "weighted_spatial_fisher_lower": "25/4",
            "same_trajectory_bounds_verified": False,
            "weighted_spatial_identity_verified": False,
            "distortion_factor_verified": False,
            "optimality_claimed": False,
            "navier_stokes_blowup_proved": False,
        }


def weighted_geometric_fisher_action(start_window, viscosity,
                                    initial_second_moment_upper,
                                    distortion_factor_upper, log_terms=12):
    """Return LOWER bounds for integral Q4 and its nu/2 viscous credit.

    Under the stated whole-space quartic PDE/testing assumptions, S(0)<=s
    and exp(integral(2L+6omega))<=D imply credit >=
    log(1+75*nu*delta/(4*D*s))/6. The weighted-gradient sink is justified by
    bounded cutoffs in NS-11-WEIGHTED-FISHER_SPATIAL_SINK_20261207.md.
    The output enters MOMENT-CEILING's LOWER-action slot, not GOOD-START's
    UPPER-action slot. The function cannot verify its PDE hypotheses.
    """
    values = tuple(rational(value) for value in (
        start_window, viscosity, initial_second_moment_upper, distortion_factor_upper))
    if any(max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > MAX_INPUT_BITS
           for q in values):
        raise ValueError("rational input exceeds supported bit length")
    delta, nu, spread, distortion = values
    if delta <= 0 or nu < 0 or spread <= 0 or distortion < 1:
        raise ValueError("require delta>0, nu>=0, spread>0 and distortion>=1")
    argument = 1 + F(75, 4) * nu * delta / (distortion * spread)
    # Even the zero-viscosity branch validates the precision contract.
    lower = log_interval(argument, log_terms)[0]
    credit = lower / 6
    action = lower / (3 * nu) if nu else F(25, 4) * delta / (distortion * spread)
    return WeightedFisherReceipt(delta, nu, spread, distortion,
                                  argument, lower, action, credit)
