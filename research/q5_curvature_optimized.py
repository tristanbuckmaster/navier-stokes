"""Directed rational enclosure of the optimal scalar curvature/variance bound.

PDE envelopes are caller hypotheses. No floating-point root is used, and no
finite scalar certificate is promoted to a Navier--Stokes result.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt
import json

if __package__:
    from .signed_picone_escape import MAX_CELLS, rational, construct_witness
else:
    from signed_picone_escape import MAX_CELLS, rational, construct_witness

MAX_BITS = 16384
MAX_ROOT_PRECISION = 256


def _exact(value):
    value = rational(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > MAX_BITS:
        raise ValueError("exact input exceeds the supported bit length")
    return value


def _precision(bits):
    if type(bits) is not int or not 1 <= bits <= MAX_ROOT_PRECISION:
        raise ValueError("root precision must be an integer from 1 through 256")


def sqrt_enclosure(value, *, bits=64):
    """Return dyadic lo, hi with lo^2 <= value <= hi^2 and hi-lo <= 2^-bits."""
    _precision(bits)
    value = _exact(value)
    if value < 0:
        raise ValueError("square-root input must be nonnegative")
    scale = 1 << bits
    integer = isqrt((value.numerator << (2 * bits)) // value.denominator)
    lo = F(integer, scale)
    hi = lo if lo * lo == value else F(integer + 1, scale)
    return lo, hi


@dataclass(frozen=True)
class SourceEnclosure:
    lower: F
    upper: F
    regime: str
    precision_bits: int

    def as_dict(self):
        return {"lower": str(self.lower), "upper": str(self.upper),
                "regime": self.regime, "precision_bits": self.precision_bits,
                "exact": self.lower == self.upper}


def optimized_source_enclosure(pressure_swirl_lower, curvature_upper, viscosity,
                               variance_lower=0, *, bits=64):
    """Enclose P + inf_{v>=S} (7v - nu*sqrt(v H)) for exact P,H,nu,S.

    H and S are nonnegative upper/lower bounds, respectively. The returned
    lower endpoint is a valid source lower bound. The upper endpoint bounds
    this *optimal lower-bound formula*, not the actual PDE source.
    """
    _precision(bits)
    p, h, nu, s = map(_exact, (pressure_swirl_lower, curvature_upper,
                              viscosity, variance_lower))
    if min(h, nu, s) < 0:
        raise ValueError("curvature, viscosity and variance must be nonnegative")
    debt = nu * nu * h
    if debt == 0:
        exact = p + 7 * s
        return SourceEnclosure(exact, exact, "zero_curvature_debt", bits)
    baseline = p - debt / 28
    if debt >= 196 * s:
        return SourceEnclosure(baseline, baseline, "interior_minimum", bits)
    # The constrained minimizer is v=S. A rounded-up root is subtracted,
    # giving a directed lower bound. Keep the baseline if precision is coarse.
    root_lo, root_hi = sqrt_enclosure(debt * s, bits=bits)
    lo = max(baseline, p + 7 * s - root_hi)
    hi = p + 7 * s - root_lo
    return SourceEnclosure(lo, hi, "variance_boundary", bits)


def evaluate_optimized_cells(times, pressure_swirl_lower, curvature_upper,
                             viscosity, initial_lower, *, variance_lower=None,
                             bits=64):
    """Pass verified-in-arithmetic lower endpoints into the signed P1 receiver."""
    _precision(bits)
    count = len(pressure_swirl_lower)
    if not 1 <= count <= MAX_CELLS or len(curvature_upper) != count:
        raise ValueError("pressure and curvature cell counts are invalid")
    if variance_lower is None:
        variance_lower = [0] * count
    if len(variance_lower) != count:
        raise ValueError("variance and pressure cell counts disagree")
    bounds = tuple(optimized_source_enclosure(p, h, viscosity, s, bits=bits)
                   for p, h, s in zip(pressure_swirl_lower, curvature_upper,
                                      variance_lower))
    receipt = construct_witness(times, [1] * count,
                                [bound.lower for bound in bounds], initial_lower)
    return {
        "task": "NS-11-CURVATURE-OPTIMIZER-20261207",
        "scope": "conditional scalar bound with directed rational square roots",
        "source_formula_enclosures": [bound.as_dict() for bound in bounds],
        "witness_receipt": receipt.as_dict(),
        "pressure_swirl_bounds_verified": False,
        "curvature_bounds_verified": False,
        "variance_bounds_verified": False,
        "same_trajectory_envelopes_verified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps({
        "example_only": True,
        "description": "synthetic P>=0, H<=28, variance>=1, nu=1, m0>=1/2",
        "result": evaluate_optimized_cells([0, 1], [0], [28], 1, "1/2",
                                           variance_lower=[1], bits=32),
    }, indent=2, sort_keys=True))
