import types
from fractions import Fraction

import numpy as np
import torch

from nsorbit.arith.checks import require
from nsorbit.arith.precision import working_precision
from nsorbit.arith.backends import to_device, index_tensor, index_concat, index_host
from nsorbit.arith.balls import Exact, Ball, short_product_batch
from nsorbit.cells.cell_geometry import geometry, skeleton_layout, IntervalBasis
from nsorbit.cells.field_products import (FieldMultiplier, LG_TABLE, CURL, triple_table, FLOATS, MULT_CACHE,
                                          MULT_CACHE_SIZE, product_rule)
from nsorbit.cells.band_closing import BandTerms, Closings, equality_key, closing_factor, closing_factor_lazy
from nsorbit.cells.elimination import FormTail, zero_strips, park_snapshot

STORE_BUDGET_DEFAULT = 24e9
TABLE_PRECISION = 256

SINGLE_BLOCK_TAGS = ('pair_products', 'tail_rows', 'xk_gram', 'harmonic_gram', 'near_tables', 'lg_r', 'lg_v', 'leak',
                     'band_Y0', 'band_Y1', 'band_Y2', 'band_X0', 'band_X1', 'band_X2')
SQUARE_STRIP = 4096

STORE_SHARE = {'gram': .15, 'rows': .5, 'band': .12, 'cross': .12, 'lg': .1, 'other': .16}
STORE_CLASS_OF_TAG = {'harmonic_gram': 'gram', 'rows_block': 'rows', 'rows_cross': 'rows', 'band_columns': 'band',
                      'cross_ports': 'cross', 'lg_r': 'lg', 'lg_v': 'lg'}
STORE_ALWAYS_KEPT = ('mode_own',)
TESTS_PER_PRODUCT = 16
CLOSE_AT_NEW_GROUP = 3e7
CLOSE_WITHIN_GROUP = 4.5e7
NEXT = (1, 2, 0)
AFTER = (2, 0, 1)


def store_class(tag):

    return STORE_CLASS_OF_TAG.get(tag, 'other')


def nbytes(x):

    if x is None:
        return 0
    if isinstance(x, dict):
        return sum(nbytes(value) for value in x.values())
    if isinstance(x, (list, tuple)):
        return sum(nbytes(item) for item in x)
    if isinstance(x, torch.Tensor):
        return x.numel() * 16
    return int(np.prod(x.shape)) * 40


def store_fits(product_store, tag, size, budget):

    budget_class = store_class(tag)
    return product_store.get('bytes:' + budget_class, 0) + size <= budget * STORE_SHARE[budget_class]


def store_keep(product_store, key, value, budget):

    size = nbytes(value)
    named = isinstance(key, str)
    if named or key[0] in STORE_ALWAYS_KEPT or store_fits(product_store, key[0], size, budget):
        product_store[key] = value
        product_store['bytes'] = product_store.get('bytes', 0) + size
        if not named:
            counter = 'bytes:' + store_class(key[0])
            product_store[counter] = product_store.get(counter, 0) + size
    return value


def store_close(product_store, classes, budget):

    for budget_class in classes:
        product_store['bytes:' + budget_class] = budget


def equality_keys_of_matrices(info):

    tables = (info.get('K0_values', {}), info.get('closing_values', {}))
    matrix_entries = [(table, key) for table in tables for key, value in table.items()
                      if isinstance(value, torch.Tensor)]
    require(all(table[key].dtype == torch.complex128 for table, key in matrix_entries),
            'the matrices K_0 and the closing matrices are complex double')
    for table, key in matrix_entries:
        table[key] = equality_key(table[key])


class PaddedPortData(dict):


    def __init__(self, ar, entries):
        super().__init__(entries)
        self.ar = ar

    def __getitem__(self, i):
        rows, height = dict.__getitem__(self, i)
        require(len(rows) <= height, 'a port entry has no more rows than its height')
        matrix = to_device(torch.as_tensor(rows)).to(torch.complex128)
        return self.ar.data(torch.nn.functional.pad(matrix, (0, 0, height - len(rows), 0)))


class ModeData(types.SimpleNamespace):
    pass


class LazyProducts(dict):


    def __init__(self, pending):
        super().__init__()
        self.pending = pending

    def __missing__(self, key):
        self.pending.pop()()
        return self[key]


class LazyHarmonicTable(dict):


    def __init__(self, make):
        super().__init__()
        self.make = make

    def __missing__(self, a):
        return self.make(a)


