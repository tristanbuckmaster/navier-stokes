"""Exact lower Fisher budget, optimal for the stated scalar relaxation.

The relaxation sharpness does not claim a coupled Navier--Stokes extremizer.
See NS-11-FISHER-OPTIMAL_RELAXED_MOMENT_20261207.md for the conditional proof.
"""
from dataclasses import dataclass
from fractions import Fraction as F

from q5_good_start import MAX_INPUT_BITS, log_interval
from signed_picone import rational


@dataclass(frozen=True)
class OptimalGeometricFisherReceipt:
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
            "task": "NS-11-FISHER-OPTIMAL", "observer_power": 4,
            "start_window": str(self.start_window),
            "viscosity": str(self.viscosity),
            "initial_second_moment_upper": str(self.initial_second_moment_upper),
            "distortion_factor_upper": str(self.distortion_factor_upper),
            "log_argument": str(self.log_argument),
            "log_lower": str(self.log_lower),
            "fisher_action_lower": str(self.fisher_action_lower),
            "fisher_credit_lower": str(self.fisher_credit_lower),
            "optimality_scope": "scalar_moment_uncertainty_relaxation_only",
            "same_trajectory_bounds_verified": False,
            "distortion_factor_verified": False,
            "coupled_pde_sharpness_claimed": False,
            "navier_stokes_blowup_proved": False,
        }


def optimal_geometric_fisher_action(start_window, viscosity,
                                   initial_second_moment_upper,
                                   distortion_factor_upper, log_terms=12):
    """Bound integral Q4 below using S(0)<=s and exp(integral g)<=D.

    The conditional quartic moment inequality has g=2L+6*osc(A)>=0.
    The lower viscous credit is (5/46)*log(1+115*nu*delta/(4*D*s)).
    No supplied trajectory or distortion budget is verified by this adapter.
    The action is suitable for MOMENT-CEILING's LOWER slot, never the
    unrelated GOOD-START UPPER Fisher-action slot.
    """
    values = tuple(rational(value) for value in (
        start_window, viscosity, initial_second_moment_upper, distortion_factor_upper))
    if any(max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > MAX_INPUT_BITS
           for q in values):
        raise ValueError("rational input exceeds supported bit length")
    delta, nu, spread, distortion = values
    if delta <= 0 or nu < 0 or spread <= 0 or distortion < 1:
        raise ValueError("require delta>0, nu>=0, spread>0 and distortion>=1")
    argument = 1 + F(115, 4) * nu * delta / (distortion * spread)
    # Validate precision at nu=0 as well; log_interval uses only exact rationals.
    lower = log_interval(argument, log_terms)[0]
    credit = F(5, 46) * lower
    action = 2 * credit / nu if nu else F(25, 4) * delta / (distortion * spread)
    return OptimalGeometricFisherReceipt(delta, nu, spread, distortion,
                                         argument, lower, action, credit)
