"""Complete exact P1 zero-trace witness search and bounded dyadic refinement.

Search is separate from the existing public witness verifier. A returned
witness is checked there before it can be used. A positive finite matrix or
an exhausted search budget is never reported as continuum/PDE continuation.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from signed_picone import MAX_CELLS, _mesh
from signed_picone_zero_trace import ZeroTraceReceipt, check_zero_trace


@dataclass(frozen=True)
class ZeroTraceSearch:
    status: str
    times: tuple
    coefficient_lower: tuple
    source_lower: tuple
    positive_pivots: tuple
    first_nonpositive_pivot: F | None
    witness: ZeroTraceReceipt | None

    def as_dict(self):
        return {
            "status": self.status,
            "times": [str(value) for value in self.times],
            "coefficient_lower": [str(value) for value in self.coefficient_lower],
            "source_lower": [str(value) for value in self.source_lower],
            "positive_pivots": [str(value) for value in self.positive_pivots],
            "first_nonpositive_pivot": (None if self.first_nonpositive_pivot is None
                                        else str(self.first_nonpositive_pivot)),
            "witness": None if self.witness is None else self.witness.as_dict(),
            "complete_for_this_p1_space": True,
            "continuum_positivity_certified": False,
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def find_zero_trace_witness(times, coefficient_lower, source_lower):
    """Return a nonzero P1 witness of cost <= 0 iff one exists on this mesh.

    At the first nonpositive LDL pivot, back substitution produces a vector
    with exactly that quadratic cost. Zero is sufficient: unlike the affine
    endpoint problem, a neutral null direction is already a certificate.
    Uses O(N) rational operations and storage; integer bit growth is unbounded.
    """
    times, coefficients, sources = _mesh(times, coefficient_lower, source_lower)
    cells = len(coefficients)
    if cells == 1:
        return ZeroTraceSearch("no_interior_variables", times, coefficients,
                               sources, (), None, None)

    diagonal = [F(0) for _ in range(cells + 1)]
    off = []
    for i, (a, source) in enumerate(zip(coefficients, sources)):
        h = times[i + 1] - times[i]
        kinetic = 1 / (a * h)
        potential = -source * h / 3
        diagonal[i] += kinetic + potential
        diagonal[i + 1] += kinetic + potential
        off.append(-kinetic + potential / 2)

    pivots, factors = [], []
    for node in range(1, cells):
        pivot = diagonal[node]
        if node > 1:
            factor = off[node - 1] / pivots[-1]
            factors.append(factor)
            pivot -= factor * off[node - 1]
        if pivot > 0:
            pivots.append(pivot)
            continue

        values = [F(0) for _ in range(cells + 1)]
        values[node] = F(1)
        for previous in range(node - 1, 0, -1):
            values[previous] = -factors[previous - 1] * values[previous + 1]
        witness = check_zero_trace(times, coefficients, sources, values)
        if witness.quadratic_cost != pivot or not witness.nonpositive:
            raise ArithmeticError("LDL proposal failed independent witness verification")
        return ZeroTraceSearch("nonpositive_witness", times, coefficients,
                               sources, tuple(pivots), pivot, witness)

    return ZeroTraceSearch("positive_definite_p1", times, coefficients,
                           sources, tuple(pivots), None, None)


@dataclass(frozen=True)
class DyadicSearch:
    status: str
    refinements: int
    checked_cell_counts: tuple
    result: ZeroTraceSearch

    def as_dict(self):
        return {
            "status": self.status,
            "refinements": self.refinements,
            "checked_cell_counts": list(self.checked_cell_counts),
            "result": self.result.as_dict(),
            "budget_exhaustion_is_inconclusive": True,
            "unbounded_refinement_complete_only_for_strict_negative_cost": True,
            "navier_stokes_blowup_proved": False,
        }


def search_dyadic_zero_trace(times, coefficient_lower, source_lower,
                             *, max_refinements=8, max_cells=MAX_CELLS):
    """Search nested spaces while preserving the original cell envelopes.

    Finite budgets always apply. No PDE/source refinement is inferred: each
    cell is bisected and its original coefficient/source bounds are copied.
    The unlimited mathematical search detects any strictly negative H1_0
    direction for these piecewise-constant envelopes. Equality-only continuum
    cases and bounded search failures have no completeness guarantee.
    """
    if type(max_refinements) is not int or not 0 <= max_refinements <= 20:
        raise ValueError("max_refinements must be an integer between 0 and 20")
    if type(max_cells) is not int or not 1 <= max_cells <= MAX_CELLS:
        raise ValueError("max_cells must be an integer within the supported cell cap")
    times, coefficients, sources = _mesh(times, coefficient_lower, source_lower)
    if len(coefficients) > max_cells:
        raise ValueError("initial mesh exceeds max_cells")
    checked = []
    for level in range(max_refinements + 1):
        result = find_zero_trace_witness(times, coefficients, sources)
        checked.append(len(coefficients))
        if result.witness is not None:
            return DyadicSearch("nonpositive_witness", level, tuple(checked), result)
        if level == max_refinements:
            return DyadicSearch("refinement_budget_exhausted", level,
                                 tuple(checked), result)
        if 2 * len(coefficients) > max_cells:
            return DyadicSearch("cell_budget_exhausted", level, tuple(checked), result)
        refined_times = []
        for left, right in zip(times, times[1:]):
            refined_times.extend((left, (left + right) / 2))
        times = (*refined_times, times[-1])
        coefficients = tuple(value for value in coefficients for _ in range(2))
        sources = tuple(value for value in sources for _ in range(2))
    raise RuntimeError("unreachable refinement state")


if __name__ == "__main__":
    print(json.dumps(search_dyadic_zero_trace([0, 1], [1], [10]).as_dict(),
                     indent=2, sort_keys=True))