class _CellFormPart2:










    def merge_columns(self, L):

        if len(L) < 2:
            return L
        ar = self.ar
        host_columns = [index_host(g) for _, g in L]
        union = np.unique(np.concatenate(host_columns))
        if len(union) == sum(len(c) for c in host_columns):
            return L
        merged = ar.zeros(L[0][0].shape[0], len(union))
        for (X, _), k in zip(L, host_columns):
            ar.accumulate(merged, None, self.dev_index(np.searchsorted(union, k)), ar.evaluate(X))
        return [(merged, self.dev_index(union))]

    def port_column_matrix(self, L, rows):

        ar = self.ar
        union = np.unique(np.concatenate([k for k, _, _ in L]))
        port_block = ar.zeros(rows, len(union))
        for k, X, f in L:
            ar.accumulate(port_block, None, self.dev_index(np.searchsorted(union, k)), X, f)
        return port_block, self.dev_index(int(self.n_x - self.n_ports) + union)

    def add_sym(self, a, b, X, f=1):

        self.ar.accumulate(self.F, a, b, X, f)
        self.ar.accumulate(self.F, b, a, X, f, True)

    def split_by_group(self, L, key):

        group_of = self.group_of
        by_group = {}
        for group in sorted({group_of[key(x)] for x in L}):
            by_group[group] = [x for x in L if group_of[key(x)] == group]
        return by_group

    def add_pair(self, i, j, B, f=1, yy=False):





        ar = self.ar
        a = self.geo[i].n_y
        b = self.geo[j].n_y
        xx = ar.slice(B, slice(a, None), slice(b, None))
        ar.accumulate(self.F, self.ix_x[i], self.ix_x[j], xx, f)
        ar.accumulate(self.F, self.ix_x[j], self.ix_x[i], xx, f, True)
        ar.accumulate(self.Fy[i], None, self.ix_x[j], ar.slice(B, slice(None, a), slice(b, None)), f)
        ar.accumulate(self.Fy[j], None, self.ix_x[i], ar.slice(B, slice(a, None), slice(None, b)), f, True)
        self.y_touch[i].add(('x', j))
        self.y_touch[j].add(('x', i))
        if not yy:
            return None
        block = ar.scale(f, ar.view(B, lambda t: t[:a, :b]))
        block_adjoint = ar.scale(f, ar.view(B, lambda t: t[:a, :b].mH.resolve_conj()))
        return ar.evaluate(block + block_adjoint)

    def add_row_pair(self, i, j, B):

        ar = self.ar
        b = self.geo[j].n_y
        xx = ar.slice(B, slice(None), slice(b, None))
        ar.accumulate(self.F, self.ix_rows[i], self.ix_x[j], xx)
        ar.accumulate(self.F, self.ix_x[j], self.ix_rows[i], xx, 1, True)
        ar.accumulate(self.Fy[j], None, self.ix_rows[i], ar.slice(B, slice(None), slice(None, b)), 1, True)
        self.y_touch[j].add(('t', i))

    def add_col(self, i, columns, B):

        ar = self.ar
        b = self.geo[i].n_y
        self.add_sym(self.ix_x[i], columns, ar.slice(B, slice(b, None), slice(None)))
        ar.accumulate(self.Fy[i], None, columns, ar.slice(B, slice(None, b), slice(None)))

    def subtract_square(self, Y, J, rest, columns, f, touched_by, skip_y=False):






        ar = self.ar
        geo = self.geo
        C = ar.cat([ar.view(Y_j, lambda t, n_y=geo[j].n_y: t[:, n_y:]) for Y_j, j in zip(Y, J)] + rest, 1)
        variables = index_concat([self.ix_x[j] for j in J] + columns)
        n = len(variables)
        wide = n > 2 * SQUARE_STRIP
        step = SQUARE_STRIP if wide else 2 * SQUARE_STRIP
        for start in range(0, n, step):
            if wide:
                strip = ar.slice(C, slice(None), slice(start, start + SQUARE_STRIP))
                ar.accumulate(self.F, variables, variables[start:start + SQUARE_STRIP], ar.hm(C, strip), -Exact.of(f))
            else:
                ar.accumulate(self.F, variables, variables, ar.hm(C, C), -Exact.of(f))
        if skip_y:
            return
        Yy = [ar.view(Y_j, lambda t, n_y=geo[j].n_y: t[:, :n_y]) for Y_j, j in zip(Y, J)]
        if Yy:
            norms = torch.stack([torch.linalg.matrix_norm(ar.mid(y)) for y in Yy]).cpu().numpy() + 1e-300
        else:
            norms = np.zeros(0)
        weights = norms / max(norms.sum(), 1e-300) * (1 - 2. ** -20)
        shares = [Fraction(int(x * 2 ** 30), 2 ** 30) + Fraction(1, 2 ** 40) for x in weights]
        require(sum(shares) <= 1, 'the shares of the y-y split add up to at most 1')
        Ya = ar.cat(Yy, 1)
        YC = ar.hm(Ya, C)
        YY = ar.hm(Ya, Ya)
        offset = 0
        for j, s in zip(J, shares):
            rows_j = slice(offset, offset + geo[j].n_y)
            offset += geo[j].n_y
            ar.accumulate(self.Fy[j], None, variables, ar.slice(YC, rows_j, slice(None)), -Exact.of(f))
            self.Hyy[j] = ar.evaluate(self.Hyy[j] - ar.scale(f / Exact(s), ar.view(YY, lambda t, r=rows_j: t[r, r])))
            self.y_touch[j] |= {('x', k) for k in J} | touched_by

    def curl_combine(self, C, M):

        ar = self.ar
        flat = ar.view(M, lambda t: t.reshape(t.shape[0], -1))
        return ar.view(ar.mm(self.real_data(C), flat), lambda t: t)

    def lg_tables(self, a, x=0):

        ar = self.ar
        d = self.deg
        Q1 = self.Q1
        nS = self.nS
        nV = self.nV
        low_v = self.ix_low_v
        G = self.as_cx(self.fields[a]['G']).reshape(9, d + 1, d + 1)
        M = self.curl_combine(LG_TABLE.transpose(2, 1, 0).reshape(27, 9), self.mult(G, Q1, Q1, Q1, x))
        low = ar.view(M, lambda t: t.reshape(9, 3, nS, nS)[:, :, :, low_v].permute(0, 2, 1, 3).reshape(9 * nS, 3 * nV))
        full = ar.view(M, lambda t: t.reshape(9, 3, nS, nS).permute(1, 2, 0, 3).reshape(3 * nS, 9 * nS))
        return low, full

    def _field_tables(self):

        ar = self.ar
        Q = self.Q
        Q1 = self.Q1
        nS = self.nS
        d = self.deg
        self.ix_low_v = self.dev_index(np.array([j * Q1 + l for j in range(Q) for l in range(Q)]))

        def strain():
            tables = {}
            for a in self.harmonics:
                S = self.as_cx(self.fields[a]['S']).reshape(9, d + 1, d + 1)
                tables[a] = ar.view(self.mult(S, Q1, Q1, Q1),
                                    lambda t: t.reshape(3, 3, nS, nS).permute(0, 2, 1, 3).reshape(3 * nS, 3 * nS))
            return tables

        self.S_mult = dict(self.memoized('strain_tables', strain))
        self.LG_low = dict(self.memoized('lg_low', lambda: {a: self.lg_tables(a)[0] for a in self.harmonics}))
        own_modes = [md for md, own in zip(self.modes, self.is_own) if own]

        def joins_own(a):
            for md in own_modes:
                s = (md['n'] - a[0], md['l'] - a[1])
                if s in self.index_of and self.is_own[self.index_of[s]]:
                    return True
            return False

        near = [a for a in self.harmonics if joins_own(a)]
        self.near_shifts = near
        self.pos_in_near = {a: position for position, a in enumerate(near)}
        if self.has_part_A and near:
            self.S_mult_cat, self.LG_low_cat = self.memoized(
                ('near_tables', tuple(near)),
                lambda: (ar.cat([self.S_mult[a] for a in near], 1), ar.cat([self.LG_low[a] for a in near], 1)))
        else:
            self.S_mult_cat = None
            self.LG_low_cat = None
        self.many_pairs = len(near) * len(own_modes) > 400

    def K0_for(self, n, md):





        md = md.get('k0_base', md)
        key = (abs(n),) + tuple(md[x] for x in ('e', 'e_omega', 'a_vK', 'a_om', 'a_s', 'a_v'))
        cache = self.K0_cache
        if key not in cache:
            g = geometry(FLOATS, self.box, abs(n) * self.m, self.q, self.Q, self.opt.get('xi_volume', 0))
            b = g.n_y
            form = (float(md['e']) * g.E + float(md['e_omega']) * g.E_omega - float(md['a_vK']) * g.top
                    + float(md['a_om']) * g.gram_Om + float(md['a_s']) * g.gram_S + float(md['a_v']) * g.gram_V)
            if (0, 0) in self.S_mult:
                def midpoint(u):
                    return self.ar.mid(u).to(torch.complex128)
                strain_velocity = g.S.mH @ (midpoint(self.LG_low[(0, 0)]) @ g.V)
                form = (form - g.Omega.mH @ (midpoint(self.S_mult[(0, 0)]) @ g.Omega)
                        + .5 * (strain_velocity + strain_velocity.mH))
            H0 = form[:b, :b]
            G0 = form[:b, b:]
            K0 = torch.linalg.solve_ex(H0, G0)[0]
            if n == 0:
                K0 = K0.real.to(torch.complex128)
            if self.box[0] > 0 and n == 0:
                corners = g.n_xi + skeleton_layout(self.q)[1][:, :, 3].ravel()
                exponent = torch.frexp(K0[:, corners].abs().amax(1) + 1e-200)[1].to(torch.int64) - 45
                unit = ((exponent + 1023) << 52).view(torch.float64)[:, None]
                grid = torch.view_as_complex(torch.round(torch.view_as_real(K0[:, corners[:3]] / unit))) * unit
                K0[:, corners[:3]] = grid
                K0[:, corners[3]] = -grid.sum(1)
            cache[key] = K0
        K0 = cache[key] if n >= 0 else cache[key].conj().resolve_conj()
        return K0, (n,) + key[1:]

    def _substitution(self, K0, b):

        ar = self.ar

        def shift(X):
            y = ar.view(X, lambda t: t[:, :b])
            remainder = ar.evaluate(ar.view(X, lambda t: t[:, b:]) - ar.mm(ar.view(X, lambda t: t[:, :b]), K0))
            return ar.cat([y, remainder], 1)

        def two_sided(X):
            return ar.adjoint(shift(ar.adjoint(shift(X))))

        return shift, two_sided

    def _prepare_modes(self):

        ar = self.ar
        self.K0_cache = self.memoized('K0', dict)
        self.shifted_cache = self.memoized('shifted', dict)
        self.energy = [None] * self.n_modes
        xi_volume = self.opt.get('xi_volume', 0)
        for i, md in enumerate(self.modes):
            g = self.geo[i]
            if ar.is_ball:
                g = geometry(ar, self.box, md['n'] * self.m, self.q, self.Q, xi_volume)
            own = self.is_own[i]
            if not own and i not in self.port_w:
                self.geo[i] = ModeData(n_y=g.n_y, n_xi=g.n_xi, n_x=g.n_x, S=None, V=None, Omega=None, OmV=None,
                                       rows=dict(phi=g.rows['phi'], Gamma=g.rows['Gamma']))
                continue
            b = g.n_y
            K0, key = self.K0_for(md['n'], md)
            if self.info is not None and self.groups:
                conj = (md['l'], md['n']) < (0, 0)
                self.info.setdefault('K0_values', {})[(md['n'], md['l'])] = (
                    K0.conj().resolve_conj() if conj else K0) + 0
            K0 = ar.data(K0)
            shift, two_sided = self._substitution(K0, b)
            if key not in self.shifted_cache:
                S = shift(g.S)
                V = shift(g.V)
                Om = ar.view(ar.mm(self.real_data(CURL), ar.view(S, lambda t: t.reshape(9, -1))),
                             lambda t: t.reshape(3 * self.nS, -1))
                self.shifted_cache[key] = (S, V, Om, ar.cat([Om, V]))
            S, V, Om, OmV = self.shifted_cache[key]
            mode_data = ModeData(n_y=b, n_xi=g.n_xi, n_x=g.n_x, S=S, V=V, Omega=Om, OmV=OmV, key=key,
                                 yy_S=g.yy_S, yy_V=g.yy_V, yy_Om=g.yy_Om, K0=K0,
                                 rows=dict(phi=g.rows['phi'], Gamma=g.rows['Gamma']))
            if own:
                self._own_terms(i, md, g, mode_data, shift, two_sided)
            self.geo[i] = mode_data
        self.OmV = [None if self.geo[i].Omega is None else self.geo[i].OmV for i in range(self.n_modes)]
        if self.product_store is None:
            self.K0_cache.clear()
            self.shifted_cache.clear()

    def _own_terms(self, i, md, g, mode_data, shift, two_sided):

        ar = self.ar
        scale = ar.scale
        evaluate = ar.evaluate
        key = mode_data.key
        stored = self.product_store is not None

        def weighted(w_om, w_s, w_v):

            if stored:
                u = self.memoized(('mode_own', key, 3),
                                  lambda: [two_sided(g.gram_Om), two_sided(g.gram_S), two_sided(g.gram_V)])
                return evaluate(scale(w_om, u[0]) + scale(w_s, u[1]) + scale(w_v, u[2]))
            return two_sided(evaluate(scale(w_om, g.gram_Om) + scale(w_s, g.gram_S) + scale(w_v, g.gram_V)))

        if not self.has_part_B:
            self.energy[i] = None
        elif not stored:
            self.energy[i] = two_sided(evaluate(scale(md['e'], g.E) + scale(md['e_omega'], g.E_omega)
                                                - scale(md['a_vK'], g.top)))
        else:
            u = self.memoized(('mode_own', key, 'E'), lambda: [two_sided(g.E), two_sided(g.E_omega), two_sided(g.top)])
            self.energy[i] = evaluate(scale(md['e'], u[0]) + scale(md['e_omega'], u[1]) - scale(md['a_vK'], u[2]))
        mode_data.pot = weighted(md['a_om'], md['a_s'], md['a_v']) if self.has_part_B else None
        crossed = self.groups and self.has_part_B and (self.n_ports or md['y_om'] or md['y_s'] or md['y_v'])
        mode_data.yg = weighted(md['y_om'], md['y_s'], md['y_v']) if crossed else None
        if 'y_port' in md and i in self.port_w:
            p = md['y_port']
            mode_data.yg_port = two_sided(evaluate(scale(p[0], g.gram_Om) + scale(p[1], g.gram_S)
                                                   + scale(p[2], g.gram_V)))
        mode_data.xpot = weighted(md['x_om'], md['x_s'], md['x_v']) if 'x_om' in md and self.has_part_B else None
        if md['has_rows']:
            box = self.box
            row0, rowV = self.memoized(
                ('mode_own', key),
                lambda: (shift(evaluate(g.rows['y0'] + scale(box[2], g.rows['yZ']))), shift(g.rows['yV'])))

            mode_data.own = evaluate(row0 + scale(Exact(0, md['omega']), rowV))
            self.own_row_freq[i] = evaluate(scale(Exact(0, 1), rowV)) if self.opt.get('frequency_form') else None
            if self.part != 'AB':
                mode_data.own = row0 if self.has_part_A else evaluate(scale(Exact(0, md['omega']), rowV))

    def drop_y(self, X, g):

        ar = self.ar
        return ar.cat([ar.zeros(X.shape[0], g.n_y), ar.view(X, lambda t: t[:, g.n_y:])], 1)

    def xk_constant(self, j):

        ar = self.ar
        g = self.geo[j]
        md = self.modes[j]
        b = g.n_y
        Q = self.Q
        Q1 = self.Q1
        nS = self.nS
        nV = self.nV
        box = self.box

        def r_step(k):

            if self.mult.axis:
                return Exact(0)
            return Exact(Fraction(box[1] - box[0]) ** 2 / 4 * Fraction(k * k, 4 * k * k - 1))

        top_S = self.dev_index(np.array([a * nS + Q * Q1 + l for a in range(9) for l in range(Q + 1)]))
        top_V = self.dev_index(np.array([a * nV + (Q - 1) * Q + l for a in range(3) for l in range(Q)]))
        a_s2 = max(Fraction(md['a_s']) ** 2, (Fraction(md['a_s']) + 2 * Fraction(md['a_om'])) ** 2)

        def grams():
            products = []
            for X, top in ((g.S, top_S), (g.V, top_V)):
                x = ar.view(X, lambda t, top=top: t[top][:, b:])
                products.append(ar.hm(x, x))
            return products

        gs, gv = self.memoized(('mode_own', g.key, 'XC'), grams)
        ar.accumulate(self.F, self.ix_x[j], self.ix_x[j], gs,
                      -20 * Exact(a_s2) * r_step(Q1) / Exact(md['beta_s']))
        ar.accumulate(self.F, self.ix_x[j], self.ix_x[j], gv,
                      -20 * Exact(md['a_v']) ** 2 * r_step(Q) / Exact(md['beta_v']))

    def _curl_pairing(self, g, a, S_j, V_j, Om_j):

        ar = self.ar
        lg = self.LG_low[a]
        lg_t = ar.view(lg, lambda t: t.t())
        return ar.evaluate(ar.hm(g.S, ar.scale(.5, ar.mm(lg, V_j)))
                           - ar.hm(g.Omega, ar.mm(self.S_mult[a], Om_j))
                           + ar.hm(g.V, ar.scale(.5, ar.mm(lg_t, S_j))))


