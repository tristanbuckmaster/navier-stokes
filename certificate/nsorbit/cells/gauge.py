










from ..arith.checks import require


def _highest_pressure_moment(q):
    return 5 * q + 8 + q - 1


def _lowest_pressure_moment(q):
    return 5 * (q + 1)


class _Partition:


    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent[x] = x

    def root(self, x):
        p = self.parent
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def join(self, a, b):
        self.parent[self.root(a)] = self.root(b)


LEFT, RIGHT = 'L', 'R'

STEP = {LEFT: (-1, 0), RIGHT: (1, 0), 'B': (0, -1), 'T': (0, 1)}


def _finer_neighbours(level, i, j, face):

    a, b, m = 2 * i, 2 * j, level + 1
    return {'L': [(m, a + 1, b), (m, a + 1, b + 1)],
            'R': [(m, a, b), (m, a, b + 1)],
            'B': [(m, a, b + 1), (m, a + 1, b + 1)],
            'T': [(m, a, b), (m, a + 1, b)]}[face]


def node_classes(mesh):

    leaves = mesh.leaves
    part = _Partition()
    for cell in leaves:
        part.add((cell, RIGHT))
        if cell[1] > 0:
            part.add((cell, LEFT))
    for cell in leaves:
        level, i, j = cell
        for face in STEP:
            di, dj = STEP[face]
            other = (level, i + di, j + dj)
            if other in leaves:
                across = [other]
            elif other in mesh.inner:

                across = _finer_neighbours(level, other[1], other[2], face)
                require(all(x in leaves for x in across), 'the mesh is 2:1 balanced')
            else:

                continue
            if face in (LEFT, RIGHT):

                other_face = RIGHT if face == LEFT else LEFT
                for x in across:
                    part.join((cell, face), (x, other_face))
                continue

            if i > 0:
                part.join((cell, LEFT), (across[0], LEFT))
            part.join((cell, RIGHT), (across[-1], RIGHT))
            if len(across) == 2:
                part.join((across[0], RIGHT), (across[1], LEFT))
    classes = {}
    for node in sorted(part.parent):
        classes.setdefault(part.root(node), []).append(node)
    return classes


def _node_weight(node, row_factor):
    (level, i, j), face = node
    return row_factor.get(node[0], 0.) * (i + (face == RIGHT)) * 2. ** -level, node


def segments(mesh, q, row_factor):


    require(q >= 3, 'the pressure gauge on whole sides needs q >= 3')
    classes = node_classes(mesh)
    class_of = {node: rep for rep, nodes in classes.items() for node in nodes}
    forest = {rep: rep for rep in classes}

    def tree(x):
        while forest[x] != x:
            x = forest[x]
        return x

    zeroed = {}
    off_axis = sorted((cell for cell in mesh.leaves if cell[1] > 0), key=lambda cell: (-cell[1], cell))
    for cell in off_axis:
        left, right = tree(class_of[cell, 'L']), tree(class_of[cell, 'R'])
        sides = mesh.sides(cell)
        whole = [sides[f][0] for f in 'TB' if len(sides[f]) == 1]
        if left != right and whole:
            forest[left] = right
            require(whole[0] not in zeroed, 'each whole side is an edge of the forest once')
            zeroed[whole[0]] = _highest_pressure_moment(q)
    for rep in classes:
        if tree(rep) == rep:
            candidates = (node for other, nodes in classes.items() if tree(other) == rep
                          for node in nodes if len(mesh.sides(node[0])[node[1]]) == 1)
            cell, face = max(candidates, key=lambda node: _node_weight(node, row_factor))
            zeroed[mesh.sides(cell)[face][0]] = _lowest_pressure_moment(q)
    require(len(zeroed) == len(classes), 'one coordinate for each class')
    return zeroed
