"""Construct exact Picone witnesses from negative or affine null directions.

This finite-dimensional search depends on signed_picone's scalar witness
checker. It does not verify coefficient/source bounds on a PDE trajectory.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt

from signed_picone import WitnessReceipt, check_witness, rational, witness_cost


@dataclass(frozen=True)
class DirectionWitness:
    kind: str
    interior_node: int
    direction: tuple
    quadratic: F
    boundary_pairing: F
    scale: int
    values: tuple
    receipt: WitnessReceipt

    def as_dict(self):
        return {
            "kind": self.kind,
            "interior_node": self.interior_node,
            "direction": [str(value) for value in self.direction],
            "direction_quadratic": str(self.quadratic),
            "boundary_pairing": str(self.boundary_pairing),
            "integer_scale": self.scale,
            "witness_values": [str(value) for value in self.values],
            "receipt": self.receipt.as_dict(),
        }


@dataclass(frozen=True)
class DirectionSearch:
    status: str
    neutral_null_blocks: int
    witness: DirectionWitness | None

    def as_dict(self):
        return {
            "status": self.status,
            "neutral_null_blocks": self.neutral_null_blocks,
            "witness": None if self.witness is None else self.witness.as_dict(),
            "same_trajectory_envelopes_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def find_noncoercive_witness(times, coefficient_lower, source_lower, initial_lower):
    """Find an exact escaping P1 direction, or report none found.

    A returned witness has a strict, independently recomputed scalar margin.
    Without a direction this does NOT assert finite continuation: a finite
    minimum or an ordinary explicit witness may still yield a contradiction.
    """
    times = tuple(rational(value) for value in times)
    coefficients = tuple(rational(value) for value in coefficient_lower)
    sources = tuple(rational(value) for value in source_lower)
    initial = rational(initial_lower)
    baseline = (F(1),) + (F(0),) * max(len(times) - 1, 0)
    # Use the public reference checker for all mesh/domain validation.
    constant = witness_cost(times, coefficients, sources, baseline)
    n = len(coefficients)
    if n == 1:
        return DirectionSearch("no_interior_variables", 0, None)

    diagonal = [F(0) for _ in range(n + 1)]
    full_off = []
    for i, (coefficient, source) in enumerate(zip(coefficients, sources)):
        width = times[i + 1] - times[i]
        kinetic = 1 / (coefficient * width)
        potential = -source * width / 3
        diagonal[i] += kinetic + potential
        diagonal[i + 1] += kinetic + potential
        full_off.append(-kinetic + potential / 2)
    diagonal = diagonal[1:-1]
    off = full_off[1:-1]
    count = n - 1

    def make_witness(direction, kind, node):
        positive = (F(1), *direction, F(0))
        negative = (F(1), *(-value for value in direction), F(0))
        plus = witness_cost(times, coefficients, sources, positive)
        minus = witness_cost(times, coefficients, sources, negative)
        # Recompute by polarization through the reference witness checker;
        # do not rely solely on the independently assembled matrix.
        quadratic = (plus + minus) / 2 - constant
        pairing = (plus - minus) / 4
        if kind == "null_direction_boundary_coupling":
            if quadratic != 0 or pairing == 0:
                raise ArithmeticError("null direction failed exact polarization check")
        elif quadratic >= 0:
            raise ArithmeticError("negative direction failed exact polarization check")
        gap = max(constant - initial, F(0))
        if quadratic < 0:
            ratio = gap / -quadratic
            magnitude = isqrt(ratio.numerator // ratio.denominator) + 1
        elif quadratic == 0 and pairing != 0:
            ratio = gap / (2 * abs(pairing))
            magnitude = ratio.numerator // ratio.denominator + 1
        else:
            raise ArithmeticError("constructed direction does not escape")
        scale = -magnitude if pairing > 0 else magnitude
        values = (F(1), *(scale * value for value in direction), F(0))
        receipt = check_witness(times, coefficients, sources, values, initial)
        if not receipt.strict_margin_positive:
            raise ArithmeticError("constructed witness failed reference verification")
        return DirectionWitness(
            kind, node + 1, tuple(direction), quadratic, pairing,
            scale, tuple(values), receipt,
        )

    start = 0
    neutral = 0
    while start < count:
        # Zero off-diagonal entries split exact independent blocks. A neutral
        # null direction in one block must not hide an indefinite later block.
        end = start
        while end < count - 1 and off[end] != 0:
            end += 1
        pivots = []
        lower = []
        for node in range(start, end + 1):
            pivot = diagonal[node]
            if node > start:
                factor = off[node - 1] / pivots[-1]
                lower.append(factor)
                pivot -= factor * off[node - 1]
            if pivot > 0:
                pivots.append(pivot)
                continue

            if pivot == 0 and node == end and start > 0:
                # The boundary linear term is supported at the first interior
                # node only. Later disconnected null blocks are neutral.
                neutral += 1
                continue

            direction = [F(0) for _ in range(count)]
            direction[node] = F(1)
            for previous in range(node - 1, start - 1, -1):
                direction[previous] = -lower[previous - start] * direction[previous + 1]
            if pivot < 0:
                witness = make_witness(direction, "negative_ldlt_pivot", node)
                return DirectionSearch("strict_scalar_witness", neutral, witness)

            if node < end:
                coupling = off[node]
                next_diagonal = diagonal[node + 1]
                direction[node + 1] = -coupling / (abs(next_diagonal) + abs(coupling))
                witness = make_witness(direction, "zero_pivot_nonzero_coupling", node)
                return DirectionSearch("strict_scalar_witness", neutral, witness)

            # A zero final pivot is an exact null vector of this whole block.
            pairing = full_off[0] * direction[0]
            if pairing != 0:
                witness = make_witness(direction, "null_direction_boundary_coupling", node)
                return DirectionSearch("strict_scalar_witness", neutral, witness)
            neutral += 1
        start = end + 1

    status = "semidefinite_without_affine_escape" if neutral else "positive_definite_interior"
    return DirectionSearch(status, neutral, None)
