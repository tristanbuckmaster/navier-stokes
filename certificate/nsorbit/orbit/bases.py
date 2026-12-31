



















import math
from math import comb

import numpy as np
from flint import arb, arb_poly, fmpq, fmpq_mat, fmpq_poly

from ..arith.precision import working_precision

__all__ = [
    "BITS", "is_hermite", "degree_of", "dimension", "band_width",
    "locate_cell", "cell_of", "hermite_exact", "hermite_arb",
    "hermite_values", "constant_values",
]

BITS = 300

_exact_cells = {}
_ball_cells = {}


def is_hermite(space):
    return (isinstance(space, (tuple, list)) and len(space) == 5
            and isinstance(space[0], str))


def degree_of(space):

    return space[3] + space[2] - 2


def kind(space):
    if space[0] not in ("hs", "bs"):
        raise ValueError("a space is Hermite (hs) or B-spline (bs)")
    return space[0]


def dimension(space):

    if kind(space) == "hs":
        return (len(space[1]) - 1) * (space[3] - 1) + space[2]
    return len(space[1]) - space[2] - 1


def band_width(space):

    if kind(space) == "hs":
        return space[2] + space[3] - 1
    return space[2] + 1


def locate_cell(space, a, b):

    knots = np.asarray(space[1])
    cell = int(np.searchsorted(knots, a, side="right")) - 1
    if not knots[cell] <= a < b <= knots[cell + 1]:
        raise ValueError("[a, b] is not inside one cell of the space")
    if kind(space) == "hs":
        nl, p = space[2], space[3]
        return cell, cell * (p - 1), p + nl - 2
    d = space[2]
    if not d <= cell <= len(knots) - d - 2:
        raise ValueError("cell outside the clamped knot vector")
    return cell, cell - d, d


def cell_of(space, breaks):


    ends = np.asarray(space[1])
    fine = np.asarray(breaks, float)
    owner = np.searchsorted(ends, fine[:-1], side="right") - 1
    inside = (owner >= 0).all() and (owner < len(ends) - 1).all()
    if not (inside and (ends[owner] <= fine[:-1]).all()
            and (fine[1:] <= ends[owner + 1]).all()):
        raise ValueError(
            "a cell of the refinement is not inside one cell of the space")
    return owner


def exact(x):

    return fmpq(*float(x).as_integer_ratio())


def jets(nl):


    size = 2 * nl
    if size == 0:
        return []
    rows = [[math.perm(power, order) * end ** (power - order)
             if power >= order else 0
             for power in range(size)]
            for end in (-1, 1) for order in range(nl)]
    coefficients = fmpq_mat(rows).inv()
    return [fmpq_poly([coefficients[power, a] for power in range(size)])
            for a in range(size)]


def jacobi(k, alpha):


    below = fmpq_poly([-1, 1])
    above = fmpq_poly([1, 1])
    total = fmpq_poly([0])
    for i in range(k + 1):
        total += (comb(k + alpha, i) * comb(k + alpha, k - i)
                  * below ** (k - i) * above ** i)
    return total / 2 ** k


def normaliser(k, alpha):




    square = fmpq(2 ** (2 * alpha + 1) * math.factorial(k + alpha) ** 2,
                  (2 * k + 2 * alpha + 1) * math.factorial(k)
                  * math.factorial(k + 2 * alpha))
    with working_precision(BITS):
        return exact(float(arb(square).rsqrt().mid()))


def test_symmetries(funcs, nl, p):


    n = len(funcs)
    for i, f in enumerate(funcs):
        g = f
        for d in range(nl):
            if g(-1) != int(i == d) or g(1) != int(i == n - nl + d):
                raise ArithmeticError("end values of the Hermite basis")
            g = g.derivative()
        if i < nl:
            partner, sign = n - nl + i, (-1) ** i
        elif i >= n - nl:
            partner, sign = i - (n - nl), (-1) ** (i - (n - nl))
        else:
            partner, sign = i, (-1) ** (i - nl)
        if (f.degree() > p + nl - 2
                or f(fmpq_poly([0, -1])) != sign * funcs[partner]):
            raise ArithmeticError("degree or symmetry of the Hermite basis")


def hermite_exact(nl, p):


    key = (nl, p)
    if key not in _exact_cells:
        v = jets(nl)
        weight = fmpq_poly([1, 0, -1]) ** nl
        bubbles = [jacobi(k, 2 * nl) * weight * normaliser(k, 2 * nl)
                   for k in range(p - nl - 1)]
        funcs = v[:nl] + bubbles + v[nl:]
        test_symmetries(funcs, nl, p)
        _exact_cells[key] = funcs
    return _exact_cells[key]


def hermite_arb(nl, p):


    key = (nl, p)
    if key not in _ball_cells:
        with working_precision(BITS):
            current = hermite_exact(nl, p)
            table = [[arb_poly(f) for f in current]]
            for _ in range(3):
                current = [f.derivative() for f in current]
                table.append([arb_poly(f) for f in current])
        _ball_cells[key] = table
    return _ball_cells[key]


def hermite_values(space, cell, t):


    ends, nl, p, scales = space[1], space[2], space[3], space[4]
    left = arb(exact(ends[cell]))
    half = (arb(exact(ends[cell + 1])) - left) / 2
    xi = (t - left) / half - 1
    factors = ([(half / arb(exact(scales[cell]))) ** a for a in range(nl)]
               + [arb(1)] * (p - nl - 1)
               + [(half / arb(exact(scales[cell + 1]))) ** a
                  for a in range(nl)])
    out = []
    for order, derivative_polynomials in enumerate(hermite_arb(nl, p)):
        chain = half ** order
        out.append([poly(xi) * (factor / chain)
                    for poly, factor in zip(derivative_polynomials, factors)])
    return out


def constant_values():

    return [[arb(1)], [arb(0)], [arb(0)], [arb(0)]]