class _CellFormPart3:


    def _own_and_cross_potentials(self):



        ar, F = self.ar, self.F
        modes, geo, own = self.modes, self.geo, self.is_own
        harmonics, port_w = self.harmonics, self.port_w
        nS, nV = self.nS, self.nV

        def source(md, alpha):

            return self.index_of.get((md['n'] - alpha[0], md['l'] - alpha[1]))

        self.pending_products = {}
        self.last_seer = {}
        for i, md in enumerate(modes):
            if own[i]:
                for alpha in harmonics:
                    j = source(md, alpha)
                    if j is not None:
                        self.last_seer[j] = i
        self.product_keys = {}
        if self.product_store is not None and self.has_part_A and not self.many_pairs:
            for i, md in enumerate(modes):
                if not own[i]:
                    continue
                for alpha in harmonics:
                    j = source(md, alpha)
                    if j is not None and own[j]:
                        self.product_keys[j] = (self.product_keys.get(j, ('pair_products', geo[j].key))
                                                + ((geo[i].key, alpha),))
        self.product_hits = {j for j in self.product_keys if self.product_keys[j] in self.product_store}
        port_images = {}

        for i, md in enumerate(modes):
            if not own[i]:
                continue
            g = geo[i]
            x_vars, y_vars = slice(g.n_y, None), slice(0, g.n_y)

            if self.part == 'B':
                def yy_block(X):
                    return ar.view(X, lambda u: u[:g.n_y, :g.n_y])
                whole = self.energy[i] + g.pot
                H_y = (yy_block(self.energy[i]) - ar.scale(md['A_om'], g.yy_Om)
                       - ar.scale(md['A_s'], g.yy_S) - ar.scale(md['A_v'], g.yy_V))
                if g.yg is not None:
                    whole = whole - g.yg
                    H_y = H_y - ar.scale(2, yy_block(g.yg))
                whole = ar.evaluate(whole)
                self.Hyy[i] = ar.evaluate(H_y)
                self.energy[i] = None
                ar.accumulate(F, self.ix_x[i], self.ix_x[i], ar.slice(whole, x_vars, x_vars))
                ar.accumulate(self.Fy[i], None, self.ix_x[i], ar.slice(whole, y_vars, x_vars))
                self.y_touch[i].add(('x', i))
                if g.xpot is not None:
                    ar.accumulate(F, self.ix_x[i], self.ix_x[i], ar.slice(g.xpot, x_vars, x_vars), -1)
                self.xk_constant(i)

            if not self.has_part_A:

                port_sources = []
                for alpha in harmonics:
                    j = source(md, alpha)
                    if (j is not None and not own[j] and j in port_w
                            and self.ports_reach(md['l'], modes[j]['l'])):
                        port_sources.append((alpha, j))
                for group, pairs in self.split_by_group(port_sources, lambda pair: pair[1]).items():
                    self.cross_port_work.setdefault(group, []).append((i, pairs))
                if self.groups and i in port_w:
                    w = port_w[i]
                    x = ar.mm(g.yg if 'y_port' not in md else g.yg_port, w)
                    self.add_col(i, self.port_cols_w(i), x)
                    ar.accumulate(F, self.port_cols_w(i), self.port_cols_w(i), ar.hm(port_w[i], x), -1)
                continue

            if self.part == 'A':
                yg = None
            else:
                yg = g.yg
                self.Hyy[i] = ar.evaluate(self.add_pair(i, i, self.energy[i], .5, True)
                                          - ar.scale(md['A_om'], g.yy_Om)
                                          - ar.scale(md['A_s'], g.yy_S) - ar.scale(md['A_v'], g.yy_V))
                self.add_pair(i, i, g.pot, .5)
                if g.xpot is not None:
                    ar.accumulate(F, self.ix_x[i], self.ix_x[i], ar.slice(g.xpot, x_vars, x_vars), -1)
                if yg is not None:
                    self.Hyy[i] = ar.evaluate(self.Hyy[i]
                                              + ar.scale(2, self.add_pair(i, i, ar.evaluate(-yg), .5, True)))
            self.energy[i] = None

            sources = [source(md, alpha) for alpha in harmonics]
            if any(j is not None and own[j] and j not in self.product_hits for j in sources):
                Z_om = ar.evaluate(-ar.hm(g.Omega, self.S_mult_cat))
                Z_s = ar.hm(g.S, self.LG_low_cat)
            else:
                Z_om = Z_s = None
            for alpha, j in zip(harmonics, sources):
                if j is None:
                    continue
                if not own[j]:
                    if j in port_w and self.ports_reach(md['l'], modes[j]['l']):
                        if not port_images.get(j):
                            port_images[j] = [ar.evaluate(ar.mm(Y, port_w[j]))
                                              for Y in (geo[j].V, geo[j].Omega, geo[j].S)]
                        V_w, Om_w, S_w = port_images[j]
                        x = self._curl_pairing(g, alpha, S_w, V_w, Om_w)
                        self.add_col(i, self.port_cols_w(j), x)
                        if i in port_w:
                            x = ar.evaluate(ar.scale(-.5, ar.hm(port_w[i], x)))
                            ar.add_into(F, self.port_cols_w(i)[:, None], self.port_cols_w(j)[None], x)
                            ar.add_into(F, self.port_cols_w(j)[:, None], self.port_cols_w(i)[None], ar.adjoint(x))
                    continue
                if j in self.product_hits:
                    piece = None
                else:
                    k = self.pos_in_near[alpha]
                    piece = ar.cat([ar.slice(Z_om, slice(None), slice(k * 3 * nS, (k + 1) * 3 * nS)),
                                    ar.slice(Z_s, slice(None), slice(k * 3 * nV, (k + 1) * 3 * nV))], 1)
                self.pending_products.setdefault(j, []).append((i, piece))
            Z_om = Z_s = None

            completed = [j for j in self.pending_products
                         if self.last_seer[j] == i or (self.many_pairs and len(self.pending_products[j]) >= 8)]
            for j in completed:
                seer_pieces = self.pending_products.pop(j)

                def stacked():

                    return ar.mm(ar.cat([piece for _, piece in seer_pieces]), self.OmV[j])
                B = self.memoized(self.product_keys[j], stacked) if j in self.product_keys else stacked()
                row_start = 0
                for seer, _ in seer_pieces:
                    n = geo[seer].n_y + geo[seer].n_xi + geo[seer].n_x
                    self.add_pair(seer, j, ar.slice(B, slice(row_start, row_start + n), slice(None)), .5)
                    row_start += n
                seer_pieces = B = None

            if self.groups and i in port_w:
                x = ar.mm(yg if 'y_port' not in md else g.yg_port, port_w[i])
                self.add_col(i, self.port_cols_w(i), x)
                ar.add_into(F, self.port_cols_w(i)[:, None], self.port_cols_w(i)[None],
                            ar.evaluate(-ar.hm(port_w[i], x)))

    def _cross_port_columns(self):


        ar, geo, port_w = self.ar, self.geo, self.port_w
        for group_entries in self.cross_port_work.values():
            width = len(self.port_cols_w(group_entries[0][1][0][1]))
            targets = {j for _, pairs in group_entries for _, j in pairs}
            chunk_width = max(256, int((1.5e8 if self.n_all < 20000 else 4e7) / (1443 * len(targets))))
            for first_column in range(0, width, chunk_width):
                images = {}

                def chunk(j):
                    return ar.slice(port_w[j], slice(None), slice(first_column, first_column + chunk_width))
                for i, pairs in group_entries:
                    g = geo[i]
                    key = ('cross_ports', g.key) + tuple((geo[j].key, alpha) for alpha, j in pairs)
                    if key in self.product_store or store_fits(self.product_store, 'cross_ports',
                                                               len(pairs) * g.S.shape[1] ** 2 * 44,
                                                               self.store_budget):
                        def whole():
                            return ar.cat([self._curl_pairing(g, alpha, geo[j].S, geo[j].V, geo[j].Omega)
                                           for alpha, j in pairs], 1)
                        x = ar.mm(self.memoized(key, whole), ar.cat([chunk(j) for _, j in pairs]))
                    else:
                        for _, j in pairs:
                            if not images.get(j):
                                images[j] = [ar.evaluate(ar.mm(Y, chunk(j)))
                                             for Y in (geo[j].V, geo[j].Omega, geo[j].S)]

                        tables = (lambda alpha: self.LG_low[alpha],
                                  lambda alpha: self.S_mult[alpha],
                                  lambda alpha: ar.view(self.LG_low[alpha], lambda u: u.t()))
                        T = [ar.mm(ar.cat([table(alpha) for alpha, _ in pairs], 1),
                                   ar.cat([images[j][u] for _, j in pairs]))
                             for u, table in enumerate(tables)]
                        x = ar.evaluate(ar.hm(g.S, ar.scale(.5, T[0])) - ar.hm(g.Omega, T[1])
                                        + ar.hm(g.V, ar.scale(.5, T[2])))
                    columns = self.port_cols_w(pairs[0][1])[first_column:first_column + chunk_width]
                    self.add_col(i, columns, x)
                    if i in port_w:
                        self.add_sym(self.port_cols_w(i), columns, ar.hm(port_w[i], x), Fraction(-1, 2))
                images = x = None

    def _xk_diagonal(self):



        if not self.has_part_A:
            return
        ar, modes, geo, harmonics = self.ar, self.modes, self.geo, self.harmonics
        Q, Q1, deg, nS, nV = self.Q, self.Q1, self.deg, self.nS, self.nV
        kr, kz = Q + deg + 3, Q + deg + 1
        nf = kr * kz

        beyond_s = np.ones((kr, kz), bool)
        beyond_s[:Q1, :Q1] = False
        beyond_v = np.ones((kr, kz), bool)
        beyond_v[:Q, :Q] = False
        tail_s = index_tensor(np.flatnonzero(beyond_s))
        tail_v = index_tensor(np.flatnonzero(beyond_v))
        L_flat = LG_TABLE.transpose(2, 1, 0).reshape(27, 9)
        curl_squared = np.einsum('as,bt->stab', CURL, CURL).reshape(81, 9)
        has_s_only_band = any(b['Lam_v'] is None for b in self.band)

        def as_complex(coefficients):
            return to_device(torch.as_tensor(coefficients)).to(torch.complex128)

        def tail_gram_matrices(alpha, ba, mult, traces_only=False):
            def L_G_tail(x):
                G = mult(as_complex(self.fields[alpha]['G']).reshape(9, deg + 1, deg + 1), Q1, kr, kz, x)
                return ba.view(ba.mm(ba.data(torch.as_tensor(L_flat)), ba.view(G, lambda u: u.reshape(9, -1))),
                               lambda u: u)
            s_tail = ba.view(mult(as_complex(self.fields[alpha]['S']).reshape(9, deg + 1, deg + 1), Q1, kr, kz),
                             lambda u: u[:, tail_s].reshape(9, -1))
            C = ba.view(ba.mm(ba.data(torch.as_tensor(curl_squared)), s_tail),
                        lambda u: u.reshape(9, 9, len(tail_s), nS).permute(0, 2, 1, 3).reshape(-1, 9 * nS))
            Lg = L_G_tail(0)
            A_s = ba.cat([ba.evaluate(-C),
                          ba.evaluate(ba.scale(.5, ba.view(
                              Lg, lambda u: u.reshape(9, 3, nf, nS)[:, :, tail_s][:, :, :, self.ix_low_v]
                              .permute(0, 2, 1, 3).reshape(-1, 3 * nV))))], 1)
            A_v = ba.view(Lg, lambda u: u.reshape(9, 3, nf, nS)[:, :, tail_v].permute(1, 2, 0, 3).reshape(-1, 9 * nS))
            if traces_only:
                return torch.stack([(X.abs() ** 2).sum() for X in (A_s, A_v)])
            grams = (ba.hm(A_s, A_s), ba.hm(A_v, A_v))
            if not has_s_only_band:
                return grams + (None,)
            Y = ba.view(L_G_tail(1),
                        lambda u: u.reshape(9, 3, nf, nS)[:, :, tail_s].permute(1, 2, 0, 3).reshape(-1, 9 * nS))
            return grams + (ba.hm(Y, Y),)

        upper = [alpha for alpha in harmonics if alpha >= (0, 0)]

        def weights_w_alpha():

            multiplier_key = (product_rule(FLOATS),) + self.mult_key[1:]
            MULT_CACHE[multiplier_key] = MULT_CACHE.get(multiplier_key) or FieldMultiplier(FLOATS, self.box, deg, Q)
            tail_norms = dict(zip(upper, torch.stack([tail_gram_matrices(alpha, FLOATS, MULT_CACHE[multiplier_key], True)
                                                 for alpha in upper]).cpu().numpy() ** .5))
            tail_norms = np.array([tail_norms[max(alpha, (-alpha[0], -alpha[1]))] for alpha in harmonics])
            return [{alpha: Fraction(int(v * 2 ** 30) + 1, 2 ** 30)
                     for alpha, v in zip(harmonics, y / max(y.sum(), 1e-300) * .9)}
                    for y in tail_norms.T]

        store = self.product_store
        if store is None:
            weights = weights_w_alpha()
        else:
            weights = store.setdefault('w_alpha', None) or weights_w_alpha()
            store['w_alpha'] = weights
        self.w_alpha = weights
        w_s, w_v = weights
        if self.info is not None:
            for w in weights:
                self.info.setdefault('shares', []).append({alpha: str(v) for alpha, v in w.items()})
        require(sum(w_s.values()) <= Fraction(19, 20) and sum(w_v.values()) <= Fraction(19, 20),
                "the weights w_alpha of X_K sum to at most 19/20")

        band_of = {(b['n'], b['l']): b for b in self.band}
        eta = Exact(Fraction(1, 4))

        def factors(md, alpha):

            t = (md['n'] + alpha[0], md['l'] + alpha[1])
            f = Exact(1) / (Exact(self.r_low) * Exact(self.opt['theta_B']))
            zero = Exact(0)
            if t in self.index_of:
                target = modes[self.index_of[t]]
                return (1 / (Exact(target['beta_s']) * Exact(w_s[alpha])),
                        1 / (4 * Exact(target['beta_v']) * Exact(w_v[alpha])), zero)
            if t not in band_of:
                return (zero, zero, zero)
            b = band_of[t]
            if b['Lam_v'] is None:
                return (f * (1 + eta) / (Exact(b['Lam_s']) * Exact(w_s[alpha])), zero,
                        f * (1 + 1 / eta) / (4 * Exact(b['Lam_s']) * (abs(b['n'] * self.m) - 1) ** 2
                                             * Exact(w_v[alpha])))
            return (f / (Exact(b['Lam_s']) * Exact(w_s[alpha])),
                    f / (4 * Exact(b['Lam_v']) * Exact(w_v[alpha])), zero)

        keys = {}
        for j, md in enumerate(modes):
            if not self.is_own[j]:
                continue
            parts = []
            for alpha in harmonics:
                t = (md['n'] + alpha[0], md['l'] + alpha[1])
                if t in self.index_of:
                    target = modes[self.index_of[t]]
                    parts.append((alpha, target['beta_s'], target['beta_v']))
                elif t in band_of:
                    parts.append((alpha, t[0], band_of[t]['Lam_s'], band_of[t]['Lam_v']))
                else:
                    parts.append(None)
            keys[j] = ('xk_gram', geo[j].key) + tuple(parts)

        to_form = [j for j in keys if store is None or keys[j] not in store]
        n_s, n_v = 9 * nS + 3 * nV, 9 * nS
        if to_form:
            X_s = ar.zeros(len(to_form), n_s * n_s)
            X_v = ar.zeros(len(to_form), n_v * n_v)

            def rounded_up(c):
                return float(c.re) * (1 + 2. ** -51)

            def stacked_rows(matrices):
                return ar.cat([ar.view(X, lambda u: u.reshape(1, -1)) for X in matrices])

            def float_data(x):
                return ar.data(torch.as_tensor(x, dtype=torch.float64))

            for start in range(0, len(upper), 6):
                grams = {alpha: self.memoized(('harmonic_gram', alpha, has_s_only_band),
                                              lambda alpha=alpha: tail_gram_matrices(alpha, ar, self.mult))
                         for alpha in upper[start:start + 6]}

                grams.update({(-alpha[0], -alpha[1]): [None if X is None else
                                                       (ar.evaluate(X.conj()) if ar.is_ball else X.conj().resolve_conj())
                                                       for X in v]
                              for alpha, v in list(grams.items()) if alpha != (0, 0)})
                coefficient_table = np.array([[[rounded_up(c) for c in factors(modes[j], alpha)] for alpha in grams]
                                 for j in to_form])
                ar.accumulate(X_s, None, None, ar.mm(float_data(coefficient_table[:, :, 0]),
                                                     stacked_rows([v[0] for v in grams.values()])))
                ar.accumulate(X_v, None, None,
                              ar.mm(float_data(np.c_[coefficient_table[:, :, 1], coefficient_table[:, :, 2]]
                                               if has_s_only_band else coefficient_table[:, :, 1]),
                                    stacked_rows([v[1] for v in grams.values()]
                                            + ([v[2] for v in grams.values()] if has_s_only_band else []))))

        for j, key in keys.items():
            g = geo[j]

            def gram_on_Ux():

                row = to_form.index(j)
                Ux = ar.cat([ar.slice(g.S, slice(None), slice(g.n_y, None)),
                             ar.slice(g.V, slice(None), slice(g.n_y, None))])
                X = ar.view(X_s, lambda u: u[row].reshape(n_s, n_s))
                first = index_tensor(np.arange(n_v))
                ar.accumulate(X, first, first, ar.view(X_v, lambda u: u[row].reshape(n_v, n_v)))
                return ar.hm(Ux, ar.mm(X, Ux))
            ar.accumulate(self.F, self.ix_x[j], self.ix_x[j], self.memoized(key, gram_on_Ux), -1)
            if self.part == 'AB':
                self.xk_constant(j)


