"""Exact rational signed-source Picone witnesses (NS-11-SIGNED).

This checks a finite scalar witness. It does not certify a PDE trajectory,
the supplied coefficient/source envelopes, or Navier--Stokes blow-up.
"""
from dataclasses import dataclass
from fractions import Fraction
import json
import re

F = Fraction
MAX_CELLS = 4096
_RATIONAL = re.compile(r"[+-]?[0-9]+(?:/[1-9][0-9]*)?\Z")


def rational(value):
    """Accept exact integers/Fractions or rational strings, never float/bool."""
    if type(value) is int or type(value) is F:
        return F(value)
    if type(value) is str and len(value) <= 512 and _RATIONAL.fullmatch(value):
        return F(value)
    raise ValueError("expected an exact integer, Fraction, or rational string")


def _mesh(times, coefficient_lower, source_lower):
    times = tuple(rational(v) for v in times)
    coefficients = tuple(rational(v) for v in coefficient_lower)
    sources = tuple(rational(v) for v in source_lower)
    n = len(coefficients)
    if not 1 <= n <= MAX_CELLS:
        raise ValueError("cell count outside supported range")
    if len(times) != n + 1 or len(sources) != n:
        raise ValueError("mesh, coefficient and source lengths disagree")
    if any(times[i + 1] <= times[i] for i in range(n)):
        raise ValueError("time nodes must be strictly increasing")
    if any(a <= 0 for a in coefficients):
        raise ValueError("quadratic coefficient lower bounds must be positive")
    return times, coefficients, sources


def witness_cost(times, coefficient_lower, source_lower, values):
    """Evaluate integral(phi'^2/a_lower - f_lower*phi^2) exactly.

    The input values define one continuous P1 witness, with traces 1 and 0.
    Sources are signed lower bounds: positive values retain favorable credit.
    """
    times, coefficients, sources = _mesh(times, coefficient_lower, source_lower)
    values = tuple(rational(v) for v in values)
    if len(values) != len(times) or values[0] != 1 or values[-1] != 0:
        raise ValueError("witness must match mesh and have endpoint values 1, 0")
    cost = F(0)
    for i, (a, f) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        left, right = values[i:i + 2]
        cost += (right - left) ** 2 / (a * h)
        cost -= f * h * (left * left + left * right + right * right) / 3
    return cost


@dataclass(frozen=True)
class WitnessReceipt:
    initial_lower: F
    cost: F
    margin: F

    @property
    def strict_margin_positive(self):
        return self.margin > 0

    def as_dict(self):
        return {
            "initial_lower": str(self.initial_lower),
            "witness_cost": str(self.cost),
            "strict_margin": str(self.margin),
            "strict_margin_positive": self.strict_margin_positive,
            "conclusion": ("conditional_scalar_noncontinuation"
                           if self.strict_margin_positive else "inconclusive"),
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def check_witness(times, coefficient_lower, source_lower, values, initial_lower):
    initial = rational(initial_lower)
    cost = witness_cost(times, coefficient_lower, source_lower, values)
    return WitnessReceipt(initial, cost, initial - cost)


class NonCoerciveMeshError(ValueError):
    """The interior P1 quadratic form is not positive definite.

    This does not invalidate any explicitly supplied witness. It only rejects
    the claim that solving stationarity yields a unique convex minimum.
    """
    def __init__(self, interior_node, pivot):
        self.interior_node = interior_node
        self.pivot = pivot
        super().__init__(
            f"nonpositive exact LDL pivot at node {interior_node}: {pivot}; "
            "use an explicit witness instead of claiming a convex minimum"
        )


@dataclass(frozen=True)
class P1Minimum:
    cost: F
    values: tuple
    ldlt_pivots: tuple


def minimize_p1(times, coefficient_lower, source_lower):
    """Return the exact P1 minimum only after an exact positive-pivot test.

    Uses O(N) tridiagonal arithmetic operations; rational bit sizes may grow.
    No statement about coercivity on the full continuous H1 space is made.
    """
    times, coefficients, sources = _mesh(times, coefficient_lower, source_lower)
    n = len(coefficients)
    diagonal = [F(0) for _ in range(n + 1)]
    off = []
    for i, (a, f) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        kinetic = 1 / (a * h)
        potential = -f * h / 3
        diagonal[i] += kinetic + potential
        diagonal[i + 1] += kinetic + potential
        off.append(-kinetic + potential / 2)

    if n == 1:
        values, pivots = (F(1), F(0)), ()
    else:
        # A = L D L^T on the interior nodes 1,...,n-1.
        pivots, lower = [], []
        for j in range(n - 1):
            pivot = diagonal[j + 1]
            if j:
                factor = off[j] / pivots[j - 1]
                lower.append(factor)
                pivot -= factor * off[j]
            if pivot <= 0:
                raise NonCoerciveMeshError(j + 1, pivot)
            pivots.append(pivot)
        rhs = [-off[0]] + [F(0) for _ in range(n - 2)]
        for j in range(1, n - 1):
            rhs[j] -= lower[j - 1] * rhs[j - 1]
        interior = [rhs[j] / pivots[j] for j in range(n - 1)]
        for j in range(n - 3, -1, -1):
            interior[j] -= lower[j] * interior[j + 1]
        values = (F(1), *interior, F(0))
        pivots = tuple(pivots)
    return P1Minimum(
        witness_cost(times, coefficients, sources, values), tuple(values), pivots
    )


def demo():
    optimized = minimize_p1([0, F(1, 2), 1], [1, 1], [1, 1])
    signed = check_witness([0, F(1, 2), 1], [1, 1], [1, 1],
                           optimized.values, F(3, 4))
    clipped = check_witness([0, 1], [1], [0], [1, 0], F(3, 4))
    return {
        "task": "NS-11-SIGNED",
        "fixture": "scalar only: m' >= m^2 + 1, m(0) >= 3/4, horizon 1",
        "signed_source": signed.as_dict(),
        "witness": [str(v) for v in optimized.values],
        "exact_positive_pivots": [str(v) for v in optimized.ldlt_pivots],
        "discarding_positive_source": clipped.as_dict(),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, sort_keys=True))
