







import functools

import numpy as np
from flint import arb, fmpq, fmpq_poly

from nsorbit.arith.checks import require
from nsorbit.arith.precision import working_precision
from nsorbit.cells.mesh import SkeletonNumbering

PRECISION = 256


def exact(v):

    p, q = float(v).as_integer_ratio()
    return arb(fmpq(p, q))


def _half_side_table(side, n):





    X = fmpq_poly([0, 1])
    legendre = [fmpq_poly.legendre_p(k) for k in range(n + 1)]
    if side == 0:
        a, b, y = -1, 0, 2 * X + 1
    else:
        a, b, y = 0, 1, 2 * X - 1
    table = []
    for l in range(n + 1):
        row = []
        for k in range(n + 1):
            F = (legendre[l] * legendre[k](y)).integral()
            v = F(b) - F(a)
            if v == 0:
                row.append(None)
            else:
                row.append(arb(v) * (arb((2 * l + 1) * (2 * k + 1)) / 2).sqrt())
        table.append(row)
    return table


@functools.lru_cache(None)
def half_side_moments(side, n):
    with working_precision(PRECISION):
        return _half_side_table(side, n)


class GaugedNumbering(SkeletonNumbering):






    def __init__(self, mesh, gauge, psi_fixed=frozenset()):
        super().__init__(mesh, z0_condition=1)
        self.gauge = gauge
        self.psi_fixed = psi_fixed
        self.removed = {}

    def side_ids(self, key, j):
        self.z0_condition = 1 if j == 0 else 0
        fresh = (key, j) not in self.side_table
        ids = super().side_ids(key, j)
        if fresh and j == 0 and key in self.gauge:
            slot = self.gauge[key]
            require(ids[slot] >= 0, f"the gauge slot {slot} of the side {key} is an unknown")
            self.removed[key] = int(ids[slot])
            ids[slot] = -1
        return ids

    def vertex_ids(self, key, j):
        self.z0_condition = 1 if j == 0 else 0
        fresh = (key, j) not in self.vertex_table
        ids = super().vertex_ids(key, j)
        if fresh and j == 0 and key in self.psi_fixed:
            ids[3] = -1
        return ids

    def cell_map(self, cell, j, whole=()):
        with working_precision(PRECISION):
            return self._cell_map(cell, j, whole)

    def _cell_map(self, cell, j, whole):





        mesh = self.mesh
        q = self.q
        unit = exact(mesh.unit)
        pieces = mesh.sides(cell, whole)
        r0, r1, z0, z1 = mesh.box_units(cell)
        n_r, n_z = self.n_side_r, self.n_side_z
        offset = {"L": 0, "R": n_r, "B": 2 * n_r, "T": 2 * n_r + n_z}
        corner_start = 2 * n_r + 2 * n_z
        rows = corner_start + 16

        terms = []
        for b, z in ((0, z0), (1, z1)):
            for a, r in ((0, r0), (1, r1)):
                ids = self.vertex_ids((r, z), j)
                for t in range(4):
                    if ids[t] >= 0:
                        terms.append((corner_start + (2 * b + a) * 4 + t, ids[t], 1))

        for letter, keys in pieces.items():
            at_r = letter in "LR"
            n_v = q + 1 if at_r else q + 2
            blocks = ((0, n_v), (n_v, n_v), (2 * n_v, n_v), (3 * n_v, q + 1),
                      (3 * n_v + q + 1, q + 1), (3 * n_v + 2 * (q + 1), q))
            flux_start = 0 if at_r else 2 * n_v
            for h, key in enumerate(keys):
                ids = self.side_ids(key, j)
                lo, hi = key[2], key[3]
                for start, size in blocks:
                    row0 = offset[letter] + start
                    if len(keys) == 1:
                        for l in range(size):
                            if ids[start + l] >= 0:
                                terms.append((row0 + l, ids[start + l], 1))
                        continue
                    C = half_side_moments(h, q + 1)
                    for l in range(size):
                        for k in range(l + 1):
                            if C[l][k] is None:
                                continue
                            g = ids[start + k]
                            if g >= 0:
                                terms.append((row0 + l, g, C[l][k]))
                            elif j == 0 and k == 0 and start == flux_start:
                                terms.extend(self._flux(at_r, key, lo, hi, unit, ids, start, row0 + l, C[l][0]))

        columns = {}
        total = {}
        for row, g, v in terms:
            at = (row, columns.setdefault(g, len(columns)))
            total[at] = total[at] + v if at in total else v

        T = np.zeros((3, rows, len(columns)))
        selection = True
        for (row, col), v in total.items():
            if isinstance(v, int):
                T[0, row, col] = v
            else:
                selection = False
                head = float(v.mid())
                tail = float((v - head).mid())
                T[:, row, col] = (head, tail, float(abs(v - head - tail).upper()) * (1 + 2 ** -50) + 1e-320)
        if selection:
            require((T[0].sum(0) == 1).all() and (T[0].sum(1) <= 1).all(), "a map without balls is a selection")
        return np.array(list(columns), dtype=np.int64), (T[0], None if selection else T)

    def _flux(self, at_r, key, lo, hi, unit, ids, start, row, c):





        require(key[1] > 0, f"the piece {key} does not lie on the axis or the plane")
        length = (hi - lo) * unit
        terms = []
        if at_r:
            psi_lo = self.vertex_ids((key[1], lo), 0)[3]
            psi_hi = self.vertex_ids((key[1], hi), 0)[3]
            factor = -1 / (key[1] * unit * length.sqrt())
        else:
            centre = (lo + hi) * unit / 2 * length.sqrt()
            psi_lo = self.vertex_ids((lo, key[1]), 0)[3]
            psi_hi = self.vertex_ids((hi, key[1]), 0)[3]
            factor = 1 / centre
            require(ids[start + 1] >= 0, f"the first moment of the flux on {key} is an unknown")
            terms.append((row, ids[start + 1], -c * length * (length / 12).sqrt() / centre))
        for g, sign in ((psi_hi, 1), (psi_lo, -1)):
            if g >= 0:
                terms.append((row, g, c * factor * sign))
        return terms


