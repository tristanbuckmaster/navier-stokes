













import math
from fractions import Fraction

import numpy as np
from flint import arb, arb_poly, fmpq

from ..arith.balls import Ball, BandTable, Exact
from ..arith.checks import require
from ..arith.precision import working_precision
from ..orbit.bases import cell_of, degree_of, hermite_values, is_hermite
from .arb_tables import ball_vector, band_table, exact_ball

PRECISION = 300

ZERO = Exact(0, 0, True)


NODE_DEGREES = {
    'x': (0, 0, 0, 0, 1, 0, 1),
    'q': (0, 0, 0, 0, 0, 1, 1),
    'r': (0, 1, -1, 0, 0, 0, 1),
    'K': (0, 2, 0, 1, 0, 0, 1),
    'K1': (0, 2, 2, 2, 0, 0, 1),
    'K2': (2, 2, 2, 3, 0, 0, 1),
}

DEGREE_KEEPING = ('neg', 'conj', 'real', 'imag', 'times_i', 'scale2', 'to_complex')


def is_zero(v):
    return isinstance(v, Exact) and v.zero()


class BoxPoly:


    def __init__(self, terms):
        self.terms = {m: c for m, c in terms.items() if not is_zero(c)}

    @staticmethod
    def of(v):
        if isinstance(v, BoxPoly):
            return v
        if isinstance(v, Ball):
            return BoxPoly({(): v})
        return BoxPoly({(): Exact.of(v)})

    def __add__(self, other):
        other = BoxPoly.of(other)
        monomials = {**self.terms, **other.terms}
        return BoxPoly({m: self.terms.get(m, ZERO) + other.terms.get(m, ZERO)
                        for m in monomials})

    __radd__ = __add__

    def __neg__(self):
        return BoxPoly({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        product = {}
        for left, lc in self.terms.items():
            for right, rc in BoxPoly.of(other).terms.items():
                m = tuple(sorted(left + right))
                product[m] = product.get(m, ZERO) + lc * rc
        return BoxPoly(product)

    __rmul__ = __mul__

    def __pow__(self, n):
        return self if n == 1 else self * self ** (n - 1)

    def __getitem__(self, index):
        return BoxPoly({m: c[index] for m, c in self.terms.items()})


class _WeightPoly(BoxPoly):


    def __rmul__(self, other):
        return BoxPoly.__mul__(self, Exact(other) if isinstance(other, int) else other)


def join_degrees(a, b, same_parity=False):

    if a is None or b is None:
        return a or b
    if same_parity:
        require(float(a[5] - b[5]).is_integer(),
                'half-integer powers of q must agree in a sum')
    low_t, low_s, high_d, low_q = min(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3]), min(a[5], b[5])

    n_t = max(g[0] + g[1] - low_t + g[2] - low_s + 2 * (high_d - g[3]) for g in (a, b))
    n_x = max(g[4] + 2 * (g[5] - low_q) for g in (a, b))
    return (n_t, low_t, low_s, high_d, n_x, low_q, min(a[6], b[6]))


def count_degree(node, leaf, seen, same_parity=False):

    key = id(node)
    if key not in seen:
        def degree(arg):
            return count_degree(arg, leaf, seen, same_parity)

        op = node.op
        if op == 'symbol':
            value = leaf(node.args[0])
        elif op == 'const':
            value = (0, 0, 0, 0, 0, 0, 1)
        elif op == 'add':
            value = join_degrees(degree(node.args[0]), degree(node.args[1]), same_parity)
        elif op == 'mul':
            a = degree(node.args[0])
            b = degree(node.args[1])
            value = tuple(a[k] + b[k] for k in range(6)) + (min(a[6], b[6]),)
        elif op == 'inv':
            base = node.args[0]
            a = degree(base)
            require(a[0] == a[3] == a[4] == 0 and base.op == 'symbol'
                    and base.args[0][0] in ('r', 'q'), 'reciprocal of r or q only')
            value = (0, -a[1], -a[2], 0, 0, -a[5], a[6])
        else:
            require(op in DEGREE_KEEPING, 'operation without a degree rule')
            value = degree(node.args[0])
        seen[key] = (value, node)
    require(seen[key][1] is node, 'degree cache')
    return seen[key][0]


def leaf_degrees(grid, tile, first=False, degree_cap=None):

    def leaf(name):
        if name[0] != 'J':
            return NODE_DEGREES[name[0]]
        f = tile.scalars[name[1]]
        n_D, n_dx = name[2], name[3]
        pow_t, pow_s = f.e
        deg_t, deg_x = f.degree
        if degree_cap is not None:
            if is_hermite(f.t_space):
                deg_t = min(deg_t, degree_cap[0])
            if is_hermite(f.x_space):
                deg_x = min(deg_x, degree_cap[1])

        moved = f.vanishing_rows if first else 0
        deg_t = deg_t - moved
        pow_t = pow_t + moved

        if f.kq >= n_dx:
            x_part = (deg_x + f.kx + n_dx, f.kq - n_dx)
        else:
            x_part = (max(deg_x + f.kx + 2 * f.kq - n_dx, 0), 0)
        return (deg_t + n_D, pow_t, pow_s, 0) + x_part + (1,)

    return leaf


def exact_knots(knots):
    return [exact_ball(v) for v in knots]


def bspline_jets(knots, d, mu, t, orders=3):



    N_by_degree = [[arb(1)]]
    for k in range(1, d + 1):
        lower = N_by_degree[-1]
        upper = [arb(0)] * (k + 1)
        for m in range(k):
            j = mu - k + 1 + m
            ratio = (t - knots[j]) / (knots[j + k] - knots[j])
            upper[m] = upper[m] + (1 - ratio) * lower[m]
            upper[m + 1] = upper[m + 1] + ratio * lower[m]
        N_by_degree.append(upper)
    jets = [N_by_degree[d]]
    for order in range(1, orders + 1):
        if order > d:
            jets.append([arb(0)] * (d + 1))
            continue

        coeffs = N_by_degree[d - order]
        for k in range(d - order + 1, d + 1):
            raised = [arb(0)] * (k + 1)
            for m in range(k):
                j = mu - k + 1 + m
                step = k * coeffs[m] / (knots[j + k] - knots[j])
                raised[m] = raised[m] - step
                raised[m + 1] = raised[m + 1] + step
            coeffs = raised
        jets.append(coeffs)
    return jets


def cell_spans(space, d, breaks, cells):

    if is_hermite(space):
        require(d == degree_of(space), 'degree of a Hermite direction')
        last = cell_of(space, breaks) * (space[3] - 1) + d
        return [int(last[c]) for c in cells]
    knots = np.array(space, float)
    breaks = np.array(breaks, float)
    inner = knots[(knots >= breaks[0]) & (knots <= breaks[-1])]
    require(np.isin(np.unique(inner), breaks).all(), 'knots must be breakpoints')
    span = np.searchsorted(knots, (breaks[:-1] + breaks[1:]) / 2, side='right') - 1
    require((span >= d).all() and (span <= len(knots) - d - 2).all(),
            'every cell inside the knot vector')
    return [int(span[c]) for c in cells]


def _rational_ball(c):
    return arb(fmpq(c.numerator, c.denominator))


class TileGrid:


    def __init__(self, L0, rc, t_breaks, x_breaks, n_t, n_x, beta_c, *,
                 t_nodes, x_nodes, t_cell, x_cell):
        self.t_breaks = np.array(t_breaks, float)
        self.x_breaks = np.array(x_breaks, float)
        self.n_t = n_t
        self.n_x = n_x
        self.t_nodes = t_nodes
        self.x_nodes = x_nodes
        self.t_cell = t_cell
        self.x_cell = x_cell
        with working_precision(PRECISION):
            beta = _rational_ball(Fraction(beta_c))
            self.L0 = exact_ball(L0)
            self.rc = exact_ball(rc)

            radii = [self.L0 * tn / (1 - tn) for tn in t_nodes]
            y = [R * R / (R * R + self.rc * self.rc) for R in radii]
            one_minus_y = [self.rc * self.rc / (R * R + self.rc * self.rc) for R in radii]
            pairs = list(zip(y, one_minus_y))

            self.node_values = {
                'r': ball_vector(radii),
                'K': ball_vector([beta * yn for yn in y]),
                'K1': ball_vector([beta * 2 * yn * zn for yn, zn in pairs]),
                'K2': ball_vector([beta * 4 * (zn - yn) * yn * zn for yn, zn in pairs]),
                'x': ball_vector(x_nodes),
                'q': ball_vector([1 - xn * xn for xn in x_nodes]),
            }
        self._tables = {}

    def set_tile(self, c0, c1, d0, d1):
        self.t_cells = (c0, c1)
        self.x_cells = (d0, d1)
        self.t_slice = slice(c0 * self.n_t, c1 * self.n_t)
        self.x_slice = slice(d0 * self.n_x, d1 * self.n_x)
        self.tile_nt = (c1 - c0) * self.n_t
        self.tile_nx = (d1 - d0) * self.n_x
        self._tile_cache = {}

    def basis_table(self, axis, space, d, e):
        key = (axis, space, d, e)
        if key not in self._tables:
            radial = axis == 't'
            if radial:
                last = cell_spans(space, d, self.t_breaks, self.t_cell)
            else:
                last = cell_spans(space, d, self.x_breaks, self.x_cell)
            with working_precision(PRECISION):
                self._tables[key] = (self.band(radial, space, d, e, last), np.array(last))
        return self._tables[key]

    def band(self, radial, space, d, e, last):
        if is_hermite(space):
            def basis(mu, v):
                return hermite_values(space, (mu - d) // (space[3] - 1), v)
        else:
            knots = exact_knots(space)

            def basis(mu, v):
                return bspline_jets(knots, d, mu, v)

        table = []
        if radial:



            e0, e1 = e
            for tn, mu in zip(self.t_nodes, last):
                sn = 1 - tn
                ts = tn * sn
                dts = 1 - 2 * tn
                g_1 = e0 * sn - e1 * tn
                c = -(e0 + e1)
                weight = tn ** e0 * sn ** e1
                g_2 = g_1 * g_1 + c * ts
                g_3 = g_1 ** 3 + 3 * g_1 * c * ts + c * ts * dts
                columns = []
                for B0, B1, B2, B3 in zip(*basis(mu, tn)):
                    DB = [B0,
                          ts * B1,
                          ts * dts * B1 + ts * ts * B2,
                          (ts * dts * dts - 2 * ts * ts) * B1 + 3 * ts * ts * dts * B2 + ts ** 3 * B3]
                    Dk = (weight * DB[0],
                          weight * (DB[1] + g_1 * DB[0]),
                          weight * (DB[2] + 2 * g_1 * DB[1] + g_2 * DB[0]),
                          weight * (DB[3] + 3 * g_1 * DB[2] + 3 * g_2 * DB[1] + g_3 * DB[0]))
                    means = tuple((Dk[k] + Dk[k + 1]) / 2 for k in range(3))
                    shifted = tuple(Dk[k] + Dk[k + 1] / 2 for k in range(3))
                    columns.append(Dk + means + shifted)
                table.append(list(zip(*columns)))
        else:

            kx, kq = e
            prefactor = [arb_poly([0, 1]) ** kx * arb_poly([1, 0, -1]) ** kq]
            for _ in range(3):
                prefactor.append(prefactor[-1].derivative())
            for xn, mu in zip(self.x_nodes, last):
                B = basis(mu, xn)
                P = [poly(xn) for poly in prefactor]
                table.append([[sum((math.comb(m, k) * P[m - k] * B[k][col]
                                    for k in range(m + 1)), arb(0))
                               for col in range(d + 1)]
                              for m in range(4)])
        return band_table(table, np.array(last) - d)

    def table_rows(self, axis, space, d, e):
        nodes = self.t_slice if axis == 't' else self.x_slice
        last = self.basis_table(axis, space, d, e)[1][nodes]
        return slice(int(last[0]) - d, int(last[-1]) + 1)

    def tile_table(self, axis, space, d, e, rows):
        key = (axis, space, d, e, tuple(rows))
        if key not in self._tile_cache:
            full = self.basis_table(axis, space, d, e)[0]
            nodes = self.t_slice if axis == 't' else self.x_slice
            first = self.table_rows(axis, space, d, e).start
            order = list(rows)
            self._tile_cache[key] = BandTable(full.hi[order][:, :, nodes],
                                              full.lo[order][:, :, nodes],
                                              full.start[nodes] - first,
                                              full.kappa, full.eta, device=full.hi.device)
        return self._tile_cache[key]

    def coefficient_block(self, scalar):
        return (self.table_rows('t', scalar.t_space, scalar.degree[0], scalar.e),
                self.table_rows('x', scalar.x_space, scalar.degree[1], (scalar.kx, scalar.kq)))

    def is_active(self, scalar):
        key = ('active', id(scalar))
        if key not in self._tile_cache:
            active = bool(scalar.block_nonzero(*self.coefficient_block(scalar)).any())
            self._tile_cache[key] = (active, scalar)
        return self._tile_cache[key][0]


def symbol(name, complex_=False):
    return Ball('symbol', (name if isinstance(name, tuple) else (name,),), complex_,
                (5,) if name in ('x', 'q') else (3,))


class SymbolicTile:
    def __init__(self, grid):
        self.grid = grid
        self.r = symbol('r')
        self.x = symbol('x')
        self.scalars = {}


def _jets(tile, scalar):

    if not tile.grid.is_active(scalar):
        return [[ZERO] * 4] * 4
    key = (id(scalar), tuple(scalar.e), scalar.kx, scalar.kq)
    tile.scalars[key] = scalar
    return [[Ball('symbol', (('J', key, a, b),), True, (3, 5)) for b in range(4)]
            for a in range(4)]


def _phase_symbols():
    return {name: _WeightPoly({(): symbol(name)}) for name in ('K', 'K1', 'K2')}


def _twisted(jet, kappa, d_kappa, d2_kappa):

    kap, Dkap, DDkap = kappa[:, None], d_kappa[:, None], d2_kappa[:, None]
    I = 1j
    minus = -1
    twisted = [[None] * 4 for _ in range(4)]
    for col in range(4):
        F0, F1, F2, F3 = (jet[row][col] for row in range(4))
        twisted[0][col] = F0
        twisted[1][col] = F1 + I * kap * F0
        twisted[2][col] = F2 + 2 * I * kap * F1 + (I * Dkap + minus * kap * kap) * F0
        twisted[3][col] = (F3 + 3 * I * kap * F2 + (3 * I * Dkap + 3 * minus * kap * kap) * F1
                           + (I * DDkap + 3 * minus * kap * Dkap + minus * I * kap ** 3) * F0)
    return twisted


def _summed_twisted(tile, scalars, phase, weight):
    total = None
    for scalar in scalars:
        jet = _jets(tile, scalar)
        w = int(scalar.weight)
        require(w == weight, 'every scalar carries the main phase weight of its harmonic')
        rows = _twisted(jet, w * phase['K'], w * phase['K1'], w * phase['K2'])
        total = rows if total is None else [[total[a][b] + rows[a][b] for b in range(4)]
                                            for a in range(4)]
    return total


def _times_q(jet, dq):

    product = []
    for line in jet:
        derivs = []
        for m in range(4):
            total = 0
            for k in range(min(m, 2) + 1):
                total = total + math.comb(m, k) * dq[k] * line[m - k]
            derivs.append(total)
        product.append(derivs)
    return product


def mode_components(tile, state, key):

    j, n = key
    x = tile.x[None, :]
    q = symbol('q')[None, :]
    r = tile.r[:, None]
    dq = [q, -2 * x, Exact(-2, 0, True), ZERO]
    phase = _phase_symbols()
    fields = state.modes[key]
    absent = [[ZERO] * 4 for _ in range(4)]

    def twisted(name):
        return _summed_twisted(tile, fields[name], phase, -n) if name in fields else absent

    span = range(3)
    if j == 0:
        Psi = twisted('psi')
        Om = twisted('omega')
        qPsi = _times_q(Psi, dq)
        u = [[-qPsi[p][m + 1] for m in span] for p in span]
        ut = [[(Psi[p + 1][m] + 2 * Psi[p][m]) * (-1) for m in span] for p in span]

        wt = [[], [], []]
        for m in span:
            wt[0].append(r * Om[0][m])
            wt[1].append(r * (Om[1][m] + Om[0][m]))
            wt[2].append(r * (Om[2][m] + 2 * Om[1][m] + Om[0][m]))
        if 'swirl' in fields:
            Sw = twisted('swirl')
            wt = [[wt[p][m] + Sw[p][m] for m in span] for p in span]
    else:
        Ur = twisted('u_r')
        Uth = twisted('u_theta')
        qUth = _times_q(Uth[:3], dq)
        coef = 1j / (j * state.m)
        u = [[Ur[p][m] for m in span] for p in span]
        ut = [[Uth[p][m] for m in span] for p in span]
        wt = [[coef * (Ur[p + 1][m] + 2 * Ur[p][m] + (-1) * qUth[p][m + 1]) for m in span]
              for p in span]
    return {'u': u, 'ut': ut, 'wt': wt}
