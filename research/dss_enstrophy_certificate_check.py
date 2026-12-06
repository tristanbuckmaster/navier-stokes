"""Exact-interval gates for the backward-DSS vorticity enstrophy identity."""
from fractions import Fraction

from exact_rational_interval import RationalInterval


def _require_nonnegative_interval(name: str, value: RationalInterval) -> None:
    if value.lo < 0:
        raise ValueError(f"{name} interval extends below zero")


def enstrophy_balance_defect(
    omega_l2_squared: RationalInterval,
    grad_omega_l2_squared: RationalInterval,
    stretching_integral: RationalInterval,
    residual_pairing: RationalInterval,
) -> RationalInterval:
    """Enclose 1/4||omega||^2 + ||grad omega||^2 - stretch - residual.

    An exact/approximate relative-periodic profile must have zero in this
    defect interval. If zero is excluded, the supplied certified enclosures
    contradict the profile identity.
    """
    _require_nonnegative_interval("omega_l2_squared", omega_l2_squared)
    _require_nonnegative_interval("grad_omega_l2_squared", grad_omega_l2_squared)
    return (
        omega_l2_squared * Fraction(1, 4)
        + grad_omega_l2_squared
        - stretching_integral
        - residual_pairing
    )


def balance_defect_contains_zero(defect: RationalInterval) -> bool:
    """Return True when interval data do not rule out the exact identity.

    This is only a necessary consistency check; interval overlap is not proof
    that the underlying identity or profile hypotheses hold.
    """
    return defect.lo <= 0 <= defect.hi


def residual_corrected_max_strain_lower_bound(
    omega_l2: RationalInterval,
    grad_omega_l2: RationalInterval,
    residual_l2: RationalInterval,
) -> Fraction:
    """Return a rigorous lower bound for sup lambda_max(S_W).

    Inputs enclose A=||omega||_2, B=||grad omega||_2, and
    C=||curl(profile residual)||_2 over one similarity-time period.
    Uses the conservative endpoint combination
        1/4 + B_lo^2/A_hi^2 - C_hi/A_lo.
    """
    _require_nonnegative_interval("omega_l2", omega_l2)
    _require_nonnegative_interval("grad_omega_l2", grad_omega_l2)
    _require_nonnegative_interval("residual_l2", residual_l2)
    if omega_l2.lo <= 0:
        raise ValueError("omega_l2 lower bound must be strictly positive")
    return (
        Fraction(1, 4)
        + (grad_omega_l2.lo * grad_omega_l2.lo)
        / (omega_l2.hi * omega_l2.hi)
        - residual_l2.hi / omega_l2.lo
    )


def strain_upper_bound_contradicts(
    strain_upper: RationalInterval,
    required_lower: Fraction,
) -> bool:
    """True only if a certified strain upper bound lies below the requirement."""
    return strain_upper.hi < required_lower