def skeleton_maps(mesh, J, gauge, psi_fixed=frozenset()):
    with working_precision(PRECISION):
        return _skeleton_maps(mesh, J, gauge, psi_fixed)


def _skeleton_maps(mesh, J, gauge, psi_fixed):





    template = [GaugedNumbering(mesh, gauge, psi_fixed) for _ in (0, 1)]
    numbering = GaugedNumbering(mesh, gauge, psi_fixed)
    leaves = sorted(mesh.leaves)

    kind, local = {}, {}
    for c in leaves:
        top = {face: max(J[x] for x in cells) for face, cells in numbering.finer_neighbours(c).items()}
        kind[c] = [tuple(sorted(f for f in top if j > top[f])) for j in range(J[c] + 1)]
        local[c] = {}
        for j in range(J[c] + 1):
            key = (min(j, 1), kind[c][j])
            if key not in local[c]:
                local[c][key] = template[key[0]].cell_map(c, key[0], key[1])

    slot_of = []
    for t in (0, 1):
        slots = {}
        for table in (template[t].side_table, template[t].vertex_table):
            for (key, cls), ids in table.items():
                if cls != t:
                    continue
                for i, x in enumerate(ids):
                    if x >= 0:
                        slots[x] = (key, i)
        slot_of.append(slots)

    def global_numbers(c, j):
        t = min(abs(j), 1)
        g = []
        for x in local[c][t, kind[c][abs(j)]][0]:
            key, i = slot_of[t][x]
            ids = numbering.side_ids(key, j) if len(key) == 4 else numbering.vertex_ids(key, j)
            g.append(ids[i])
        g = np.array(g, dtype=np.int64)
        require((g >= 0).all(), f"every unknown seen by the cell {c} in class {j} is free")
        return g

    float_maps, ball_maps, numbers = {}, {}, {}
    for c in leaves:
        maps = [local[c][min(j, 1), kind[c][j]][1] for j in range(J[c] + 1)]
        float_maps[c] = [m[0] for m in maps]
        ball_maps[c] = [m[1] for m in maps]
        numbers[c] = {j: global_numbers(c, j) for j in range(-J[c], J[c] + 1)}
    return numbering, float_maps, ball_maps, numbers
