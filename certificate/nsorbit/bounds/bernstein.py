









import numpy as np
from flint import arb, fmpq

from ..arith.checks import require
from ..arith.precision import working_precision

EPS = 2.0 ** -50
EPS4 = 4 * EPS


class MidRad:


    __array_ufunc__ = None
    __array_priority__ = 5000

    def __init__(self, mid, rad=None):
        self.mid = np.asarray(mid)
        if rad is None:
            self.rad = np.zeros(self.mid.shape)
        else:
            self.rad = np.broadcast_to(np.asarray(rad, float), self.mid.shape)

    @staticmethod
    def lift(value):
        if isinstance(value, MidRad):
            return value
        return MidRad(np.asarray(value))

    @property
    def shape(self):
        return self.mid.shape

    @property
    def ndim(self):
        return self.mid.ndim

    def __len__(self):
        return len(self.mid)

    def __getitem__(self, index):
        return MidRad(self.mid[index], self.rad[index])

    def __neg__(self):
        return MidRad(-self.mid, self.rad)

    def __add__(self, other):
        other = MidRad.lift(other)
        total = self.mid + other.mid

        return MidRad(total, (self.rad + other.rad + EPS * abs(total)) * (1 + EPS))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-MidRad.lift(other))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        other = MidRad.lift(other)
        product = self.mid * other.mid

        spread = abs(self.mid) * other.rad + abs(other.mid) * self.rad + self.rad * other.rad
        return MidRad(product, (spread + EPS4 * abs(product) + 1e-300) * (1 + EPS4))

    __rmul__ = __mul__

    def __truediv__(self, divisor):
        require(not isinstance(divisor, MidRad), "the divisor is a plain number")

        return self * (1. / divisor) + MidRad(0 * self.mid, EPS4 * (abs(self.mid) + self.rad) / abs(divisor))

    def __pow__(self, exponent):
        if exponent == 1:
            return self
        return self * self ** (exponent - 1)

    def upper(self):

        return (abs(self.mid) + self.rad) * (1 + EPS4)

    def lower(self):

        return np.maximum(abs(self.mid) * (1 - EPS4) - self.rad, 0)


def _from_balls(balls):

    if isinstance(balls[0], list):
        mid = np.array([[float(ball.mid()) for ball in row] for row in balls])
        rad = np.array([[float(ball.rad()) for ball in row] for row in balls])
    else:
        mid = np.array([float(ball.mid()) for ball in balls])
        rad = np.array([float(ball.rad()) for ball in balls])

    return MidRad(mid, rad * (1 + 1e-10) + abs(mid) * 2.0 ** -52 + 1e-300)


def _rational(value):

    return fmpq(*float(value).as_integer_ratio())


def knot_spans(knots, deg, breaks):

    knots = np.asarray(knots, float)
    breaks = np.asarray(breaks, float)
    distinct = np.unique(knots)
    inner = distinct[(distinct >= breaks[0]) & (distinct <= breaks[-1])]
    require(np.isin(inner, breaks).all(), "every knot inside the mesh is a breakpoint")
    mu = np.searchsorted(knots, (breaks[:-1] + breaks[1:]) / 2, side='right') - 1
    require((mu >= deg).all() and (mu <= len(knots) - deg - 2).all(), "every cell carries deg+1 B-splines of the knot vector")
    return mu


def blossom(knots_q, deg, mu, args):

    points = [[fmpq(1) if k == i else fmpq(0) for k in range(deg + 1)] for i in range(deg + 1)]
    for level in range(1, deg + 1):
        u = args[level - 1]
        for i in range(deg, level - 1, -1):
            lo = knots_q[mu - deg + i]
            hi = knots_q[mu + i + 1 - level]
            w = (u - lo) / (hi - lo)
            points[i] = [(1 - w) * p + w * q for p, q in zip(points[i - 1], points[i])]
    return points[deg]


def bezier_extraction(knots, deg, breaks):

    knots = np.asarray(knots, float)
    mu = knot_spans(knots, deg, breaks)
    knots_q = [_rational(value) for value in knots]
    W = np.zeros((len(mu), deg + 1, deg + 1))
    for cell, span in enumerate(mu):
        a, b = _rational(breaks[cell]), _rational(breaks[cell + 1])
        for j in range(deg + 1):

            exact = blossom(knots_q, deg, span, [a] * (deg - j) + [b] * j)
            W[cell, j] = [float(w.p) / float(w.q) for w in exact]
    return W, mu - deg


