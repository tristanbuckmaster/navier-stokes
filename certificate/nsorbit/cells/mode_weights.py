








import numpy as np


class ModeWeights:
    def __init__(self, table):
        self.levels = [int(v) for v in table['levels']]
        self.depths = np.array(table['depths'])
        self.cell_column = table['cell_column']
        self.top_block = table['top_block']
        self.base = table['base']
        self.grade_l = table['grade_l']
        self.grade_shift = table['grade_shift']

        self.c, self.w0, self.theta = table.get('c'), table.get('w0'), table.get('theta')
        self.beta, self.upsilon = table.get('beta'), table.get('ups')

    def level(self, v):
        return sum(abs(v) > lev for lev in self.levels)

    def last_block(self, cell):

        return int(self.top_block[self.cell_column[cell]])

    def all_cells(self, u, w):

        a, b = self.level(u), self.level(w)
        out = self.base[:, a, b].copy()
        for grade, lev, v in ((self.grade_l, a, abs(u)), (self.grade_shift, b, abs(w))):
            if lev < len(self.levels):
                g = grade[int(np.searchsorted(self.depths, self.levels[lev] - v, 'right') - 1), :, lev]
                out[1] += g[0]
                out[3] += g[2] + 2 * g[1]
                out[4] += g[3]
        return out

    def on_cell(self, cell, n, l):
        return tuple(float(x) for x in self.all_cells(abs(l), abs(l - n))[:, self.cell_column[cell]])

    def on_run(self, cell, n, l_first, l_last):

        return tuple(np.min([self.on_cell(cell, n, l) for l in range(l_first, l_last + 1)], 0))
