"""Exact checks for the Q5 whole-viscosity curvature debt (NS-11-CURVATURE).

Finite weighted algebra and budget conversion only. No input is certified as
coming from a Navier--Stokes trajectory by this module.
"""
from fractions import Fraction as F

from signed_picone import MAX_CELLS, rational


def weighted_square_receipt(weights, strain, curvature):
    """Check 7 Var(A)+Cov(A,B)=7 E[(A_c+B_c/14)^2]-Var(B)/28."""
    weights = tuple(rational(value) for value in weights)
    strain = tuple(rational(value) for value in strain)
    curvature = tuple(rational(value) for value in curvature)
    if not 1 <= len(weights) <= MAX_CELLS:
        raise ValueError("sample count outside supported range")
    if len(strain) != len(weights) or len(curvature) != len(weights):
        raise ValueError("sample lengths disagree")
    if any(weight < 0 for weight in weights) or sum(weights, F(0)) <= 0:
        raise ValueError("weights must be nonnegative with positive total")
    total = sum(weights, F(0))

    def mean(values):
        return sum((weight * value for weight, value in zip(weights, values)), F(0)) / total

    mean_a, mean_b = mean(strain), mean(curvature)
    ac = tuple(value - mean_a for value in strain)
    bc = tuple(value - mean_b for value in curvature)
    var_a = mean(value * value for value in ac)
    var_b = mean(value * value for value in bc)
    covariance = mean(a * b for a, b in zip(ac, bc))
    residual = 7 * mean((a + b / 14) ** 2 for a, b in zip(ac, bc))
    debt = var_b / 28
    if 7 * var_a + covariance != residual - debt:
        raise ArithmeticError("exact completed-square identity failed")
    return {
        "strain_mean": mean_a,
        "curvature_mean": mean_b,
        "strain_variance": var_a,
        "curvature_variance": var_b,
        "covariance": covariance,
        "positive_square": residual,
        "curvature_debt": debt,
        "absorbed_source": 7 * var_a + covariance,
        "same_trajectory_fields_verified": False,
        "navier_stokes_blowup_proved": False,
    }


def curvature_variance_from_integrals(nu, mass, gradient_integral, curvature_square_integral):
    """Evaluate Var_4(B) from supplied exact spatial integrals.

    mass = integral eta^4 > 0;
    gradient_integral = integral eta^2 |grad eta|^2;
    curvature_square_integral = integral (8 eta Delta_5 eta+12|grad eta|^2)^2.
    The integration-by-parts hypotheses and spatial integrals are unverified
    inputs. A nonnegative output is only a necessary algebraic consistency test.
    """
    nu, mass, gradient_integral, curvature_square_integral = map(
        rational, (nu, mass, gradient_integral, curvature_square_integral)
    )
    if nu < 0 or mass <= 0 or gradient_integral < 0 or curvature_square_integral < 0:
        raise ValueError("invalid viscosity or nonnegative-integral data")
    mean_b = 12 * nu * gradient_integral / mass
    variance = nu * nu * curvature_square_integral / mass - mean_b * mean_b
    if variance < 0:
        raise ValueError("supplied moments violate curvature variance nonnegativity")
    return variance


def source_mass_inputs(pressure_signed_mass_lower, pressure_negative_mass_upper,
                       curvature_variance_mass_upper):
    """Convert supplied time-integrated budgets for P and Var(B) to L,D.

    If f=P-Var(B)/28, integral P>=p, integral P_-<=n and
    integral Var(B)<=v, then integral f>=p-v/28 and integral f_-<=n+v/28.
    These are integrated masses; no time-cell width is multiplied here.
    """
    p, n, v = map(rational, (pressure_signed_mass_lower,
                            pressure_negative_mass_upper,
                            curvature_variance_mass_upper))
    if n < 0 or v < 0:
        raise ValueError("negative-part and variance budgets must be nonnegative")
    return p - v / 28, n + v / 28
