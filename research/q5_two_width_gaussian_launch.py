"""Exact launch certificates for independently sized Gaussian strain and swirl.

These formulas use canonical pressure and the complete viscous derivative at
time zero. A finite shape search does not certify subsequent PDE persistence.
"""

from fractions import Fraction as F
from math import isqrt
import json

try:
    from .signed_picone import rational
except ImportError:
    from signed_picone import rational


def _sqrt_bracket(value, digits):
    scale = 10 ** digits
    integer = isqrt(value.numerator * scale * scale // value.denominator)
    lower = F(integer, scale)
    upper = lower if lower * lower == value else F(integer + 1, scale)
    return lower, upper


def _multiple(coefficient, interval):
    values = tuple(coefficient * value for value in interval)
    return min(values), max(values)


def _sum(*intervals):
    return tuple(sum((pair[j] for pair in intervals), F(0)) for j in (0, 1))


def _pair(interval):
    return {"lower": str(interval[0]), "upper": str(interval[1])}


def gaussian_two_width_receipt(viscosity, meridional_width, swirl_width,
                               swirl_amplitude, meridional_strain, *, digits=12):
    """Enclose exact initial m, m', and m'-m^2, with independent widths.

    eta=b exp(-beta q), psi=(c/2)r^2 z exp(-a q), q=r^2+z^2.
    Require nu,a,beta,b>0; c may have either sign. c=0 has undefined f/m^2.
    """
    nu, a, beta, b, c = map(rational, (
        viscosity, meridional_width, swirl_width, swirl_amplitude, meridional_strain))
    if min(nu, a, beta, b) <= 0:
        raise ValueError("positive viscosity, both widths, and swirl amplitude required")
    if type(digits) is not int or not 2 <= digits <= 50:
        raise ValueError("integer square-root precision must be between 2 and 50 digits")
    t = a / beta
    # alpha = 64/(t+4)^(7/2), R = (2/(t+2))^(5/2).
    alpha = _multiple(64 / (t + 4) ** 4, _sqrt_bracket(t + 4, digits))
    ratio = _multiple((2 / (t + 2)) ** 2, _sqrt_bracket(2 / (t + 2), digits))
    kappa = _multiple(F(4, 27), _sqrt_bracket(F(6), digits))
    mean = _multiple(c, alpha)
    mean_square = 4096 * c ** 2 / (t + 4) ** 7
    second_coefficient = (3 * t ** 2 + 8 * t + 16) / (16 * (t + 2) ** 2)
    pressure_coefficient = (7 * t ** 2 - 24 * t - 48) / (28 * (t + 2) ** 2)
    combined_coefficient = (175 * t ** 2 + 296 * t + 592) / (112 * (t + 2) ** 2)
    second = _multiple(c ** 2 * second_coefficient, ratio)
    variance = _sum(second, (-mean_square, -mean_square))
    meridional_pressure = _multiple(c ** 2 * pressure_coefficient, ratio)
    pressure = _sum(meridional_pressure, _multiple(F(4, 5) * b ** 2, kappa))
    source = _sum(meridional_pressure, _multiple(-b ** 2 / 5, kappa))
    viscous = _multiple(-70 * nu * beta * t / (t + 4), mean)
    growth = _sum(_multiple(c ** 2 * combined_coefficient, ratio),
                  _multiple(-b ** 2 / 5, kappa),
                  (-6 * mean_square, -6 * mean_square), viscous)
    excess = _sum(growth, (-mean_square, -mean_square))
    relative_excess = _multiple(1 / mean_square, excess) if mean_square else None
    linear_threshold = None
    if mean[0] > 0 and excess[0] > 0:
        radical_lower = _sqrt_bracket(mean_square + F(4, 3) * excess[0], digits)[0]
        radical_upper = _sqrt_bracket(mean_square + F(4, 3) * excess[1], digits)[1]
        linear_threshold = (2 / (mean[1] + radical_upper),
                            2 / (mean[0] + radical_lower))
    return {
        "parameters": {"nu": str(nu), "a": str(a), "beta": str(beta),
                       "b": str(b), "c": str(c)},
        "meridional_to_swirl_width_ratio": str(t),
        "mean_compression": _pair(mean),
        "mean_square": str(mean_square),
        "strain_second_moment": _pair(second),
        "strain_variance": _pair(variance),
        "meridional_canonical_pressure_average": _pair(meridional_pressure),
        "canonical_pressure_average": _pair(pressure),
        "pressure_swirl_source": _pair(source),
        "full_viscous_term": _pair(viscous),
        "mean_compression_derivative": _pair(growth),
        "riccati_excess_derivative_minus_mean_square": _pair(excess),
        "dimensionless_excess_over_mean_square": _pair(relative_excess) if relative_excess else None,
        "conditional_constant_excess_linear_threshold": _pair(linear_threshold) if linear_threshold else None,
        "quartic_log_mass_derivative": _pair(_sum(
            _multiple(F(6), mean), (-30 * nu * beta, -30 * nu * beta))),
        "positive_riccati_excess_from_formula": excess[0] > 0,
        "positive_pressure_swirl_source_from_formula": source[0] > 0,
        "evidence_scope": "exact canonical-pressure launch formula and rational radical bounds",
        "quantitative_persistence_time_verified": False,
        "global_gaussian_ansatz_asserted": False,
        "navier_stokes_blowup_proved": False,
    }


def shape_grid_receipt(ratios=None, *, viscosity=1, swirl_width=1,
                       swirl_amplitude=128, meridional_strain=512, digits=12):
    """Certify the winner only over an explicit inventory of at most 256 ratios.

    Maximize f(0) and f(0)/m(0)^2 separately; minimize a conditional linear
    witness threshold among positive m,f cases. This third comparison assumes
    the initial excess remains a lower bound and certifies no PDE duration.
    Overlapping directed intervals fail closed.
    """
    if ratios is None:
        ratios = tuple(F(j, 4) for j in range(1, 65))
    if type(ratios) not in (list, tuple) or not 1 <= len(ratios) <= 256:
        raise ValueError("explicit list or tuple of 1..256 width ratios required")
    ratios = tuple(map(rational, ratios))
    if min(ratios) <= 0 or len(set(ratios)) != len(ratios):
        raise ValueError("positive distinct width ratios required")
    beta, c = rational(swirl_width), rational(meridional_strain)
    if c == 0:
        raise ValueError("nonzero meridional strain required for the relative objective")
    cases = [gaussian_two_width_receipt(viscosity, t * beta, beta,
                                       swirl_amplitude, c, digits=digits) for t in ratios]
    objectives = {}
    for name in ("riccati_excess_derivative_minus_mean_square",
                 "dimensionless_excess_over_mean_square"):
        winner = max(range(len(cases)), key=lambda j: F(cases[j][name]["lower"]))
        lower = F(cases[winner][name]["lower"])
        others = [F(case[name]["upper"]) for j, case in enumerate(cases) if j != winner]
        objectives[name] = {
            "direction": "maximum",
            "winner_ratio": str(ratios[winner]),
            "winner_interval": cases[winner][name],
            "largest_other_upper_bound": str(max(others)) if others else None,
            "strict_grid_maximum_certified": all(lower > upper for upper in others),
        }
    name = "conditional_constant_excess_linear_threshold"
    eligible = [j for j, case in enumerate(cases) if case[name] is not None]
    eligibility_complete = all(
        case[name] is not None or F(case["mean_compression"]["upper"]) <= 0
        or F(case["riccati_excess_derivative_minus_mean_square"]["upper"]) <= 0
        for case in cases)
    if eligible:
        winner = min(eligible, key=lambda j: F(cases[j][name]["upper"]))
        upper = F(cases[winner][name]["upper"])
        others = [F(cases[j][name]["lower"]) for j in eligible if j != winner]
        objectives[name] = {
            "direction": "minimum",
            "winner_ratio": str(ratios[winner]),
            "winner_interval": cases[winner][name],
            "smallest_other_lower_bound": str(min(others)) if others else None,
            "eligible_inventory_count": len(eligible),
            "positive_objective_eligibility_complete": eligibility_complete,
            "strict_grid_minimum_certified": eligibility_complete and all(upper < lower for lower in others),
            "persistence_of_initial_excess_as_a_lower_bound_verified": False,
        }
    else:
        objectives[name] = None
    fields = ("meridional_to_swirl_width_ratio", "mean_compression", "mean_square",
              "riccati_excess_derivative_minus_mean_square", "dimensionless_excess_over_mean_square",
              "conditional_constant_excess_linear_threshold")
    return {
        "parameters": {"nu": str(rational(viscosity)), "beta": str(beta),
                       "b": str(rational(swirl_amplitude)), "c": str(c)},
        "exact_width_ratio_inventory": list(map(str, ratios)),
        "inventory_count": len(ratios),
        "objectives": objectives,
        "cases": [{field: case[field] for field in fields} for case in cases],
        "search_scope": "only the explicit finite width-ratio inventory at the stated fixed parameters",
        "continuous_shape_optimum_verified": False,
        "quantitative_persistence_time_verified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps({"shape_grid": shape_grid_receipt(),
                      "positive_pressure_seed": gaussian_two_width_receipt(1, 6, 1, 16, 512)}, indent=2))
