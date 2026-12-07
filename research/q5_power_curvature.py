"""General-power whole-viscosity curvature receiver for the lifted swirl equation.

Exact weighted algebra only. Every call states the observer power explicitly;
no supplied field, spatial integral, or time budget is certified as PDE data.
"""
from fractions import Fraction as F
import json

from signed_picone import MAX_CELLS, rational


def power_coefficients(power):
    p = rational(power)
    if p < 2:
        raise ValueError("observer power must be at least two")
    return {"observer_power": p, "strain_variance_coefficient": 2 * p - 1,
            "mixed_gradient_coefficient": 2 * p,
            "gradient_square_coefficient": p * (p - 1),
            "variance_debt_denominator": 4 * (2 * p - 1)}


def weighted_power_square(power, weights, strain, curvature):
    """Verify k Var(A)+Cov(A,B)=k E[(A_c+B_c/(2k))²]-Var(B)/(4k)."""
    coefficients = power_coefficients(power)
    k = coefficients["strain_variance_coefficient"]
    weights = tuple(rational(value) for value in weights)
    strain = tuple(rational(value) for value in strain)
    curvature = tuple(rational(value) for value in curvature)
    if not 1 <= len(weights) <= MAX_CELLS:
        raise ValueError("sample count outside supported range")
    if len(strain) != len(weights) or len(curvature) != len(weights):
        raise ValueError("sample lengths disagree")
    total = sum(weights, F(0))
    if any(weight < 0 for weight in weights) or total <= 0:
        raise ValueError("weights must be nonnegative with positive total")

    def mean(values):
        return sum((weight * value for weight, value in zip(weights, values)), F(0)) / total

    mean_a, mean_b = mean(strain), mean(curvature)
    ac, bc = [a - mean_a for a in strain], [b - mean_b for b in curvature]
    var_a, var_b = mean(a * a for a in ac), mean(b * b for b in bc)
    covariance = mean(a * b for a, b in zip(ac, bc))
    square = k * mean((a + b / (2 * k)) ** 2 for a, b in zip(ac, bc))
    debt = var_b / (4 * k)
    if k * var_a + covariance != square - debt:
        raise ArithmeticError("general-power square completion failed")
    return dict(coefficients, strain_mean=mean_a, curvature_mean=mean_b,
                strain_variance=var_a, curvature_variance=var_b,
                covariance=covariance, positive_square=square, curvature_debt=debt,
                absorbed_source=k * var_a + covariance,
                same_trajectory_fields_verified=False, navier_stokes_blowup_proved=False)


def power_variance_from_integrals(power, viscosity, mass, gradient_integral,
                                 curvature_square_integral):
    """Evaluate Var_p(B_p) from exact supplied moments.

    mass = integral eta^p;
    gradient_integral = integral eta^(p-2) |grad eta|²;
    curvature_square_integral = integral eta^(p-4)
        [2p eta Delta eta + p(p-1)|grad eta|²]².
    eta is assumed positive and all integration-by-parts hypotheses unverified.
    """
    coefficients = power_coefficients(power)
    nu, z, gradient, square = map(
        rational, (viscosity, mass, gradient_integral, curvature_square_integral))
    if nu < 0 or z <= 0 or gradient < 0 or square < 0:
        raise ValueError("invalid viscosity, mass, or nonnegative moments")
    mean = coefficients["gradient_square_coefficient"] * nu * gradient / z
    variance = nu * nu * square / z - mean * mean
    if variance < 0:
        raise ValueError("supplied moments violate variance nonnegativity")
    return dict(coefficients, curvature_mean=mean, curvature_variance=variance,
                curvature_debt=variance / coefficients["variance_debt_denominator"],
                spatial_integrals_verified=False, navier_stokes_blowup_proved=False)


def gaussian_power_curvature(power, viscosity, axis_rates):
    """Exact single-snapshot curvature for eta=c exp(-sum alpha_j y_j²/2).

    This is independent of nonzero c, but changes with the observer power p.
    It supplies no persistence or trajectory bound.
    """
    coefficients = power_coefficients(power)
    p, nu = coefficients["observer_power"], rational(viscosity)
    rates = tuple(rational(value) for value in axis_rates)
    if not 1 <= len(rates) <= MAX_CELLS or any(rate <= 0 for rate in rates) or nu < 0:
        raise ValueError("positive axis rates and nonnegative viscosity are required")
    mean = (p - 1) * nu * sum(rates, F(0))
    variance = 2 * (p + 1) ** 2 * nu * nu * sum((rate * rate for rate in rates), F(0))
    return dict(coefficients, curvature_mean=mean, curvature_variance=variance,
                curvature_debt=variance / coefficients["variance_debt_denominator"],
                scope="single_explicit_gaussian_snapshot",
                canonical_seed_identity_verified=False,
                same_trajectory_time_budget_verified=False,
                navier_stokes_blowup_proved=False)


def power_source_mass_inputs(power, pressure_signed_mass_lower,
                            pressure_negative_mass_upper, variance_mass_upper):
    """Convert time-integrated same-observer budgets; there is no width factor."""
    coefficients = power_coefficients(power)
    signed, negative, variance = map(
        rational, (pressure_signed_mass_lower, pressure_negative_mass_upper,
                   variance_mass_upper))
    if negative < 0 or variance < 0:
        raise ValueError("negative-part and variance budgets must be nonnegative")
    debt = variance / coefficients["variance_debt_denominator"]
    return dict(coefficients, signed_source_mass_lower=signed - debt,
                negative_source_mass_upper=negative + debt,
                same_trajectory_source_budgets_verified=False,
                navier_stokes_blowup_proved=False)


def demo():
    rates = [F(1, 10000)] * 4 + [F(1)]
    cases = {str(p): gaussian_power_curvature(p, F(1, 20), rates) for p in (4, 365)}
    return {"task": "NS-11-CURVATURE-P", "axis_rates": [str(rate) for rate in rates],
            "viscosity": "1/20", "observer_cases": cases,
            "canonical_seed_identity_verified": False,
            "same_trajectory_time_budget_verified": False,
            "navier_stokes_blowup_proved": False}


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True, default=str))