class _CellFormPart4:



    def _row_tables(self):


        ar = self.ar
        self.jr = max(self.q + self.deg + 3, self.Q1)
        self.jz = max(self.q + self.deg + 1, self.Q1)
        self.low_s_mask = np.zeros((self.jr, self.jz), dtype=bool)
        self.low_s_mask[:self.Q1, :self.Q1] = True
        self.low_v_mask = np.zeros((self.jr, self.jz), dtype=bool)
        self.low_v_mask[:self.Q, :self.Q] = True
        self._masked_row_index = {}

        def field_rows(r_power):
            conjugate_fields = torch.cat(
                [self.as_cx(self.fields[a][name]).conj() for a in self.harmonics for name in ('W', 'O')], 0)
            product = self.mult(conjugate_fields, self.q1, self.jr, self.jz, r_power)
            return ar.view(product, lambda u: u.reshape(-1, self.q1 * self.q1))

        self.W_rows = self.memoized('rows_W', lambda: field_rows(0))
        self.W_rows_r = self.memoized('rows_W_r', lambda: field_rows(1)) if self.band else None
        self.test_phi = {}
        self.seen_pairs = set()
        self.pending_need = []
        self.row_W = LazyProducts(self.pending_need)
        self.row_O = LazyProducts(self.pending_need)
        self.row_Or = LazyProducts(self.pending_need)
        self.band_keys = {(b['n'], b['l']) for b in self.band}
        self.nj = self.jr * self.jz
        self.ix_low_q = self.dev_index([j * self.Q1 + k for j in range(self.q1) for k in range(self.q1)])
        self.harmonic_pos = {a: k for k, a in enumerate(self.harmonics)}

    def n_set(self, modes_ix):

        return frozenset(self.modes[i]['n'] for i in modes_ix)

    def as_complex(self, X):
        if self.ar.is_ball:
            return self.ar.as_complex(X)
        return X.to(torch.complex128)

    def stack_tests(self, matrices):

        if self.ar.is_ball:
            return Ball.leaf(*[torch.stack([x.parts()[k] for x in matrices]) for k in (0, 1, 2)])
        return torch.stack(matrices)

    def batched_mm(self, X, Y):
        if self.ar.is_ball:
            return short_product_batch(X, Y)
        return X @ Y

    def masked_rows(self, mask, copies):

        key = (mask.tobytes(), copies)
        if self._masked_row_index.get(key) is None:
            block = self.jr * self.jz
            self._masked_row_index[key] = self.dev_index(np.concatenate(
                [k * block + np.where(mask.ravel())[0] for k in range(copies)]))
        return self._masked_row_index[key]

    def need(self, pairs, with_r=False):



        ar = self.ar
        harmonic_count = len(self.harmonics)
        for nt in {self.n_rows[i] for (i, s) in pairs}:
            same = [p for p in pairs if self.n_rows[p[0]] == nt]
            for start in range(0, len(same), TESTS_PER_PRODUCT):
                batch = same[start:start + TESTS_PER_PRODUCT]
                nb = len(batch)
                shifts = self.dev_index([self.harmonic_pos[(self.modes[i]['n'] - s[0], self.modes[i]['l'] - s[1])]
                                         for (i, s) in batch])
                for (i, s) in batch:
                    n = self.modes[i]['n']
                    if n not in self.test_phi:
                        self.test_phi[n] = self.as_complex(ar.cat(
                            [ar.view(x, lambda u: u[self.ix_low_q]) for x in self.geo[i].rows['phi']], 1))
                phi = self.stack_tests([self.test_phi[self.modes[i]['n']] for (i, s) in batch])
                product = self.batched_mm(
                    ar.view(self.W_rows, lambda u: u.reshape(harmonic_count, 6 * self.nj, -1)[shifts]), phi)
                self._cross_rows(product, nb, nt, 0, +1, self.row_W, batch)
                self._cross_rows(product, nb, nt, 1, -1, self.row_O, batch)
                del product
                if with_r:
                    product_r = self.batched_mm(
                        ar.view(self.W_rows_r,
                                lambda u: u.reshape(harmonic_count, 2, 3 * self.nj, -1)[shifts, 1]), phi)
                    self._cross_rows(product_r, nb, nt, 0, -1, self.row_Or, batch)

    def _cross_rows(self, P, nb, nt, which, sign, target, batch):

        ar = self.ar
        first, second = (NEXT, AFTER) if sign > 0 else (AFTER, NEXT)
        nj = self.nj

        def pick(x, y):
            index_a = self.dev_index(list(x))
            index_b = self.dev_index(list(y))
            return ar.view(P, lambda u: u.reshape(nb, -1, 3, nj, 3, nt)[:, which][:, index_a, :, index_b]
                           .permute(1, 0, 2, 3).reshape(-1, nt))

        R = ar.evaluate(pick(first, second) - pick(second, first))
        height = 3 * nj
        target.update({pair: ar.slice(R, slice(z * height, (z + 1) * height), slice(None))
                       for z, pair in enumerate(batch)})

    def drop(self):
        self.row_W.clear()
        self.row_O.clear()
        self.row_Or.clear()
        self.pending_need.clear()

    def rows_against(self, i, targets):

        ar = self.ar
        self.need([(i, s) for (s, X) in targets])
        stress_rows = self.masked_rows(self.low_s_mask, 3)
        velocity_rows = self.masked_rows(self.low_v_mask, 3)
        out = [ar.hm(ar.cat([ar.view(self.row_W[(i, s)], lambda u: u[stress_rows]),
                             ar.view(self.row_O[(i, s)], lambda u: u[velocity_rows])]), X)
               for (s, X) in targets]
        self.drop()
        return out

    def leak(self, seers, X, f, ck=None):

        ar = self.ar
        ix = index_concat([self.ix_rows[i] for i in seers])
        if ck:
            def gram_matrix():
                Y = X()
                return ar.hm(Y, Y)
            gram = self.memoized(('leak',) + ck, gram_matrix)
            ar.accumulate(self.F, ix, ix, gram, -Exact.of(f))
            return
        if callable(X):
            X = X()
        ar.accumulate(self.F, ix, ix, ar.hm(X, X), -Exact.of(f))

    def tail_terms(self, md):



        ar = self.ar
        s = (md['n'], md['l'])
        seers = [i for i in range(self.n_modes) if (i, s) in self.seen_pairs and self.is_own[i]]
        if not seers or not self.has_part_A:
            return

        def stacked(products, mask):
            if len(products) == 0:
                self.need([(i, s) for i in seers])
            rows = self.masked_rows(mask, 3)
            return ar.view(ar.cat([products[(i, s)] for i in seers], 1), lambda u: u[rows])

        j = self.index_of[s]
        seer_harmonics = self.n_set(seers)

        def leak_key(part):
            return ('tail', s[0], s[1] - self.own_group, part, seer_harmonics)

        if self.is_own[j]:
            B = self.memoized(
                ('tail_rows', self.geo[j].key, tuple(self.modes[i]['n'] for i in seers)),
                lambda: ar.hm(ar.cat([stacked(self.row_W, self.low_s_mask),
                                      stacked(self.row_O, self.low_v_mask)]), self.OmV[j]))
            start = 0
            for i in seers:
                self.add_row_pair(i, j, ar.slice(B, slice(start, start + self.n_rows[i]), slice(None)))
                start += self.n_rows[i]
        self.leak(seers, lambda: stacked(self.row_W, ~self.low_s_mask),
                  2 / (Exact(md['lam_s']) * self.share(s)), ck=leak_key(0))
        self.leak(seers, lambda: stacked(self.row_O, ~self.low_v_mask),
                  1 / (Exact(md['lam_v']) * self.share(s)), ck=leak_key(1))
        self.drop()

    def _hold_columns(self):



        ar = self.ar
        self.hold_rhat = {}
        columns = self.hold_cols
        if not columns:
            return
        hold_count = columns['k']
        if 'd' in columns:
            hold_degree = columns['d']
        else:
            hold_degree = next(iter(columns['b'].values())).shape[-1] - 1
        r_extent = max(hold_degree + 2, self.Q1)
        z_extent = max(hold_degree + 1, self.Q1)
        axis = self.mult.axis
        with working_precision(TABLE_PRECISION):
            basis = IntervalBasis(self.box[0], self.box[1], 2 * hold_degree + self.Q + 6, axis)
            exact = triple_table(basis, basis.I if axis else basis.R, basis.h, hold_degree, 1, r_extent) \
                * (1 / basis.val_hi[0])
            rhat = ar.table(exact, precision=TABLE_PRECISION)
        self.ix_hold = ix_hold = self.dev_index(self.n_x - self.n_cols + np.arange(2 * hold_count))
        resolved = np.zeros((r_extent, z_extent), dtype=bool)
        resolved[:self.Q1, :self.Q1] = True

        def masked(mask, copies):
            return self.dev_index(np.concatenate(
                [k * r_extent * z_extent + np.where(mask.ravel())[0] for k in range(copies)]))

        def rhat_coefficients(values):

            nf, nb = values.shape[:2]
            padded = torch.nn.functional.pad(self.as_cx(values), (0, z_extent - hold_degree - 1))
            by_degree_in_r = padded.permute(2, 1, 3, 0).reshape(hold_degree + 1, -1)
            product = ar.mm(rhat, ar.data(by_degree_in_r))
            return ar.view(product, lambda u: u.reshape(r_extent, nb, z_extent, nf).permute(1, 0, 2, 3)
                           .reshape(nb * r_extent * z_extent, nf))

        for s in set(columns['Xl']) | set(columns['Xh']):
            zero = np.zeros((hold_count, 9, hold_degree + 1, hold_degree + 1))
            self.hold_rhat[s] = rhat_coefficients(torch.cat([0.5 * self.as_cx(columns['Xl'].get(s, zero)),
                                                             self.as_cx(columns['Xh'].get(s, zero))]))
        for i, (g, md) in enumerate(zip(self.geo, self.modes)):
            if not self.is_own[i]:
                continue
            s = (md['n'], md['l'])
            if s in self.hold_rhat:
                X = self.hold_rhat[s]
                resolved_rows = masked(resolved, 9)
                B = ar.hm(ar.view(X, lambda u: u[resolved_rows]), g.S)
                ny = g.n_y
                ar.add_into(self.F, ix_hold[:, None], self.ix_x[i][None], ar.view(B, lambda u: u[:, ny:]))
                ar.add_into(self.F, self.ix_x[i][:, None], ix_hold[None],
                            ar.view(B, lambda u: u[:, ny:].mH.resolve_conj()))
                ar.add_into(self.Fy[i], slice(None), ix_hold, ar.view(B, lambda u: u[:, :ny].mH.resolve_conj()))
                beyond_rows = masked(~resolved, 9)
                beyond = ar.view(X, lambda u: u[beyond_rows])
                if beyond.shape[0] > 0:
                    ar.add_into(self.F, ix_hold[:, None], ix_hold[None],
                                ar.scale(-1 / Exact(md['gamma']), ar.hm(beyond, beyond)))
            if s in columns['b'] and md['has_rows']:
                resolved_rows = masked(resolved, 3)
                B = ar.hm(ar.cat(g.rows['phi']),
                          ar.view(rhat_coefficients(self.as_cx(columns['b'][s])), lambda u: u[resolved_rows]))
                ar.add_into(self.F, self.ix_rows[i][:, None], ix_hold[None, :hold_count], B)
                ar.add_into(self.F, ix_hold[:hold_count, None], self.ix_rows[i][None], ar.adjoint(B))

    def _band_tables(self):

        def table(tag, r_power):
            return LazyHarmonicTable(
                lambda a: self.memoized((tag, a), lambda: self.lg_tables(a, r_power)[1]))

        self.LG_r = table('lg_r', 1)
        self.LG_v = table('lg_v', 0)
        self.curl_T = self.real_data(CURL.T)

    def row_terms(self, i, g, md):



        ar = self.ar
        n, l = md['n'], md['l']
        targets = [(n - a[0], l - a[1]) for a in self.harmonics]
        neighbour_groups = {self.group_of[self.index_of[t]] for t in targets if t in self.index_of}
        sources = neighbour_groups - {self.group_of[i]} - set()
        own = self.is_own[i]
        closing = {}
        if own:
            self.add_row_pair(i, i, g.own)
            closing = {src: self.closing_inverse(i, src) for src in sources} if self.has_part_B else {}
            if self.has_part_B:
                ar.accumulate(self.F, self.ix_rows[i], self.ix_rows[i], g.rows['Gamma'],
                              -(1 / Exact(md['tau']) + Exact(md.get('ups', 0))))
            for src in closing:
                ar.accumulate(self.F, self.ix_rows[i], self.ix_rows[i], closing[src], -1)
        elif not self.has_part_B or (self.own_group not in sources
                                     and not (self.band and self.port_band and i in self.port_u)):
            return
        seen = [k for k, t in enumerate(targets)
                if own or (t in self.index_of and self.is_own[self.index_of[t]])
                or (self.port_band and i in self.port_u and t in self.band_keys)]
        if not seen:
            return
        if not self.has_part_A:
            self._row_terms_part_B(
                i, md, [(self.harmonics[k], targets[k], self.index_of.get(targets[k])) for k in seen], closing)
            return
        cross = {}
        for k in seen:
            a, t = self.harmonics[k], targets[k]
            self.seen_pairs.add((i, t))
            if t not in self.index_of or not (own or self.is_own[self.index_of[t]]):
                continue
            j = self.index_of[t]
            if own and self.is_own[j]:
                continue
            if self.is_own[j]:
                cross[j] = self.memoized(('rows_cross', n, a, self.geo[j].key),
                                         lambda t=t, j=j: self.rows_against(i, [(t, self.OmV[j])])[0])
            elif j in self.port_w and self.ports_reach(l, self.modes[j]['l']):
                X = self.rows_against(i, [(t, ar.mm(self.OmV[j], self.port_w[j]))])[0]
                ar.add_into(self.F, self.ix_rows[i][:, None], self.port_cols_w(j)[None], X)
                ar.add_into(self.F, self.port_cols_w(j)[:, None], self.ix_rows[i][None], ar.adjoint(X))
        if own and i in self.port_u:
            for src in [src for src in sources if self.ports_reach(l, src)]:
                X = ar.mm(closing[src], self.port_u[i])
                ar.add_into(self.F, self.ix_rows[i][:, None], self.port_cols_u(i)[None], X)
                ar.add_into(self.F, self.port_cols_u(i)[:, None], self.ix_rows[i][None], ar.adjoint(X))
        if cross:

            M = self.closing_inverse(i, self.own_group)
            L, epsilon = closing_factor(ar, M)
            with_ports = [j for j in cross if j in self.port_w and self.ports_reach(l, self.own_group)]
            port_products = [ar.mm(cross[j], self.port_w[j]) for j in with_ports]
            port_terms = ([(sum(port_products[1:], port_products[0]), self.port_cols_w(with_ports[0]))]
                          if with_ports else []) \
                + ([(ar.mm(M, self.port_u[i]), self.port_cols_u(i))]
                   if i in self.port_u and self.ports_reach(l, self.own_group) else [])
            port_terms = self.merge_columns(port_terms)
            self.subtract_square([ar.mm(L, cross[j]) for j in cross], list(cross),
                                 [ar.mm(L, ar.evaluate(-p[0])) for p in port_terms], [p[1] for p in port_terms],
                                 1 / (1 - Exact(epsilon)), set())

    def _row_terms_part_B(self, i, md, entries, closing):


        ar = self.ar
        l = md['l']
        own = self.is_own[i]
        self.seen_pairs.update((i, t) for (a, t, j) in entries)
        if own:
            chosen = [e for e in entries if e[2] is not None and e[2] in self.port_w
                      and not self.is_own[e[2]] and self.ports_reach(l, e[1][1])]
        else:
            chosen = [e for e in entries if e[2] is not None and self.is_own[e[2]]]
        for group in self.split_by_group(chosen, lambda e: e[2]).values():
            R = self.memoized(
                ('rows_block', md['n']) + tuple((a, self.geo[j].key) for (a, t, j) in group),
                lambda group=group: ar.cat(self.rows_against(i, [(t, self.OmV[j]) for (a, t, j) in group]), 1))
            seen_modes = [j for (a, t, j) in group]
            if own:
                self.add_sym(self.ix_rows[i], self.port_cols_w(seen_modes[0]),
                             self.ports_times(R, seen_modes, len(self.port_cols_w(seen_modes[0]))))
                continue
            M = self.closing_inverse(i, self.own_group)
            L1, epsilon = closing_factor_lazy(ar, M)
            Y = ar.mm(L1, R)
            with_ports = []
            if any(j in self.port_w for j in seen_modes) and self.ports_reach(l, self.own_group):
                with_ports.append((self.port_cols_of_block_w(self.own_group),
                                   self.ports_times(Y, seen_modes, len(self.port_cols_of_block_w(self.own_group))),
                                   -1))
            if i in self.port_u and self.ports_reach(l, self.own_group):
                with_ports.append((self.port_cols_of_block_u(self.group_of[i]),
                                   ar.mm(L1, ar.mm(M, self.port_u[i])), -1))
            self.pending_sources.setdefault(self.group_of[i], []).append((seen_modes, Y, with_ports, epsilon))
        closed = [closing[src] for src in closing if self.ports_reach(l, src)] if own and i in self.port_u else []
        if closed:
            self.add_sym(self.ix_rows[i], self.port_cols_u(i),
                         ar.mm(ar.evaluate(sum(closed[1:], closed[0])), self.port_u[i]))

    def _drive(self):



        self.pending_sources = {}
        last_row = {}
        for i, md in enumerate(self.modes):
            if md['has_rows']:
                for a in self.harmonics:
                    last_row[(md['n'] - a[0], md['l'] - a[1])] = i
        work = [(last_row.get((x['n'], x['l']), -1), f, x)
                for (f, items) in ((self.tail_terms, self.modes), (self.band_terms, self.band)) for x in items]
        for i in range(-1, self.n_modes):
            if i >= 0 and self.modes[i]['has_rows']:
                self.row_terms(i, self.geo[i], self.modes[i])
            if self.pending_sources and (
                    i == self.n_modes - 1
                    or sum(x[1].shape[0] for v in self.pending_sources.values() for x in v) * self.n_all
                    > (CLOSE_AT_NEW_GROUP if self.group_of[i + 1] != self.group_of[i] else CLOSE_WITHIN_GROUP)):
                source_groups = sorted(self.pending_sources)
                self.close_sources([x for b in source_groups for x in self.pending_sources.pop(b)])
            for when, f, x in work:
                if when == i:
                    f(x)
                    self.drop()
        require(not self.pending_sources, "every collected source term is eliminated")

    def assemble(self):

        if self.part == 'B':
            self._load_snapshot()
        self.check_group_layout()
        self._field_tables()
        self._prepare_modes()
        self._own_and_cross_potentials()
        self._cross_port_columns()
        self._xk_diagonal()
        self._row_tables()
        self._hold_columns()
        self._band_tables()
        self._drive()
        self.geo = None
        self.W_rows = self.W_rows_r = None
        self.S_mult_cat = self.LG_low_cat = None
        self.energy = None
        return self._finish_form()