def differenced_coefficients(coef, err, knots, deg, axis):

    coef = np.moveaxis(coef, axis, 0)
    err = np.moveaxis(err, axis, 0)
    gap = knots[deg + 1:-1] - knots[1:-deg - 1]
    factor = (deg / gap).reshape((-1,) + (1,) * (coef.ndim - 1))
    difference = (coef[1:] - coef[:-1]) * factor.astype(np.longdouble)
    size = (abs(coef[1:]) + abs(coef[:-1])).astype(float)


    bound = ((err[1:] + err[:-1]) * factor + 2.0 ** -61 * size * factor
             + 2.0 ** -51 * abs(difference).astype(float)) * (1 + 1e-12)
    return np.moveaxis(difference, 0, axis), np.moveaxis(bound, 0, axis)


def cell_ball(a, b):

    lo, hi = arb(_rational(a)), arb(_rational(b))
    return (lo + hi) / 2 + arb(0, 1) * ((hi - lo) / 2)


def cell_ranges(f, points):

    values = [f(arb(_rational(p))) for p in points]
    return [u.union(v) for u, v in zip(values[:-1], values[1:])]


class SplineCells:


    def __init__(self, L0, rc, breaks_t, breaks_x):
        self.L0 = L0
        self.rc = rc
        self.breaks_t = np.asarray(breaks_t, float)
        self.breaks_x = np.asarray(breaks_x, float)
        self._weights = {}
        with working_precision(128):
            t_cells = [cell_ball(a, b) for a, b in zip(self.breaks_t[:-1], self.breaks_t[1:])]
            x_cells = [cell_ball(a, b) for a, b in zip(self.breaks_x[:-1], self.breaks_x[1:])]
            self.t = _from_balls(t_cells)
            self.s = _from_balls([1 - t for t in t_cells])
            self.x = _from_balls(x_cells)
            if ((self.breaks_x[:-1] < 0) & (self.breaks_x[1:] > 0)).any():
                self.q = _from_balls([1 - x * x for x in x_cells])
            else:

                self.q = _from_balls(cell_ranges(lambda x: 1 - x * x, self.breaks_x))
        q_lo = np.maximum(self.q.mid - self.q.rad, 0)
        q_hi = self.q.mid + self.q.rad
        self.Q = MidRad((np.sqrt(q_hi) + np.sqrt(q_lo)) / 2,
                        (np.sqrt(q_hi) - np.sqrt(q_lo)) / 2 * (1 + 1e-12) + 1e-15)

    def extraction(self, axis, knots, deg):

        key = (axis, tuple(knots), deg)
        if key not in self._weights:
            breaks = self.breaks_t if axis == 't' else self.breaks_x
            self._weights[key] = bezier_extraction(knots, deg, breaks)
        return self._weights[key]


def bernstein_hull(cells, coef, err, knots_t, deg_t, knots_x, deg_x):

    W_t, first_t = cells.extraction('t', knots_t, deg_t)
    W_x, first_x = cells.extraction('x', knots_x, deg_x)
    rows_t = first_t[:, None] + np.arange(deg_t + 1)
    rows_x = first_x[:, None] + np.arange(deg_x + 1)

    def on_cells(a):

        in_t = np.einsum('cja,cal->cjl', W_t, a[rows_t])
        return np.einsum('cjnb,nmb->cjnm', in_t[:, :, rows_x], W_x)

    bernstein = on_cells(coef)
    size = on_cells(abs(coef) + err).max(axis=(1, 3))
    coefficient_error = on_cells(err).max(axis=(1, 3))
    real, imag = bernstein.real, bernstein.imag
    real_max, real_min = real.max(axis=(1, 3)), real.min(axis=(1, 3))
    imag_max, imag_min = imag.max(axis=(1, 3)), imag.min(axis=(1, 3))
    mid = (real_max + real_min) / 2 + 1j * (imag_max + imag_min) / 2
    rad = np.hypot((real_max - real_min) / 2, (imag_max - imag_min) / 2)
    return MidRad(mid, rad * (1 + 1e-12) + coefficient_error * (1 + 1e-12) + 1e-13 * size)
