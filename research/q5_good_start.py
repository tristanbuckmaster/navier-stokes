"""Rational certificates for start-time averaged Q5/Picone inequalities.

The inputs are external same-trajectory integral bounds. Acceptance verifies
the scalar implication only, never those inputs or Navier--Stokes blow-up.
No numerical logarithm or ODE/PDE solver is used in the acceptance path.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from signed_picone import MAX_CELLS, rational

MAX_LOG_TERMS = 128
MAX_INPUT_BITS = 4096


def _q(value):
    value = rational(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > MAX_INPUT_BITS:
        raise ValueError("rational input exceeds supported bit length")
    return value


def _unit_log_interval(value, terms):
    """Enclose log(value), 1<=value<=2, by the positive atanh series."""
    z = (value - 1) / (value + 1)
    z2 = z * z
    power = z
    lower = F(0)
    for k in range(terms):
        lower += 2 * power / (2 * k + 1)
        power *= z2
    remainder = 2 * power / ((2 * terms + 1) * (1 - z2))
    return lower, lower + remainder


def log_interval(value, terms=12):
    """Return rigorous rational lower/upper bounds for log(value), value>=1.

    Range reduction value=2**k*y with 1<=y<2 keeps the series ratio <=1/9.
    The stated proof of the positive series/remainder is in the companion note.
    """
    value = _q(value)
    if value < 1:
        raise ValueError("logarithm argument must be at least one")
    if type(terms) is not int or not 1 <= terms <= MAX_LOG_TERMS:
        raise ValueError("logarithm term count outside supported range")
    k = value.numerator.bit_length() - value.denominator.bit_length()
    y = value / (1 << k)
    if y < 1:
        k -= 1
        y *= 2
    lo_y, hi_y = _unit_log_interval(y, terms)
    lo_2, hi_2 = _unit_log_interval(F(2), terms)
    return k * lo_2 + lo_y, k * hi_2 + hi_y


def _window(horizon, start_window):
    horizon, start_window = map(_q, (horizon, start_window))
    if horizon <= 0 or not 0 < start_window < horizon:
        raise ValueError("require a positive horizon and 0<start_window<horizon")
    return horizon, start_window


def source_kernel(horizon, start_window, time):
    """Exact Fubini kernel K_delta(t) for the averaged linear witnesses."""
    horizon, start_window = _window(horizon, start_window)
    time = _q(time)
    if not 0 <= time <= horizon:
        raise ValueError("source time outside the horizon")
    if time <= start_window:
        return time * (horizon - time) / horizon
    return start_window * (horizon - time) ** 2 / (horizon * (horizon - start_window))


def source_kernel_max(horizon, start_window, left=0, right=None):
    """Exact supremum of K_delta on one source-budget cell [left,right]."""
    horizon, start_window = _window(horizon, start_window)
    left = _q(left)
    right = horizon if right is None else _q(right)
    if not 0 <= left < right <= horizon:
        raise ValueError("invalid source-budget cell")
    candidates = [left, right]
    if left <= start_window <= right:
        candidates.append(start_window)
    if left <= horizon / 2 <= min(right, start_window):
        candidates.append(horizon / 2)
    return max(source_kernel(horizon, start_window, time) for time in candidates)


def fisher_action_upper(power, viscosity, integrated_q_upper):
    """Convert integral Q_p<=q to integral b_p<=2*nu*q/p, p>1.

    Q_p=integral|grad(eta**(p/2))|^2/integral eta**p.
    Observer identity, source bounds and trajectory validity remain external.
    """
    power, viscosity, integrated_q_upper = map(_q, (power, viscosity, integrated_q_upper))
    if power <= 1 or viscosity < 0 or integrated_q_upper < 0:
        raise ValueError("require p>1, nonnegative viscosity and Fisher action")
    return 2 * viscosity * integrated_q_upper / power


@dataclass(frozen=True)
class GoodStartReceipt:
    horizon: F
    start_window: F
    compression_integral_lower: F
    fisher_action_upper: F
    kinetic_lower: F
    kinetic_upper: F
    adverse_source_cost_upper: F
    source_kernel_maxima: tuple
    margin_lower: F

    @property
    def strict_margin_positive(self):
        return self.margin_lower > 0

    def as_dict(self):
        return {
            "task": "NS-11-GOOD-START",
            "horizon": str(self.horizon),
            "start_window": str(self.start_window),
            "compression_integral_lower": str(self.compression_integral_lower),
            "fisher_action_upper": str(self.fisher_action_upper),
            "kinetic_log_interval": [str(self.kinetic_lower), str(self.kinetic_upper)],
            "adverse_source_cost_upper": str(self.adverse_source_cost_upper),
            "source_kernel_maxima": [str(value) for value in self.source_kernel_maxima],
            "strict_margin_lower": str(self.margin_lower),
            "strict_margin_positive": self.strict_margin_positive,
            "conclusion": ("conditional_scalar_noncontinuation"
                           if self.strict_margin_positive else "inconclusive"),
            "same_trajectory_bounds_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def check_good_start(horizon, start_window, compression_integral_lower,
                     fisher_budget, source_times, negative_source_masses,
                     log_terms=12):
    """Check L>B+log(T/(T-delta))+sum_j sup_cell(K_delta)*D_j.

    L<=integral_0^delta m, integral_0^delta b<=B, and
    integral_cell_j (F_source)_-<=D_j must hold for the same scalar trajectory
    a=m-b, a'>=a^2+2*b*a+F_source. Source cells must partition [0,T].
    The negative masses are integrals, so no cell width multiplies them.
    """
    horizon, start_window = _window(horizon, start_window)
    lower, budget = map(_q, (compression_integral_lower, fisher_budget))
    times = tuple(_q(value) for value in source_times)
    masses = tuple(_q(value) for value in negative_source_masses)
    if not 1 <= len(masses) <= MAX_CELLS or len(times) != len(masses) + 1:
        raise ValueError("source mesh and budget counts disagree or exceed limits")
    if times[0] != 0 or times[-1] != horizon:
        raise ValueError("source cells must cover the complete horizon")
    if any(right <= left for left, right in zip(times, times[1:])):
        raise ValueError("source times must be strictly increasing")
    if budget < 0 or any(mass < 0 for mass in masses):
        raise ValueError("Fisher and negative-source budgets must be nonnegative")
    maxima = tuple(source_kernel_max(horizon, start_window, left, right)
                   for left, right in zip(times, times[1:]))
    debt = sum((maximum * mass for maximum, mass in zip(maxima, masses)), F(0))
    lo, hi = log_interval(horizon / (horizon - start_window), log_terms)
    return GoodStartReceipt(horizon, start_window, lower, budget, lo, hi,
                            debt, maxima, lower - budget - hi - debt)


def demo():
    # Synthetic scalar hypotheses, not measurements or certified PDE bounds.
    nonnegative = check_good_start(1, F(1, 2), 1, F(1, 4), [0, 1], [0], 4)
    localized = check_good_start(1, F(1, 2), 1, F(1, 8),
                                 [0, F(3, 4), 1], [0, 1], 4)
    collapsed = check_good_start(1, F(1, 2), 1, F(1, 8), [0, 1], [1], 4)
    return {"input_scope": "synthetic_scalar_bounds",
            "nonnegative_source": nonnegative.as_dict(),
            "localized_negative_source": localized.as_dict(),
            "collapsed_negative_source": collapsed.as_dict()}


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
