









import numpy as np


SIDES = {'L': (-1, 0), 'R': (1, 0), 'B': (0, -1), 'T': (0, 1)}


_BALANCE_OFFSETS = ((1, 0), (-1, 0), (0, 1), (0, -1))


class Quadtree:






    def __init__(self, root_size, max_level, refine, q):
        self.root_size = root_size
        self.max_level = max_level
        self.q = q
        self.unit = root_size / 2 ** max_level
        self.leaves = set()
        self._subdivide(0, 0, 0, refine)
        self._balance()
        self.inner = set()
        for level, i, j in self.leaves:
            while level > 0:
                level, i, j = level - 1, i // 2, j // 2
                self.inner.add((level, i, j))

    def _subdivide(self, level, i, j, refine):
        h = self.root_size / 2 ** level
        if level < self.max_level and refine(i * h, j * h, h):
            for a in (0, 1):
                for b in (0, 1):
                    self._subdivide(level + 1, 2 * i + a, 2 * j + b, refine)
        else:
            self.leaves.add((level, i, j))

    def _balance(self):

        changed = True
        while changed:
            changed = False
            for cell in list(self.leaves):
                if cell not in self.leaves:
                    continue
                level, i, j = cell
                for di, dj in _BALANCE_OFFSETS:
                    ni, nj = i + di, j + dj
                    if min(ni, nj) < 0 or max(ni, nj) >= 2 ** level:
                        continue
                    coarse_level, a, b = level, ni, nj
                    while coarse_level > 0 and (coarse_level, a, b) not in self.leaves:
                        coarse_level, a, b = coarse_level - 1, a // 2, b // 2
                    if (coarse_level, a, b) in self.leaves and coarse_level < level - 1:
                        self.leaves.remove((coarse_level, a, b))
                        changed = True
                        for x in (0, 1):
                            for y in (0, 1):
                                self.leaves.add((coarse_level + 1, 2 * a + x, 2 * b + y))

    def box(self, cell):

        level, i, j = cell
        h = self.root_size / 2 ** level
        return (i * h, (i + 1) * h, j * h, (j + 1) * h)

    def box_units(self, cell):

        level, i, j = cell
        width = 2 ** (self.max_level - level)
        return (i * width, (i + 1) * width, j * width, (j + 1) * width)

    def sides(self, cell, single=()):


        level, i, j = cell
        r0, r1, z0, z1 = self.box_units(cell)
        pieces = {}
        for letter, (di, dj) in SIDES.items():
            halves = (level, i + di, j + dj) in self.inner and letter not in single
            if letter in ('L', 'R'):
                tag, fixed, low, high = 'R', (r0 if letter == 'L' else r1), z0, z1
            else:
                tag, fixed, low, high = 'Z', (z0 if letter == 'B' else z1), r0, r1
            middle = (low + high) // 2
            if halves:
                pieces[letter] = [(tag, fixed, low, middle), (tag, fixed, middle, high)]
            else:
                pieces[letter] = [(tag, fixed, low, high)]
        return pieces


class SkeletonNumbering:









    def __init__(self, mesh, z0_condition=True):
        self.mesh = mesh
        self.q = mesh.q
        self.z0_condition = z0_condition
        self.n_side_r = 6 * self.q + 5
        self.n_side_z = 6 * self.q + 8
        self.n_finest = 2 ** mesh.max_level
        self.count = 0
        self.side_table = {}
        self.vertex_table = {}
        self.uses = []
        self.kind = []

    def _allocate(self, k, kinds):
        numbers = np.arange(self.count, self.count + k)
        self.count += k
        self.uses += [0] * k
        self.kind += kinds
        return numbers

    def side_ids(self, key, j):


        if (key, j) in self.side_table:
            return self.side_table[key, j]
        q = self.q
        at_r = key[0] == 'R'
        n = self.n_side_r if at_r else self.n_side_z
        n_v = q + 1 if at_r else q + 2
        first_pressure = 5 * (q + 1) if at_r else 5 * q + 8
        free = np.ones(n, bool)
        if at_r and key[1] == 0:

            free[:] = False
        if j == 0:

            free[0 if at_r else 2 * n_v] = False
        if not at_r and key[1] == 0:
            if self.z0_condition == 2:
                free[2 * n_v:3 * n_v + 2 * (q + 1)] = False
            elif self.z0_condition == 1:
                free[n_v:3 * n_v] = False
                free[3 * n_v:3 * n_v + q + 1] = False
        numbers = -np.ones(n, int)
        kinds = np.zeros(n, int)
        kinds[first_pressure:] = 1
        numbers[free] = self._allocate(free.sum(), list(kinds[free]))
        self.side_table[key, j] = numbers
        return numbers

    def vertex_ids(self, key, j):


        if (key, j) in self.vertex_table:
            return self.vertex_table[key, j]
        free = np.ones(4, bool)
        if j != 0:
            free[3] = False
        if key[0] == 0:
            free[:] = False
        if key[1] == 0 and self.z0_condition:
            free[int(self.z0_condition):] = False
        numbers = -np.ones(4, int)
        numbers[free] = self._allocate(free.sum(), [0] * free.sum())
        self.vertex_table[key, j] = numbers
        return numbers

    def finer_neighbours(self, cell):


        level, i, j = cell
        touching = {}
        for letter, (di, dj) in SIDES.items():
            neighbour = (level, i + di, j + dj)
            if neighbour in self.mesh.inner:
                a, b = 2 * neighbour[1], 2 * neighbour[2]
                c = level + 1
                touching[letter] = {
                    'L': [(c, a + 1, b), (c, a + 1, b + 1)],
                    'R': [(c, a, b), (c, a, b + 1)],
                    'B': [(c, a, b + 1), (c, a + 1, b + 1)],
                    'T': [(c, a, b), (c, a + 1, b)],
                }[letter]
        return touching