class CellForm(_CellFormPart2, _CellFormPart3, _CellFormPart4, BandTerms, Closings, FormTail):








    def __init__(self, ar, box, m, modes, band, fields, opt, hold_cols=None, info=None, groups=None, ports=None):
        self.ar = ar
        self.box = box
        self.m = m
        self.modes = modes
        self.band = band
        self.fields = fields
        self.opt = opt
        self.hold_cols = hold_cols
        self.info = info
        self.groups = groups
        self.ports = ports
        q = self.q = opt['q']
        Q = self.Q = opt['Q']
        self.q1 = q + 1
        self.Q1 = Q + 1
        self.nS = self.Q1 * self.Q1
        self.nV = Q * Q
        self.harmonics = list(fields)
        deg = self.deg = fields[self.harmonics[0]]['W'].shape[-1] - 1

        self.mult_key = (product_rule(ar), box[0], box[1], box[3] - box[2], deg, Q)
        if self.mult_key not in MULT_CACHE:
            while len(MULT_CACHE) >= MULT_CACHE_SIZE:
                MULT_CACHE.pop(next(iter(MULT_CACHE)))
            MULT_CACHE[self.mult_key] = FieldMultiplier(ar, box, deg, Q)
        self.mult = MULT_CACHE[self.mult_key]
        self.own_row_freq = {}


        self.geo = [geometry(FLOATS if ar.is_ball else ar, box, mode['n'] * m, q, Q, opt.get('xi_volume', 0))
                    for mode in modes]
        self.index_of = {(mode['n'], mode['l']): i for i, mode in enumerate(modes)}
        self.n_modes = len(modes)
        self.r_low = 1. if box[0] == 0 else box[0]

        require(not groups or 'exact' not in groups, 'the groups are single blocks l (no exact group of several blocks)')
        self.group_of = [groups['group_of'](mode['l']) if groups else 0 for mode in modes]
        self.own_group = groups['own'] if groups else 0
        self.is_own = [group == self.own_group for group in self.group_of]
        self.n_ports = ports['n_ports'] if ports else 0
        if groups:
            present = set(self.group_of)
            for source in list(modes) + list(band):
                total = sum(Fraction(groups['share']((source['n'], source['l']), group)) for group in present)
                require(total <= 1 and (total == 1 or not self.n_ports or 'Lam_s' not in source
                                        or 'total_share' in groups),
                        'the shares of a source over the groups add up to at most 1, and to 1 for a band source with ports')

        self._offsets()
        self._ports_setup()
        self.F = ar.zeros(self.n_all, self.n_all)
        self.Fy = self._y_strips()
        self.Hyy = [None] * self.n_modes
        self.y_touch = [set() for _ in range(self.n_modes)]
        self.product_store = opt.get('memo')
        self.store_budget = opt.get('memo_budget', STORE_BUDGET_DEFAULT)
        self.part = opt.get('part') or ('B' if self.product_store is not None else 'AB')
        self.has_part_A = 'A' in self.part
        self.has_part_B = 'B' in self.part
        if self.product_store is not None:
            cell_header = (tuple(box), m, q, Q, bool(ar.is_ball), tuple(self.harmonics), deg)
            require(self.product_store.setdefault('cell', cell_header) == cell_header,
                    'stored products belong to the same cell and degrees')

    def _y_strips(self):

        return zero_strips(self.ar, [g.n_y if own else None for g, own in zip(self.geo, self.is_own)], self.n_all,
                           host_limit=self.opt.get('host_limit', 40e9))

    def dev_index(self, a):

        if isinstance(a, torch.Tensor) and a.is_cuda:
            return a
        return index_tensor(np.asarray(a))

    def as_cx(self, a):

        return to_device(torch.as_tensor(a)).to(torch.complex128)

    def real_data(self, a):

        return self.ar.data(torch.as_tensor(a, dtype=torch.float64))

    def _offsets(self):

        own = np.array(self.is_own, dtype=bool)
        n_xi = np.array([g.n_xi for g in self.geo], dtype=np.int64)
        n_x_mode = np.array([g.n_x for g in self.geo], dtype=np.int64)
        self.off_xi = np.r_[0, np.cumsum(n_xi * own)]
        self.off_x = self.off_xi[-1] + np.r_[0, np.cumsum(n_x_mode * own)]
        self.n_cols = (0 if self.hold_cols is None else 2 * self.hold_cols['k']) + self.n_ports
        self.n_x = self.off_x[-1] + self.n_cols
        self.n_rows = [g.rows['Gamma'].shape[0] if mode['has_rows'] else 0 for g, mode in zip(self.geo, self.modes)]
        self.off_rows = self.n_x + np.r_[0, np.cumsum(np.array(self.n_rows, dtype=np.int64) * own)]
        self.n_all = self.off_rows[-1]
        self.ix_x = [self.dev_index(np.r_[self.off_xi[i] + np.arange(g.n_xi), self.off_x[i] + np.arange(g.n_x)])
                     for i, g in enumerate(self.geo)]
        self.ix_rows = [self.dev_index(self.off_rows[i] + np.arange(self.n_rows[i])) for i in range(self.n_modes)]

    def _ports_setup(self):

        ports = self.ports
        self.ix_ports = self.dev_index(self.n_x - self.n_ports + np.arange(self.n_ports))
        if self.n_ports:
            w_entries = {i: (ports['w'][s], self.geo[i].n_y + self.geo[i].n_xi + self.geo[i].n_x)
                         for s, i in self.index_of.items() if s in ports['w']}
            u_entries = {i: (ports['u'][s], len(ports['u'][s])) for s, i in self.index_of.items() if s in ports['u']}
        else:
            w_entries, u_entries = {}, {}
        self.port_w = PaddedPortData(self.ar, w_entries)
        self.port_u = PaddedPortData(self.ar, u_entries)
        self.port_dp = ports.get('dp', 99) if self.n_ports else 0
        self.port_band = self.n_ports and ports.get('bp', 1)
        self.cross_port_work = {}
        self.port_images = {}

    def share(self, s, g=None):

        if not self.groups:
            return Exact(1)
        return Exact(self.groups['share'](s, self.own_group if g is None else g))

    def ports_reach(self, l1, l2):

        d = abs(l1 - l2)
        return d <= self.port_dp or (self.n_ports and d <= self.ports.get('dp3', 0)
                                     and max(abs(l1), abs(l2)) <= self.ports.get('lp3', -1))

    def port_cols_w(self, i):

        return self.dev_index(self.n_x - self.n_ports + self.ports['columns']['w', self.modes[i]['l']])

    def port_cols_u(self, i):

        return self.dev_index(self.n_x - self.n_ports + self.ports['columns']['u', self.modes[i]['l']])

    def port_cols_of_block_w(self, b):

        return np.asarray(self.ports['columns']['w', b])

    def port_cols_of_block_u(self, b):

        return np.asarray(self.ports['columns']['u', b])

    def memoized(self, key, make):

        if self.product_store is None:
            return make()
        if key in self.product_store:
            return self.product_store[key]
        return store_keep(self.product_store, key, make(), self.store_budget)

    def _part_A_signature(self, modes_A, l_base):

        shared_keys = ('n', 'lam_s', 'lam_v', 'beta_s', 'beta_v')
        weight_keys = ('e', 'e_omega', 'a_vK', 'a_om', 'a_s', 'a_v')

        def enters(x, own, k):
            if k in shared_keys:
                return True
            return own and (k in ('has_rows', 'k0_base') or ('k0_base' not in x and k in weight_keys))

        def entry(x):
            label = (x['n'], x['l'])
            own = self.is_own[self.index_of[label]]
            return (x['l'] - l_base, self.share(label).re) + tuple(sorted(
                (k, tuple(sorted(v.items())) if isinstance(v, dict) else v) for k, v in x.items() if enters(x, own, k)))

        band = tuple((b['n'], b['l'] - l_base, b['Lam_s'], b['Lam_v'], self.share((b['n'], b['l'])).re)
                     for b in self.band)
        degrees = tuple(sorted((k, v) for k, v in self.opt.items() if k in ('q', 'Q', 'theta_B', 'xi_volume')))
        return ('part_A', tuple(entry(x) for x in modes_A), band, degrees)

    def _load_snapshot(self):

        ar, opt, store = self.ar, self.opt, self.product_store
        own_modes = [i for i in range(self.n_modes) if self.is_own[i]]
        l_base = self.modes[own_modes[0]]['l']
        neighbours = {(self.modes[i]['n'] + e * a[0], self.modes[i]['l'] + e * a[1])
                      for i in own_modes for a in self.harmonics for e in (1, -1)}
        modes_A = [x for i, x in enumerate(self.modes) if self.is_own[i] or (x['n'], x['l']) in neighbours]
        signature = self._part_A_signature(modes_A, l_base)
        seen_before = signature in store
        band_A, groups_A = self.band, self.groups
        common = opt.get('common_part_A')
        if common:
            require(not self.n_cols, 'a common part A is used only for blocks without columns')
            modes_A, band_A, groups_A = common
            signature = ('part_A', 'common')
            if groups_A:
                same = [x['n'] for x in modes_A if x['l'] == groups_A['own']] == [self.modes[i]['n'] for i in own_modes]
            else:
                same = len(modes_A) == len(own_modes)
            require(same, 'the common part A has the own modes of this block')

        if signature not in store:
            part_A_keys = [key for key in store if isinstance(key, tuple) and key[0] == 'part_A']
            keep_last = 1 if len(own_modes) > 1 else 128
            for key in part_A_keys[:max(0, len(part_A_keys) + 1 - keep_last)]:
                store.pop(key)
            self.F = self.Fy = None
            part_A = CellForm(ar, self.box, self.m, modes_A, band_A, self.fields, dict(opt, part='A'),
                              groups=groups_A).assemble()
            store[signature] = park_snapshot(ar, part_A, int(self.n_x - self.n_cols),
                                             host_limit=opt.get('snapshot_host_limit', 8e9))
            del part_A
            self.F = ar.zeros(self.n_all, self.n_all)
            self.Fy = self._y_strips()
        if seen_before or store[signature][2]:
            for key in [key for key in store if isinstance(key, tuple) and key[0] in SINGLE_BLOCK_TAGS]:
                store.pop(key)
            store_close(store, ('other', 'gram', 'lg'), self.store_budget)

        form_strips, y_columns, _, touch_sets, shares = store[signature]
        n_plain = int(self.n_x - self.n_cols)
        n_cols, n_x = self.n_cols, self.n_x
        if self.info is not None:
            self.info.setdefault('shares', []).extend(shares)

        def components(X):
            if isinstance(X, list):
                return X
            return X.parts() if ar.is_ball else (X,)


        for a, b, end, strip_parts in form_strips:
            rows = slice(a, b) if a < n_plain else slice(a + n_cols, b + n_cols)
            for target, strip in zip(components(self.F), strip_parts):
                strip = strip.to('cuda', non_blocking=True)
                target[rows, :min(end, n_plain)] = strip[:, :n_plain]
                target[rows, n_x:max(end + n_cols, n_x)] = strip[:, n_plain:]
        for p, i in enumerate(own_modes):
            self.y_touch[i] = {(kind, own_modes[x]) for kind, x in touch_sets[p]}
            columns = y_columns[p][0]
            columns = columns + n_cols * (columns >= n_plain)
            for target, strip in zip(components(self.Fy[i]), y_columns[p][1]):
                target[:, columns] = strip.to('cuda', non_blocking=True)

    def check_group_layout(self):

        require(self.part == 'AB' or not self.groups
                or all(group == x['l'] for group, x in zip(self.group_of, self.modes)),
                'in the snapshot path every group is one block l')


def cell_form(ar, box, m, modes, band, fields, opt, hold_cols=None, info=None, groups=None, ports=None):

    return CellForm(ar, box, m, modes, band, fields, opt, hold_cols, info, groups, ports).assemble()
