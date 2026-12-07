"""Directed scalar checks for the Fisher-action witness calibration.

The continuum minimization is proved in the companion note. This bounded
standard-library regression checks its algebra and a usable rational P1
fixture; no Navier--Stokes trajectory or source estimate is certified.
"""
from fractions import Fraction as F
import json

from q5_good_start import log_interval
from signed_picone import witness_cost


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def stationarity_interval(x, budget):
    """Enclose log(x)+1/x-1-4B for the fixed rational fixture."""
    require(0 < x <= 1 and budget >= 0, "stationarity domain")
    lo, hi = log_interval(1 / x, terms=16)
    rational_part = 1 / x - 1 - 4 * budget
    return rational_part - hi, rational_part - lo


def bracket_fixture():
    budget, left, right = F(1, 10), F(9, 20), F(23, 50)
    require(stationarity_interval(left, budget)[0] > 0, "left root sign")
    require(stationarity_interval(right, budget)[1] < 0, "right root sign")
    for _ in range(24):
        middle = (left + right) / 2
        lo, hi = stationarity_interval(middle, budget)
        if lo > 0:
            left = middle
        elif hi < 0:
            right = middle
        else:
            # The existing certified bracket remains valid if precision runs out.
            break
    require(stationarity_interval(left, budget)[0] > 0, "final left sign")
    require(stationarity_interval(right, budget)[1] < 0, "final right sign")
    # At the unique stationary root, cost=(1+x)^2/(4Lx), decreasing on (0,1].
    lower = (1 + right) ** 2 / (4 * right)
    upper = (1 + left) ** 2 / (4 * left)
    require(lower < upper < F(117, 100), "directed optimal cost")
    return left, right, lower, upper


def main():
    candidate_cases = 0
    for horizon in (F(1), F(3, 2), F(7, 3)):
        for x in (F(1, 4), F(4, 9), F(1)):
            cap = (1 + x) / horizon
            switch = (1 - x) / cap
            tail = horizon - switch
            coefficient = cap * cap / (4 * x)
            require(tail == 2 * x / cap, "tail duration")
            require(1 - cap * switch == x, "active value at switch")
            require(coefficient * tail * tail == x, "tail value at switch")
            require(2 * coefficient * tail == cap, "first derivative at switch")
            require(coefficient * tail == cap / 2, "tail energy")
            for t in (F(0), switch / 2, switch):
                y = 1 - cap * t
                multiplier = cap * (1 / x - 1 / y) / 4
                require(multiplier >= 0, "nonnegative active multiplier")
                f_y = -cap * cap / (4 * y * y)
                a_prime = cap * cap / (4 * y * y)
                require(f_y + a_prime == 0, "active calibration equation")
            t = (switch + horizon) / 2
            y = coefficient * (horizon - t) ** 2
            velocity = 2 * coefficient * (horizon - t)
            require(-velocity ** 2 / (4 * y ** 2) + 1 / (horizon - t) ** 2 == 0,
                    "tail calibration equation")
            candidate_cases += 1

    # Exact convex-support remainder, independently expanded at rational points.
    convex_cases = 0
    for y in (F(1, 7), F(1), F(3)):
        for velocity in (F(0), F(2, 5), F(4)):
            base_y, base_velocity = F(2, 3), F(5, 4)
            remainder = (velocity ** 2 / (4 * y)
                         - base_velocity ** 2 / (4 * base_y)
                         + base_velocity ** 2 * (y - base_y) / (4 * base_y ** 2)
                         - base_velocity * (velocity - base_velocity) / (2 * base_y))
            square = (velocity - base_velocity * y / base_y) ** 2 / (4 * y)
            require(remainder == square >= 0, "convex supporting-square identity")
            convex_cases += 1

    left, right, cost_lower, cost_upper = bracket_fixture()
    # A rational P1 approximation, independently checked by the existing
    # unit-coefficient kinetic receiver. It needs no irrational samples.
    times = (F(0), F(11, 52), F(5, 13), F(1))
    values = (F(1), F(5, 6), F(2, 3), F(0))
    kinetic = witness_cost(times, [1] * 3, [0] * 3, values)
    maxima = tuple(2 * a * (a - b) / (right_t - left_t)
                   for a, b, left_t, right_t
                   in zip(values, values[1:], times, times[1:]))
    cap = max(maxima)
    cost = kinetic + F(1, 10) * cap
    require(kinetic == F(1807, 1782), "rational P1 energy")
    require(cap == F(130, 81), "rational P1 Fisher weight")
    require(cost == F(2093, 1782), "rational P1 cost")
    require(F(6, 5) - cost == F(227, 8910) > 0, "strict improvement over linear")
    require(F(5, 4) - cost == F(269, 3564), "synthetic scalar margin")
    require(cost_upper < cost, "P1 cost exceeds continuous optimum")
    # At x=1, B=0 gives the linear witness and the exact 1/L limit.
    require(stationarity_interval(F(1), F(0)) == (0, 0), "zero-budget limit")
    # W<=1/L would force v=1/L a.e. at equality and an infinite endpoint energy;
    # the analytic proof, not a finite sample, establishes that obstruction.
    print(json.dumps({
        "task": "NS-11-FISHER-WITNESS",
        "status": "PASS",
        "candidate_cases": candidate_cases,
        "convex_square_cases": convex_cases,
        "synthetic_fisher_budget": "1/10",
        "optimal_x_interval": [str(left), str(right)],
        "continuous_optimal_cost_interval": [str(cost_lower), str(cost_upper)],
        "p1_times": [str(value) for value in times],
        "p1_values": [str(value) for value in values],
        "p1_kinetic_cost": str(kinetic),
        "p1_fisher_weight_supremum": str(cap),
        "p1_cost": str(cost),
        "linear_cost": "6/5",
        "p1_improvement": "227/8910",
        "synthetic_margin_at_m_lower_5_over_4": "269/3564",
        "continuum_optimality_proved_by_finite_checks": False,
        "same_trajectory_source_and_fisher_bounds_verified": False,
        "navier_stokes_blowup_proved": False,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
