












from fractions import Fraction
from math import comb

import numpy as np

from ..arith.checks import require

FAMILIES = ("b", "X")


def vertex_or_bubble(node, a, p):


    if a < p - 2:
        return (node, a)
    return (node + 1, a - p + 2)


def spans(node, number):

    if number < 3:
        return [i for i in (node - 1, node) if i >= 0]
    return [node]


def product(f, g):

    out = [Fraction(0)] * (len(f) + len(g) - 1)
    for i, fi in enumerate(f):
        for j, gj in enumerate(g):
            out[i + j] += fi * gj
    return out


def derivative(f):
    return [k * f[k] for k in range(1, len(f))] or [Fraction(0)]


def value(f, x, order):

    for _ in range(order):
        f = derivative(f)
    return sum(c * x ** n for n, c in enumerate(f))


def inverse(rows):

    size = len(rows)
    work = [list(row) + [Fraction(int(i == j)) for j in range(size)]
            for i, row in enumerate(rows)]
    for col in range(size):
        pivot = next(i for i in range(col, size) if work[i][col] != 0)
        work[col], work[pivot] = work[pivot], work[col]
        lead = work[col][col]
        work[col] = [x / lead for x in work[col]]
        for i in range(size):
            entry = work[i][col]
            if i != col and entry != 0:
                work[i] = [x - entry * y for x, y in zip(work[i], work[col])]
    return [row[size:] for row in work]


def hermite_bubble_basis(bubbles):


    ends = []
    for e in (-1, 1):
        for d in range(3):
            ends.append([Fraction(0) if k < d
                         else Fraction([1, k, k * (k - 1)][d]) * Fraction(e) ** (k - d)
                         for k in range(6)])
    dual = inverse(ends)
    hermite = [[dual[k][i] * (1, 4, 32)[i % 3] for k in range(6)] for i in range(6)]
    square = [Fraction(-1), Fraction(0), Fraction(1)]
    cube = product(product(square, square), square)
    bubble = [product(cube, [Fraction(float(t)) for t in bubbles[n][:n + 1]])
              for n in range(len(bubbles))]
    return hermite[:3] + bubble + hermite[3:]


def legendre_polynomials(n):

    P = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for k in range(1, n):
        P.append([((2 * k + 1) * a - k * b) / (k + 1)
                  for a, b in zip([Fraction(0)] + P[k], P[k - 1] + [Fraction(0), Fraction(0)])])
    return P


def in_legendre(f, degree, P):

    f = list(f) + [Fraction(0)] * (degree + 1 - len(f))
    out = [Fraction(0)] * (degree + 1)
    for n in range(degree, -1, -1):
        c = out[n] = f[n] / P[n][n]
        Pn = list(P[n]) + [Fraction(0)] * (degree + 1 - len(P[n]))
        f = [a - c * b for a, b in zip(f, Pn)]
    return out


def on_subinterval(basis, depth, i):


    scale = Fraction(1, 2 ** depth)
    shift = Fraction(2 * i + 1, 2 ** depth) - 1
    return [[sum(f[k] * comb(k, j) * shift ** (k - j) * scale ** j for k in range(j, len(f)))
             for j in range(len(f))]
            for f in basis]


def rounded(table):

    return np.array([[float(x) for x in row] for row in table]).T


