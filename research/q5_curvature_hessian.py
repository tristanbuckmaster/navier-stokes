"""Conditional exact upper bounds for the quartic Q5 curvature debt.

Inputs are externally supplied spatial/norm enclosures. This module neither
computes PDE fields nor verifies that these bounds hold on a trajectory.
"""
from signed_picone import rational


def hessian_variance_upper(nu, mass_lower, mass_upper,
                           weighted_hessian_square_upper,
                           gradient_fourth_upper, weighted_gradient_lower=0):
    """Bound Var_4(B) using the positive Hessian identity and directed bounds.

    H=integral eta^2|Hess eta|^2, G=integral |grad eta|^4,
    I=integral eta^2|grad eta|^2 and Z=integral eta^4.
    The input enclosures require 0<Zlo<=Z<=Zhi, H<=Hhi, G<=Ghi, I>=Ilo>=0.
    """
    nu, lo, hi, h, g, i = map(rational, (
        nu, mass_lower, mass_upper, weighted_hessian_square_upper,
        gradient_fourth_upper, weighted_gradient_lower))
    if nu < 0 or lo <= 0 or hi < lo or min(h, g, i) < 0:
        raise ValueError("invalid directed nonnegative moment bounds")
    upper = nu * nu * (64 * h + 80 * g) / lo - (12 * nu * i / hi) ** 2
    if upper < 0:
        raise ValueError("moment enclosures contradict variance nonnegativity")
    return upper


def sobolev_debt_upper(nu, mass_lower, amplitude_upper, hessian_l2_square_upper):
    """Return 28 nu^2 ||eta||_infinity^2 ||Hess eta||_2^2 / Z_lower.

    This bounds Var_4(B)/28, not Var_4(B). Full-space integrations by parts,
    sufficient decay and the supplied norm bounds are external hypotheses.
    """
    nu, mass, amplitude, hessian = map(rational, (
        nu, mass_lower, amplitude_upper, hessian_l2_square_upper))
    if nu < 0 or mass <= 0 or amplitude < 0 or hessian < 0:
        raise ValueError("invalid viscosity, mass, or norm bound")
    return 28 * nu * nu * amplitude * amplitude * hessian / mass
