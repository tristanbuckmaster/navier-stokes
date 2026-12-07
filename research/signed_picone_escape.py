"""Exact P1 Picone witness construction, including noncoercive signed sources.

The result is conditional scalar evidence. Coefficient/source envelopes are
caller hypotheses; this module never verifies a PDE trajectory or blowup.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
import json
import re

F = Fraction
MAX_CELLS = 4096
_RATIONAL = re.compile(r"[+-]?[0-9]+(?:/[1-9][0-9]*)?\Z")


def rational(value):
    """Read exact input; binary floating point and booleans are inadmissible."""
    if type(value) in (int, F):
        return F(value)
    if type(value) is str and len(value) <= 512 and _RATIONAL.fullmatch(value):
        return F(value)
    raise ValueError("expected an exact integer, Fraction, or rational string")


def _mesh(times, coefficient_lower, source_lower):
    n = len(coefficient_lower)
    if not 1 <= n <= MAX_CELLS:
        raise ValueError("cell count outside supported range")
    if len(times) != n + 1 or len(source_lower) != n:
        raise ValueError("mesh, coefficient and source lengths disagree")
    times = tuple(rational(x) for x in times)
    coefficients = tuple(rational(x) for x in coefficient_lower)
    sources = tuple(rational(x) for x in source_lower)
    if any(times[i + 1] <= times[i] for i in range(n)):
        raise ValueError("time nodes must be strictly increasing")
    if any(x <= 0 for x in coefficients):
        raise ValueError("quadratic coefficient lower bounds must be positive")
    return times, coefficients, sources


def _energy(mesh, values):
    times, coefficients, sources = mesh
    result = F(0)
    for i, (a, f) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        left, right = values[i:i + 2]
        result += (right - left) ** 2 / (a * h)
        result -= f * h * (left * left + left * right + right * right) / 3
    return result


def witness_cost(times, coefficient_lower, source_lower, values):
    """Verify the endpoints and independently evaluate one P1 witness."""
    mesh = _mesh(times, coefficient_lower, source_lower)
    values = tuple(rational(x) for x in values)
    if len(values) != len(times) or values[0] != 1 or values[-1] != 0:
        raise ValueError("witness must match the mesh with endpoint values 1, 0")
    return _energy(mesh, values)


@dataclass(frozen=True)
class MeshAnalysis:
    """A finite P1 minimum or an exactly checked direction of escape."""

    kind: str
    values: tuple
    direction: tuple
    curvature: F
    linear_coefficient: F
    pivots: tuple
    free_null_coordinates: int


def _analyze(mesh):
    times, coefficients, sources = mesh
    n = len(coefficients)
    diagonal = [F(0)] * (n + 1)
    off = []
    for i, (a, f) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        kinetic, potential = 1 / (a * h), -f * h / 3
        diagonal[i] += kinetic + potential
        diagonal[i + 1] += kinetic + potential
        off.append(-kinetic + potential / 2)

    count = n - 1
    base = (F(1), *([F(0)] * n))
    if not count:
        return MeshAnalysis("finite_minimum", base, (), F(0), F(0), (), 0)

    d = list(diagonal[1:-1])
    e = list(off[1:-1])
    b = [off[0]] + [F(0)] * (count - 1)
    # Positive elimination: x_i + factor_i*x_(i+1) + shift_i.
    factors, shifts, pivots = [], [], []
    nullity = 0
    for i in range(count):
        pivot = d[i]
        pivots.append(pivot)
        coupling = e[i] if i + 1 < count else F(0)
        if pivot > 0:
            factor, shift = coupling / pivot, b[i] / pivot
            factors.append(factor)
            shifts.append(shift)
            if i + 1 < count:
                d[i + 1] -= coupling * factor
                b[i + 1] -= coupling * shift
            continue

        if pivot == 0 and coupling == 0 and b[i] == 0:
            # A decoupled null coordinate is harmless. Never divide by it.
            factors.append(F(0))
            shifts.append(F(0))
            nullity += 1
            continue

        direction = [F(0)] * count
        direction[i] = F(1)
        if pivot < 0:
            kind = "negative_curvature"
        elif coupling:
            # The remaining 2x2 block starts with a zero pivot. This choice
            # has quadratic value 2*e*t+d_next*t^2 strictly below zero.
            direction[i + 1] = -coupling / (abs(d[i + 1]) + 1)
            kind = "negative_curvature"
        else:
            kind = "null_linear_escape"
        for j in range(i - 1, -1, -1):
            direction[j] = -factors[j] * direction[j + 1]
        full_direction = (F(0), *direction, F(0))
        curvature = _energy(mesh, full_direction)
        plus = tuple(x + y for x, y in zip(base, full_direction))
        linear = _energy(mesh, plus) - _energy(mesh, base) - curvature
        # These checks stay active under -O and guard the search/verify split.
        if kind == "negative_curvature" and curvature >= 0:
            raise ArithmeticError("constructed direction has no negative curvature")
        if kind == "null_linear_escape" and (curvature != 0 or linear == 0):
            raise ArithmeticError("constructed null direction has no linear escape")
        return MeshAnalysis(kind, base, full_direction, curvature, linear,
                            tuple(pivots), nullity)

    interior = [F(0)] * count
    for i in range(count - 1, -1, -1):
        following = interior[i + 1] if i + 1 < count else F(0)
        interior[i] = -shifts[i] - factors[i] * following
    values = (F(1), *interior, F(0))
    return MeshAnalysis("finite_minimum", values, (), F(0), F(0),
                        tuple(pivots), nullity)


def analyze_mesh(times, coefficient_lower, source_lower):
    """Classify the affine P1 quadratic form in O(N) rational operations.

    This is a statement about the supplied finite space, not coercivity on
    the full continuous H1 space. Rational bit lengths are not constant.
    """
    return _analyze(_mesh(times, coefficient_lower, source_lower))


@dataclass(frozen=True)
class WitnessReceipt:
    initial_lower: F
    cost: F
    values: tuple
    method: str
    multiplier: F

    @property
    def margin(self):
        return self.initial_lower - self.cost

    def as_dict(self):
        strict = self.margin > 0
        return {
            "initial_lower": str(self.initial_lower),
            "witness_cost": str(self.cost),
            "strict_margin": str(self.margin),
            "strict_margin_positive": strict,
            "witness": [str(x) for x in self.values],
            "construction_method": self.method,
            "direction_multiplier": str(self.multiplier),
            "conclusion": "conditional_scalar_noncontinuation" if strict else "inconclusive",
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def construct_witness(times, coefficient_lower, source_lower, initial_lower):
    """Find a strict scalar witness whenever the finite P1 problem permits.

    A finite minimum at or above initial_lower is returned as inconclusive.
    Negative-curvature and null-linear escape give a strict witness for any
    finite rational initial bound. Every returned witness is re-evaluated.
    """
    mesh = _mesh(times, coefficient_lower, source_lower)
    initial = rational(initial_lower)
    analysis = _analyze(mesh)
    multiplier = F(0)
    values = analysis.values
    if analysis.kind != "finite_minimum":
        base_cost = _energy(mesh, values)
        gap = max(base_cost - initial, F(0))
        if analysis.curvature < 0:
            ratio = gap / -analysis.curvature
            scale = isqrt(ratio.numerator // ratio.denominator) + 1
        else:
            ratio = gap / abs(analysis.linear_coefficient)
            scale = ratio.numerator // ratio.denominator + 1
        multiplier = F(-scale if analysis.linear_coefficient > 0 else scale)
        values = tuple(x + multiplier * y
                       for x, y in zip(values, analysis.direction))
    cost = witness_cost(times, coefficient_lower, source_lower, values)
    if analysis.kind != "finite_minimum" and cost >= initial:
        raise ArithmeticError("escape construction failed strict witness verification")
    return WitnessReceipt(initial, cost, values, analysis.kind, multiplier)


def demo():
    return {
        "task": "NS-11-SIGNED-ESCAPE-20261207",
        "scope": "exact finite P1 scalar examples; no PDE source envelopes",
        "negative_curvature": construct_witness(
            [0, F(1, 2), 1], [1, 1], [16, 16], -100).as_dict(),
        "null_linear_escape": construct_witness(
            [0, F(1, 2), 1], [1, 1], [12, 12], -100).as_dict(),
        "harmless_null_mode": construct_witness(
            [0, 1, 2], [1, 1], [-6, 12], 3).as_dict(),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