class SplineTree:



    def __init__(self, boxes, p, root_step, finest_level, radius, bubbles):
        self.p = p
        self.root_step = root_step
        self.finest_level = finest_level
        self.radius = radius
        self.bubbles = bubbles
        self.finest_step = root_step / 2 ** finest_level
        squares = set()
        for r1, r2, z1, z2 in boxes:
            level = min(finest_level, int(round(np.log2(root_step / (r2 - r1)))))
            side = root_step / 2 ** level
            I = int(r1 / side + 1e-9)
            J = int(z1 / side + 1e-9)
            if np.hypot((I + 1) * side, (J + 1) * side) <= radius:
                squares.add((level, I, J))
        self.squares = sorted(squares)
        n = self.grid_size = int(radius / self.finest_step) + 65
        self.level_grid = np.full((n, n), -1, dtype=int)
        self.owner_grid = np.full((n, n), -1, dtype=int)
        for k, (level, I, J) in enumerate(self.squares):
            f = 2 ** (finest_level - level)
            self.level_grid[I * f:(I + 1) * f, J * f:(J + 1) * f] = level
            self.owner_grid[I * f:(I + 1) * f, J * f:(J + 1) * f] = k
        self.lowest_level = min(level for level, _, _ in self.squares)
        require(self.lowest_level >= 0 and max(level for level, _, _ in self.squares) <= 20,
                "the levels of the spline tree lie between 0 and 20")
        self._number_functions()

    def finest_under(self, level, I, J):

        f = 2 ** (self.finest_level - level)
        return self.level_grid[I * f:(I + 1) * f, J * f:(J + 1) * f].min()

    def _number_functions(self):


        p = self.p
        self.index = {}
        self.square_functions = []
        on_axis = []
        admissible = {}
        for level, I, J in self.squares:
            numbers = []
            for l2 in range(self.lowest_level, level + 1):
                f = 2 ** (level - l2)
                I2, J2 = I // f, J // f
                if self.finest_under(l2, I2, J2) < l2:
                    continue
                for a in range(p + 1):
                    for b in range(p + 1):
                        ka = vertex_or_bubble(I2, a, p)
                        kb = vertex_or_bubble(J2, b, p)
                        kind = (l2, ka[0], ka[1] < 3, kb[0], kb[1] < 3)
                        if kind not in admissible:
                            admissible[kind] = min(self.finest_under(l2, i, j)
                                                   for i in spans(*ka) for j in spans(*kb)) == l2
                        if admissible[kind]:
                            name = (l2,) + ka + kb
                            if name not in self.index:
                                self.index[name] = len(self.index)
                                on_axis.append(kb == (0, 0))
                            numbers.append(self.index[name])
            self.square_functions.append(np.array(numbers, dtype=int))
        self.count = len(self.index)
        self.on_axis = np.array(on_axis)

    def square_at(self, r, z):
        n = self.grid_size
        i = np.minimum((np.asarray(r) / self.finest_step).astype(int), n - 1)
        j = np.minimum((np.asarray(z) / self.finest_step).astype(int), n - 1)
        return self.owner_grid[i, j]


def products_exact(left, right, product):




    wide = np.asarray(right).astype(np.float64)
    return (np.array_equal(product.real.astype(np.float64), left.real.astype(np.float64) * wide)
            and np.array_equal(product.imag.astype(np.float64),
                               left.imag.astype(np.float64) * wide))


