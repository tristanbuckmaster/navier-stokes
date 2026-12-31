








from math import ceil, log

import numpy as np
from flint import fmpq, fmpq_poly

from ..arith.balls import Ball, Exact
from .tables import arb_to_ball, dimension, locate_cell

__all__ = [
    "TABLE_REL_ERR", "ZERO", "is_zero", "balls_of_arbs", "BoxPolynomial",
    "join_degrees", "count_degree", "spline_pieces", "inner_knot_multiplicity",
    "refine_breaks",
]

TABLE_REL_ERR = 2.0 ** -104
ZERO = Exact(0, 0, True)


def is_zero(v):

    return isinstance(v, Exact) and v.zero()


def balls_of_arbs(values):

    parts = np.array([arb_to_ball(v) for v in values])
    return Ball.from_data(parts[:, 0], parts[:, 1], parts[:, 2])


def _as_polynomial(v):

    if isinstance(v, BoxPolynomial):
        return v
    return BoxPolynomial({(): v if isinstance(v, Ball) else Exact.of(v)})


class BoxPolynomial:



    __array_priority__ = 2000

    def __init__(self, terms):
        self.terms = {g: c for g, c in terms.items() if not is_zero(c)}

    of = staticmethod(_as_polynomial)

    def __add__(self, other):
        other = _as_polynomial(other)
        monomials = {**self.terms, **other.terms}
        return BoxPolynomial({
            g: self.terms.get(g, ZERO) + other.terms.get(g, ZERO)
            for g in monomials
        })

    __radd__ = __add__

    def __neg__(self):
        return BoxPolynomial({g: -c for g, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-_as_polynomial(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):

        product = {}
        for g, a in self.terms.items():
            for h, b in _as_polynomial(other).terms.items():
                gh = tuple(sorted(g + h))
                product[gh] = product.get(gh, ZERO) + a * b
        return BoxPolynomial(product)

    __rmul__ = __mul__


def join_degrees(first, second):


    if first is None:
        return second
    if second is None:
        return first
    p_t = min(first[1], second[1])
    p_s = min(first[2], second[2])
    p_y = min(first[5], second[5])
    p_v = min(first[6], second[6])
    p_d = max(first[3], second[3])
    n_t = max(e[0] + (e[1] - p_t) + (e[2] - p_s) + 2 * (p_d - e[3])
              for e in (first, second))
    n_x = max(e[4] + (e[5] - p_y) + (e[6] - p_v) for e in (first, second))
    return (n_t, p_t, p_s, p_d, n_x, p_y, p_v)


_SAME_DEGREE = ("neg", "conj", "real", "imag", "times_i", "scale2", "to_complex")


def count_degree(node, leaf, seen):


    key = id(node)
    if key in seen:
        return seen[key][0]
    op, args = node.op, node.args
    if op == "symbol":
        degree = leaf(args[0])
    elif op == "const":
        degree = (0,) * 7
    elif op == "add":
        degree = join_degrees(count_degree(args[0], leaf, seen),
                              count_degree(args[1], leaf, seen))
    elif op == "mul":
        left = count_degree(args[0], leaf, seen)
        right = count_degree(args[1], leaf, seen)
        degree = tuple(a + b for a, b in zip(left, right))
    elif op == "inv":
        base = args[0]
        if not (base.op == "symbol" and base.args[0][0] in ("r", "q")):
            raise ValueError("an integrand may contain 1/r and 1/q only")
        degree = tuple(-e for e in count_degree(base, leaf, seen))
    elif op in _SAME_DEGREE:
        degree = count_degree(args[0], leaf, seen)
    else:
        raise ValueError("no degree rule for " + op)
    seen[key] = (degree, node)
    return degree


def _rational(x):

    return fmpq(*float(x).as_integer_ratio())


def spline_pieces(spline):



    knots = [_rational(v) for v in spline["KT"]]
    deg = int(spline["d"])
    coefficients = [_rational(v) for v in np.ravel(spline["C"])]
    space = ("bs", tuple(map(float, spline["KT"])), deg)
    if len(coefficients) != dimension(space):
        raise ValueError("the spline has the wrong number of coefficients")
    t = fmpq_poly([0, 1])

    def on_cell(a, b):
        span = locate_cell(space, a, b)[0]

        basis = [fmpq_poly([1])]
        for k in range(1, deg + 1):
            raised = [fmpq_poly([0]) for _ in range(k + 1)]
            for r, f in enumerate(basis):
                i = span - k + 1 + r
                w = (t - knots[i]) / (knots[i + k] - knots[i])
                raised[r] = raised[r] + (1 - w) * f
                raised[r + 1] = raised[r + 1] + w * f
            basis = raised
        total = fmpq_poly([0])
        for j in range(deg + 1):
            total = total + coefficients[span - deg + j] * basis[j]
        return total

    return on_cell


def inner_knot_multiplicity(knots, deg):

    interior = np.asarray(knots, float)[deg + 1:len(knots) - deg - 1]
    _, counts = np.unique(interior, return_counts=True)
    return int(counts.max()) if len(counts) else 0


def refine_breaks(breaks, ratio):


    out = set(breaks)
    step = log(ratio)
    for l, r in zip(breaks[:-2], breaks[1:-1]):
        m = ceil(log((1 - l) / (1 - r)) / step)
        q = (1 - r) / (1 - l)
        out |= {1 - (1 - l) * q ** (i / m) for i in range(1, m)}
        if l:
            growth = r / l
            m = ceil(log(growth) / step)
            out |= {l * growth ** (i / m) for i in range(1, m)}
    return sorted(out)
