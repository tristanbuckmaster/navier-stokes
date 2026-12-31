







import math

import numpy as np

from ..data import require
from .gauge import segments
from .mesh import SIDES, Quadtree, SkeletonNumbering
from .skeleton_maps import skeleton_maps


def quadtree_of(S):

    cells, H0 = S.cells['cells'], S.cells['H0']
    inner = {(level - k, i >> k, j >> k) for level, i, j in cells for k in range(1, level + 1)}

    def refine(r, z, h):
        return (round(math.log2(H0 / h)), round(r / h), round(z / h)) in inner

    mesh = Quadtree(H0, S.cells['Lmax'], refine, S.q)
    require(mesh.leaves == set(cells), 'the quadtree has exactly the cells of the data')
    require(all(mesh.box(c) == tuple(cells[c]['box']) for c in cells),
            'the boxes of the cells agree with the quadtree')
    require(all(cells[c]['J'] == 0 for c in cells if c[1] == 0), 'axis cells carry only n = 0')
    return mesh


def node_order(row_factor):

    def key(node):
        (level, i, j), f = node
        return (row_factor.get(node[0], 0.) * (i + (f == 'R')) * 2. ** -level, node)
    return key


def side_end_points(k):

    if k[0] == 'R':
        _, r, z0, z1 = k
        return (r, z0), (r, z1)
    _, z, r0, r1 = k
    return (r0, z), (r1, z)


class _Partition:


    def __init__(self, elements=()):
        self.parent = {x: x for x in elements}

    def add(self, x):
        self.parent.setdefault(x, x)

    def find(self, x):
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(self, a, b):
        self.parent[self.find(a)] = self.find(b)


def row_cell_gauges(mesh, rows, row_factor):

    q = mesh.q
    numbering = SkeletonNumbering(mesh)
    nodes = _Partition((K, f) for K in rows for f in ('L', 'R') if f == 'R' or K[1] > 0)

    sides = {}
    for K in rows:
        finer = numbering.finer_neighbours(K)
        loose = [f for f in SIDES if not any(x in rows for x in finer.get(f, ()))]
        sides[K] = mesh.sides(K, loose)


    whole = {}
    for K in sorted(rows):
        level, i, j = K
        finer = numbering.finer_neighbours(K)
        for f, (di, dj) in SIDES.items():
            nb = finer.get(f, [(level, i + di, j + dj)])
            inside = set(nb) <= rows
            whole[K, f] = len(sides[K][f]) == 1 or inside
            if not inside:
                continue
            opposite = {'L': 'R', 'R': 'L'}
            if f in opposite:
                for x in nb:
                    nodes.join((K, f), (x, opposite[f]))
            else:
                meetings = [((K, 'L'), (nb[0], 'L'))] if i > 0 else []
                meetings.append(((K, 'R'), (nb[-1], 'R')))
                if len(nb) == 2:
                    meetings.append(((nb[0], 'R'), (nb[1], 'L')))
                for a, b in meetings:
                    nodes.join(a, b)

    cls = {x: nodes.find(x) for x in nodes.parent}
    roots = set(cls.values())


    forest = _Partition(roots)
    deleted = {}
    for K in sorted((K for K in rows if K[1] > 0), key=lambda K: (-K[1], K)):
        left, right = forest.find(cls[K, 'L']), forest.find(cls[K, 'R'])
        single = [sides[K][f][0] for f in ('T', 'B') if len(sides[K][f]) == 1]
        if left != right and single:
            forest.parent[left] = right
            require(single[0] not in deleted, 'a forest edge is chosen once')
            deleted[single[0]] = 5 * q + 8 + q - 1


    chosen = {}
    for x in sorted(cls, key=node_order(row_factor), reverse=True):
        if whole[x]:
            chosen.setdefault(forest.find(cls[x]), x)
    require(set(chosen) == {forest.find(k) for k in roots}, 'every tree has a whole side')
    for K, f in chosen.values():
        deleted[sides[K][f][0]] = 5 * (q + 1)
    require(len(deleted) == len(roots), 'one deleted moment for each class')


    corners = _Partition(['0'])
    for K in rows:
        V = [v for f in sides[K] for k in sides[K][f] for v in side_end_points(k)]
        for v in V:
            corners.add(v)
        for v in V:
            corners.join(v, V[0])
            if v[0] == 0 or v[1] == 0:
                corners.join(v, '0')

    first = {}
    for v in sorted(v for v in corners.parent if v != '0'):
        if corners.find(v) != corners.find('0'):
            first.setdefault(corners.find(v), v)
    return deleted, set(first.values())


def plane_list(D):

    plane = []
    for (k, j), ids in list(D.side_table.items()) + list(D.vertex_table.items()):
        if k[1] != 0 or not (len(k) == 2 or k[0] == 'Z') or j == 0:
            continue
        ends = tuple(k[-2:]) if len(k) == 4 else (k[0], -1)
        plane += [(x, j, slot) + ends for slot, x in enumerate(ids) if x >= 0]
    return plane


def block_numbering(S, L, gauges=True):

    cells = S.cells['cells']
    mesh = quadtree_of(S)
    rows = {c for c in cells if S.last_block(c) >= L}
    row_factor = {c: cells[c]['taufac'] for c in cells}

    if not gauges:
        deleted, psi_zero = {}, set()
    elif len(rows) == len(cells):
        deleted, psi_zero = segments(mesh, S.q, row_factor), set()
    else:
        deleted, psi_zero = row_cell_gauges(mesh, rows, row_factor)

    J = {c: cells[c]['J'] if c in rows else -1 for c in cells}
    D, float_maps, ball_maps, ids = skeleton_maps(mesh, J, deleted, psi_zero)
    plane = plane_list(D)

    leaves = []
    for c in sorted(rows):
        level, i, j = c
        name = '%d_%d_%d_%d' % (L, level, i, j)
        Jc = cells[c]['J']
        if cells[c]['coupled']:
            all_classes = np.concatenate([np.asarray(ids[c][n], dtype=np.int64) for n in range(-Jc, Jc + 1)])
            leaves.append((c, 'C', all_classes, name, 0))
        else:
            for n in range(-Jc, Jc + 1):
                leaves.append((c, n, np.asarray(ids[c][n], dtype=np.int64), name, n + Jc))

    used = np.zeros(D.count, bool)
    for leaf in leaves:
        used[leaf[2]] = True
    require(int((~used).sum()) == len(deleted) + len(psi_zero),
            'the unknowns in no leaf are exactly the deleted ones')
    plane = [p for p in plane if used[p[0]]]
    return D, float_maps, ball_maps, ids, plane, leaves
