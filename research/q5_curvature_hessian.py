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


def swirl_gradient_action_upper(nu, mass_lower, amplitude_upper,
                                initial_gradient_upper, terminal_gradient_lower,
                                drift_work_upper, reaction_gradient_work_upper,
                                duration, fisher_action_lower=0):
    """Bound integrated quartic curvature debt from swirl-gradient energy.

    In one consistent spatial normalization, Z4>=mass_lower, ||eta||inf<=M,
    D=||grad eta||2², E=||eta||2², alpha=||A||inf, beta=||grad A||inf,
    L=||sym grad U||op,inf. Required actual-trajectory bounds are
    D(s)<=D0, D(t)>=D1, integral(L+alpha)D<=J,
    integral beta*sqrt(E*D)<=K and integral Q4>=F over duration h.
    The Q4 integral is a LOWER bound; zero safely discards its favorable term.
    All source/field bounds and the PDE premises remain unverified inputs.
    """
    nu, mass, amplitude, initial, terminal, drift, reaction, h, fisher = map(
        rational, (nu, mass_lower, amplitude_upper, initial_gradient_upper,
                   terminal_gradient_lower, drift_work_upper,
                   reaction_gradient_work_upper, duration, fisher_action_lower))
    if nu <= 0 or mass <= 0 or h <= 0 or min(amplitude, initial, terminal, drift, reaction, fisher) < 0:
        raise ValueError("positive viscosity/mass/duration and nonnegative norm/action bounds required")
    budget = initial - terminal + 2 * drift + 4 * reaction
    if budget < 0:
        raise ValueError("bounds contradict nonnegative swirl Laplacian dissipation")
    laplacian_action = budget / (2 * nu)
    coarse_debt = 14 * nu * amplitude * amplitude * budget / mass
    mean_credit = 9 * nu * nu * fisher * fisher / (28 * h)
    debt = coarse_debt - mean_credit
    if debt < 0:
        raise ValueError("bounds contradict nonnegative curvature variance")
    return {
        "swirl_gradient_energy_budget_upper": budget,
        "swirl_laplacian_action_upper": laplacian_action,
        "coarse_curvature_debt_action_upper": coarse_debt,
        "curvature_mean_credit_lower": mean_credit,
        "curvature_debt_action_upper": debt,
        "curvature_variance_action_upper": 28 * debt,
        "observer_power": 4,
        "normalization": "one common R5 measure for Z4, E, D and the two work integrals",
        "same_trajectory_bounds_verified": False,
        "navier_stokes_blowup_proved": False,
    }
