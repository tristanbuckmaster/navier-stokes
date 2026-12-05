"""Exact-rational exponents for DSS pressure cutoff fluxes.

The analytic estimate is recorded in PRESSURE_FLUX_WEAK_LORENTZ.md.
This module checks only Lorentz and annular scaling exponents.
"""
from fractions import Fraction


def _fraction(value: int | str | Fraction) -> Fraction:
    if isinstance(value, bool):
        raise ValueError("booleans are not exact rational inputs")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, (int, str)):
        return Fraction(value)
    raise TypeError("use an int, rational string, or Fraction")


def _dimension(dimension: int) -> int:
    if isinstance(dimension, bool) or not isinstance(dimension, int):
        raise ValueError("dimension must be an integer")
    if dimension < 2:
        raise ValueError("dimension must be at least two")
    return dimension


def pressure_weak_lorentz_exponent(
    alpha: int | str | Fraction, dimension: int = 3
) -> Fraction:
    """Return p=d/(2 alpha) for W tensor W and canonical pressure.

    The Calderon-Zygmund step on L^(p,infinity) requires p>1,
    equivalently 0 < alpha < d/2.
    """
    d = _dimension(dimension)
    a = _fraction(alpha)
    if a <= 0:
        raise ValueError("alpha must be positive")
    p = Fraction(d, 1) / (2 * a)
    if p <= 1:
        raise ValueError("the pressure Lorentz exponent must exceed one")
    return p


def lorentz_local_l1_volume_exponent(
    p: int | str | Fraction, dimension: int = 3
) -> Fraction:
    """Return b in integral_E |f| <= C ||f||_(p,infty) R**b, |E|~R**d."""
    d = _dimension(dimension)
    exponent = _fraction(p)
    if exponent <= 1:
        raise ValueError("the local L1 embedding requires p>1")
    return d * (1 - 1 / exponent)


def pressure_cutoff_flux_exponent(
    alpha: int | str | Fraction, dimension: int = 3
) -> Fraction:
    """Return the R exponent in integral Q W.grad(chi_R^2).

    Assumptions: W is uniformly in L^(d/alpha,infinity), is O(R^-alpha)
    on the cutoff annulus, and Q is the canonical Riesz pressure.
    """
    d = _dimension(dimension)
    a = _fraction(alpha)
    p = pressure_weak_lorentz_exponent(a, d)
    local_l1 = lorentz_local_l1_volume_exponent(p, d)
    return local_l1 - a - 1


def pressure_flux_decay_threshold(dimension: int = 3) -> Fraction:
    """Return alpha threshold (d-1)/3 for a vanishing pressure flux."""
    d = _dimension(dimension)
    return Fraction(d - 1, 3)


def pressure_cutoff_flux_vanishes(
    alpha: int | str | Fraction, dimension: int = 3
) -> bool:
    """Whether the derived annular power is strictly negative."""
    return pressure_cutoff_flux_exponent(alpha, dimension) < 0