class HoldSplines:



    def __init__(self, members):
        d = members
        require("dexp" in d and "bub" in d,
                "hold splines carry the exponents and the bubble table")
        self.tree = SplineTree(d["boxes"], int(d["p"]), float(d["H0"]), int(d["cap"]),
                               float(d["Rd"]), d["bub"])
        self.m = int(d["m"])
        self.holds = int(d["k"])
        self.modes = [tuple(int(x) for x in row) for row in d["modes"]]
        power = 2. ** d["dexp"].astype(np.float32)
        require(power.dtype == np.float32 and np.isfinite(power).all() and (power > 0).all()
                and np.array_equal(power.view(np.uint32),
                                   np.ldexp(np.float32(1), d["dexp"].astype(np.int32))
                                   .view(np.uint32)),
                "the hold coefficients' scale factors are exact powers of two")
        self.coefficients = {}
        for family in FAMILIES:
            for n, l in self.modes:
                mantissa = d[f"{family}_{n}_{l}"]
                require(all(np.array_equal(part.astype(np.float32).astype(np.int64),
                                           part.astype(np.int64))
                            for part in (mantissa[0], mantissa[1])),
                        "each hold mantissa converts to binary32 without rounding")
                scale = d[f"{family}s_{n}_{l}"][:, None, None].astype(np.float32)
                values = (mantissa[0].astype(np.float32)
                          + 1j * mantissa[1].astype(np.float32)) * scale * power
                unit = mantissa[0].astype(np.float32) + 1j * mantissa[1].astype(np.float32)
                require(products_exact(unit, scale, unit * scale)
                        and products_exact(unit * scale, power, values),
                        "each hold coefficient is its mantissa times its scale times its power "
                        "of two, with no rounding")
                self.coefficients[family, (n, l)] = (d[f"{family}i_{n}_{l}"], values)
        self._impose_traces()
        self._basis = None

    def _impose_traces(self):


        axis = self.tree.on_axis
        reflect = np.array([1, -1, -1], dtype=np.float32)[:, None]
        for family in FAMILIES:
            for position, (n, l) in enumerate(self.modes):
                for partner, conjugate in (((-n, l - n), False), ((n, n - l), True)):
                    if partner not in self.modes[:position]:
                        continue
                    listed, values = self.coefficients[family, (n, l)]
                    other, partner_values = self.coefficients[family, partner]
                    require(np.array_equal(listed, other),
                            "a mode and its partner list the same holds")
                    trace = reflect * partner_values[:, :, axis]
                    values[:, :, axis] = np.conj(trace) if conjugate else trace

    def check_traces(self):
        axis = self.tree.on_axis
        reflect = np.array([1, -1, -1])[:, None]
        for family in FAMILIES:
            for n, l in self.modes:
                listed, values = self.coefficients[family, (n, l)]
                trace = values[:, :, axis]
                if (-n, l - n) in self.modes:
                    other, partner_values = self.coefficients[family, (-n, l - n)]
                    expected = reflect * partner_values[:, :, axis]
                elif (n, n - l) in self.modes:
                    other, partner_values = self.coefficients[family, (n, n - l)]
                    expected = reflect * np.conj(partner_values[:, :, axis])
                else:
                    other = listed
                    expected = 0 * trace
                require(np.array_equal(listed, other) and np.array_equal(trace, expected),
                        "traces on z = 0 of the mode (%d, %d) agree with its partner" % (n, l))
            require(not self.coefficients[family, (0, 0)][1].imag.any(),
                    "the mode (0, 0) is real")
            negatives = {(-n, -l) for n, l in self.modes}
            require(len(set(self.modes) & negatives) == 1,
                    "no mode other than (0, 0) is listed with its negative")
        return True

    def check_structure(self):
        tree = self.tree
        p = tree.p
        listed = [set(numbers.tolist()) for numbers in tree.square_functions]
        owner = np.full_like(tree.owner_grid, -1)
        for k, (level, I, J) in enumerate(tree.squares):
            f = 2 ** (tree.finest_level - level)
            block = owner[I * f:(I + 1) * f, J * f:(J + 1) * f]
            require(block.shape == (f, f) and (block < 0).all(), "tree squares are disjoint")
            block[...] = k
        require(np.array_equal(owner, tree.owner_grid)
                and sorted(tree.index.values()) == list(range(tree.count)),
                "the owner grid and the numbering are consistent")
        meets = np.zeros(tree.count, dtype=int)
        for (level, I, a, J, b), g in tree.index.items():
            f = 2 ** (tree.finest_level - level)
            under = set()
            for i in spans(I, a):
                for j in spans(J, b):
                    block = tree.owner_grid[i * f:(i + 1) * f, j * f:(j + 1) * f]
                    require(block.shape == (f, f) and (block >= 0).all(),
                            "the support lies in the tree")
                    under |= set(block.ravel().tolist())
            require(all(tree.squares[s][0] >= level and g in listed[s] for s in under)
                    and 0 <= a < p - 2 and 0 <= b < p - 2
                    and tree.on_axis[g] == ((J, b) == (0, 0)),
                    "support, listing and axis flag of a spline function")
            meets[g] = len(under)
        require(meets.sum() == sum(len(s) for s in listed),
                "every square lists exactly the functions meeting it")
        for n, f in enumerate(hermite_bubble_basis(tree.bubbles)):
            for e, x in enumerate((-1, 1)):
                for order in range(3):
                    expected = (1, 4, 32)[order] if n == (order if e == 0 else p - 2 + order) else 0
                    require(value(f, x, order) == expected and len(f) <= p + 1,
                            "C^2 end data of the basis")
        for (family, (n, l)), (_, c) in self.coefficients.items():
            require(c.dtype == np.complex64 and np.isfinite(c.view(np.float32)).all()
                    and abs(self.m * n) < 2 ** 10,
                    "coefficients are finite binary32 pairs")
        return True

    def restrict(self, depth, i):
        key = (depth, i)
        if key not in self._restricted:
            self._restricted[key] = on_subinterval(self._basis, depth, i)
        return self._restricted[key]

    def pieces(self, I, J, level, own, r1, h):




        tree = self.tree
        p = tree.p
        degree = p + 1
        P = self._legendre
        out = []
        for l2 in range(tree.lowest_level, own + 1):
            depth = level - l2
            g = np.array([[tree.index.get((l2,) + vertex_or_bubble(I >> depth, a, p)
                                          + vertex_or_bubble(J >> depth, b, p), -1)
                           for b in range(p + 1)] for a in range(p + 1)])
            if (g < 0).all():
                continue
            R = self.restrict(depth, I % 2 ** depth)
            Z = self.restrict(depth, J % 2 ** depth)
            radius = [r1 + h / 2, h / 2]
            inverse_step = 2 ** l2 / Fraction(tree.root_step)
            out.append((
                g,
                rounded([in_legendre([inverse_step * x for x in f], degree, P) for f in R]),
                rounded([in_legendre([inverse_step * x for x in product(radius, f)], degree, P)
                         for f in R]),
                rounded([in_legendre([inverse_step * 2 / h * x
                                      for x in derivative(product(radius, f))], degree, P)
                         for f in R]),
                rounded([in_legendre(f, degree, P) for f in Z]),
                rounded([in_legendre([2 / h * x for x in derivative(f)], degree, P) for f in Z]),
            ))
        return out

    def columns(self, box, generators=False):







        tree = self.tree
        p = tree.p
        degree = p + 1
        if self._basis is None:
            self._basis = hermite_bubble_basis(tree.bubbles)
            self._legendre = legendre_polynomials(degree)
            self._restricted = {}
            require(len(self._basis) == p + 1, "p + 1 basis functions")
        r1, r2, z1, z2 = (Fraction(x) for x in box)
        h = r2 - r1
        level = int(round(np.log2(tree.root_step / float(h))))
        require(h == Fraction(tree.root_step) / 2 ** level == z2 - z1
                and (r1 / h).denominator == 1 and (z1 / h).denominator == 1,
                "the box is a dyadic square")
        I, J = int(r1 / h), int(z1 / h)
        k = tree.square_at(float(r1 + h / 2), float(z1 + h / 2))
        if k < 0:
            return None
        own = tree.squares[k][0]
        require(level >= own, "the box refines a tree square")
        pieces = self.pieces(I, J, level, own, r1, h)
        require(sorted(x for piece in pieces for x in piece[0].ravel().tolist() if x >= 0)
                == sorted(tree.square_functions[k].tolist()),
                "the levels give exactly the functions of the tree square")
        q = 2 * np.arange(degree + 1) + 1.
        orthonormal = float(h) / np.sqrt(np.outer(q, q))
        gamma = (2 * p + 30) * 2. ** -53
        names = ("Xi", "Xc") if generators else ("b", "Xb", "Xc")
        out = dict(k=self.holds, err2={name: 0. for name in names})
        for name in names:
            out[name] = {}
        for mode in self.modes:
            for family in (("X",) if generators else FAMILIES):
                listed, c = self.coefficients[family, mode]
                if not c[:, :, tree.square_functions[k]].any():
                    continue
                shape = (self.holds, 4, 3, degree + 1, degree + 1)
                V = np.zeros(shape, dtype=complex)
                M = np.zeros(shape)
                for numbers, in_r, r_times, d_r_times, in_z, d_z in pieces:
                    coef = np.where(numbers >= 0, c[:, :, np.maximum(numbers, 0)], 0).astype(np.complex128)

                    turned = 1j * mode[0] * self.m * coef
                    turned[:, 0] -= coef[:, 1]
                    turned[:, 1] += coef[:, 0]

                    products = ((r_times, coef, in_z), (d_r_times, coef, in_z),
                                (in_r, turned, in_z), (r_times, coef, d_z))
                    for u, (left, middle, right) in enumerate(products):
                        V[listed, u] += left @ middle.real @ right.T + 1j * (left @ middle.imag @ right.T)
                        M[listed, u] += abs(left) @ (abs(middle.real) + abs(middle.imag)) @ abs(right).T
                V *= orthonormal


                e2 = (gamma * M * orthonormal) ** 2 * (4 * np.pi * float(r2) * (1 + (mode != (0, 0))) * 1.001)
                gradient = (V[:, 1:].transpose(0, 2, 1, 3, 4).reshape(self.holds, 9, degree + 1, degree + 1),
                            e2[:, 1:])
                if family == "b":
                    entries = [("b", V[:, 0], e2[:, 0]), ("Xb",) + gradient]
                elif generators:
                    entries = [("Xi", V[:, 0], e2[:, 0]), ("Xc",) + gradient]
                else:
                    entries = [("Xc",) + gradient]
                for name, v, e in entries:
                    out[name][mode] = v
                    out["err2"][name] += float(e.sum())
                    if mode != (0, 0):
                        out[name][(-mode[0], -mode[1])] = np.conj(v)
        return out
