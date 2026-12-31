import hashlib
from fractions import Fraction

import numpy as np
import torch

from nsorbit.arith.balls import Exact
from nsorbit.arith.checks import require
from nsorbit.arith.precision import working_precision
from nsorbit.cells.cell_geometry import EXACT_BITS, block, geometry
from nsorbit.cells.field_products import FLOATS, MULT_CACHE, FieldMultiplier, product_rule


def equality_key(M):

    return hashlib.sha256(M.cpu().numpy().tobytes()).hexdigest()[:16]


def closing_key(md, src, coeffs, groups, harmonics):

    n, l = md['n'], md['l']
    band = (tuple(groups['band_weight']((n - a[0], l - a[1]), l) for a in harmonics)
            if coeffs[3] else 0)
    weights = (tuple(md.get('closing_base', md)[w]
                     for w in ('e', 'e_omega', 'a_vK', 'A_om', 'A_s', 'A_v'))
               if coeffs[4] or coeffs[5] else 0)
    frequency = md.get('omega_ref', md['omega']) if coeffs[4] or coeffs[5] or coeffs[6] else 0
    return (n, src - l, coeffs, band, weights, frequency)


def _largest_line_sum(E):

    h = E.hi
    up = 1 + 2 ** -50
    magnitude = h.real.abs() + h.imag.abs() if h.is_complex() else h.abs()
    bound = (magnitude * up + E.rad) * up
    return torch.maximum(bound.sum(0).max(), bound.sum(1).max())


def closing_factor(ar, G):

    g = ar.mid(G)
    identity = torch.eye(len(g), dtype=g.dtype, device=g.device)
    L = torch.linalg.solve_triangular(torch.linalg.cholesky(g), identity, upper=False)
    if not ar.is_ball:
        return L, 0.
    L = ar.data(L)
    E = ar.evaluate(ar.mm(L, ar.mm(G, ar.adjoint(L)))
                    - ar.data(torch.eye(len(g), dtype=torch.float64, device='cuda')))
    eps = float(_largest_line_sum(E)) * (1 + 2 ** -30)
    require(eps < 1e-6, '|L G L^H - I| < 1e-6 for the closing factor')
    return L, eps


def closing_factor_lazy(ar, G):

    g = ar.mid(G)
    C = torch.linalg.cholesky_ex(g)[0]
    identity = torch.eye(len(g), dtype=torch.float64, device='cuda')
    L = torch.linalg.solve_triangular(C, identity.to(g.dtype), upper=False)
    if not ar.is_ball:
        return L, 0.
    L = ar.data(L)
    E = ar.evaluate(ar.mm(L, ar.mm(G, ar.adjoint(L))) - ar.data(identity))
    return L, _largest_line_sum(E) * (1 + 2 ** -30)


class BandTerms:




    def band_terms(self, b):
        ar = self.ar
        ev, view, mm, scale = ar.evaluate, ar.view, ar.mm, ar.scale
        s = (b['n'], b['l'])
        s0, s1 = s
        k = b['n'] * self.m
        velocity_free = b['Lam_v'] is None

        sources = []
        for a in self.harmonics:
            source_mode = (s0 - a[0], s1 - a[1])
            if source_mode in self.index_of:
                j = self.index_of[source_mode]
                if self.is_own[j] or (self.port_band and j in self.port_w):
                    sources.append((a, j))
        seers = [i for i in range(self.n_modes) if (i, s) in self.seen_pairs]
        Lam_s = Exact(self.r_low) * Exact(b['Lam_s'])
        require(not (s in self.hold_rhat and (not self.groups or self.groups['with_cols'])),
                'no band mode carries hold columns')
        nS, nj = self.nS, self.nj

        def curl_t(X, n):

            return view(mm(self.curl_T, view(X, lambda u: u.reshape(3, -1))),
                        lambda u: u.reshape(9 * n, -1))

        def j_star(Xv, n):


            x = [view(Xv, lambda u, c=c: u[c * n:(c + 1) * n]) for c in range(3)]
            f = Exact(Fraction(1, 1 - k * k))
            z = ar.zeros(*x[0].shape)
            ik = Exact(0, k)
            return ar.cat([z, ev(scale(-ik * f, x[0]) - scale(f, x[1])), z,
                           z, ev(scale(f, x[0]) - scale(ik * f, x[1])), z,
                           z, ev(scale(Exact(0, Fraction(1, k)), x[2])), z])

        def pieces(srcs=sources, rows=seers):

            self.drop()
            self.pending_need.append(lambda: self.need([(i, s) for i in rows], velocity_free))

            def shift_of(i):
                return (self.modes[i]['n'], s0, s1 - self.modes[i]['l'])

            def split(x, copies):
                return (view(x, lambda u: u[self.masked_rows(self.low_s_mask, copies)]),
                        view(x, lambda u: u[self.masked_rows(~self.low_s_mask, copies)]))

            geo, LG_low, LG_r, LG_v, S_mult = self.geo, self.LG_low, self.LG_r, self.LG_v, self.S_mult
            if velocity_free:
                Y = [self.memoized(('band_Y0', a, geo[j].key, k),
                                   lambda: ev(scale(.5, mm(LG_low[a], geo[j].V))
                                              - curl_t(mm(S_mult[a], geo[j].Omega), nS)
                                              + scale(.5, j_star(mm(LG_r[a], geo[j].S), nS))))
                     for (a, j) in srcs]
                X = [self.memoized(('band_X0',) + shift_of(i),
                                   lambda: split(ev(curl_t(self.row_W[i, s], nj)
                                                    + j_star(self.row_Or[i, s], nj)), 9))
                     for i in rows]
                return [(Y, [x[0] for x in X], [x[1] for x in X], Lam_s)]
            X = [self.memoized(('band_X1',) + shift_of(i),
                               lambda: split(curl_t(self.row_W[i, s], nj), 9))
                 for i in rows]
            X_velocity = [self.memoized(('band_X2',) + shift_of(i),
                                        lambda: split(self.row_O[i, s], 3))
                          for i in rows]
            Y_strain = [self.memoized(('band_Y1', a, geo[j].key),
                                      lambda: ev(scale(.5, mm(LG_low[a], geo[j].V))
                                                 - curl_t(mm(S_mult[a], geo[j].Omega), nS)))
                        for (a, j) in srcs]
            Y_velocity = [self.memoized(('band_Y2', a, geo[j].key),
                                        lambda: ev(scale(.5, mm(LG_v[a], geo[j].S))))
                          for (a, j) in srcs]
            return [(Y_strain, [x[0] for x in X], [x[1] for x in X], Lam_s),
                    (Y_velocity, [x[0] for x in X_velocity], [x[1] for x in X_velocity],
                     Exact(self.r_low) * Exact(b['Lam_v']))]

        lams = [Lam_s] if velocity_free else [Lam_s, Exact(self.r_low) * Exact(b['Lam_v'])]
        if not self.has_part_A:
            self._band_port_terms(b, s, sources, seers, pieces, lams)
            return

        def own(values, indices):
            return [x for (x, kk) in zip(values, indices) if self.is_own[kk]]

        theta_B = Exact(self.opt['theta_B'])
        for ip, (Y, X_low, X_tail, Lam) in enumerate(pieces()):
            src_ix = [j for (a, j) in sources]
            rest = own(X_low, seers)
            columns = [self.ix_rows[i] for i in own(seers, seers)]
            alpha = self.share(s)
            Z = ([(self.group_of[j], mm(self.drop_y(y, self.geo[j]), self.port_w[j]), 'w', j)
                  for (y, j) in zip(Y, src_ix) if self.port_band and j in self.port_w]
                 + [(self.group_of[i], mm(x, self.port_u[i]), 'u', i)
                    for (x, i) in zip(X_low, seers) if self.port_band and i in self.port_u])
            if alpha.zero():
                require(not (own(src_ix, src_ix) or rest), 'a band mode with share 0 has no own source')
                continue
            if Z:
                require('total_share' not in self.groups or self.groups['total_share'](s) == 1,
                        'the shares of a band source with ports add up to 1')
                merged = {}
                for (g2, z, kind, j) in Z:
                    key = (kind, abs(self.modes[j]['l']) if self.ports['real'] else self.modes[j]['l'])
                    coeff = alpha - int(g2 == self.own_group)
                    if self.info is not None:
                        self.info.setdefault('band_port_coefficients', {})[s, g2] = str(coeff.re)
                    z = scale(coeff, z)
                    merged[key] = (ev(merged[key][0] + z) if key in merged else ev(z),
                                   (self.port_cols_w if kind == 'w' else self.port_cols_u)(j))
                merged = self.merge_columns(list(merged.values()))
                rest += [z[0] for z in merged]
                columns += [z[1] for z in merged]
                if self.info is not None:
                    self.info.setdefault('column_sources', set()).add(s)
            if not (own(src_ix, src_ix) or rest):
                continue
            self.subtract_square(own(Y, src_ix), own(src_ix, src_ix), rest, columns, 1 / (Lam * alpha),
                                 {('t', i) for i in own(seers, seers)}, True)
            if own(seers, seers):
                self.leak(own(seers, seers), lambda X_tail=X_tail: ar.cat(own(X_tail, seers), 1),
                          1 / (Lam * alpha * (1 - theta_B)),
                          ck=('tail_band', s0, s1 - self.own_group, ip, velocity_free,
                              self.n_set(own(seers, seers))))

    def _band_port_terms(self, b, s, sources, seers, pieces, lams):

        ar = self.ar
        s0, s1 = s
        geo = self.geo
        alpha = self.share(s)

        def shift_of(i):
            return (self.modes[i]['n'] - s0, self.modes[i]['l'] - s1)

        if not (self.port_band and (any(j in self.port_w for (a, j) in sources)
                                    or any(i in self.port_u for i in seers))):
            return
        if alpha.zero():
            require(not (any(self.is_own[j] for (a, j) in sources) or any(self.is_own[i] for i in seers)),
                    'a band mode with share 0 has no own source')
            return

        by_src = self.split_by_group(sources, lambda x: x[1])
        by_row = self.split_by_group(seers, lambda x: x)
        parts = {}
        for g in sorted(set(by_src) | set(by_row)):
            src_g = by_src.get(g, [])
            rows_g = by_row.get(g, [])
            parts[g] = self.memoized(
                ('band_columns', s0, b['Lam_v'] is None,
                 tuple((geo[j].key, a) for (a, j) in src_g),
                 tuple((self.modes[i]['n'], shift_of(i)) for i in rows_g)),
                lambda: [ar.cat([ar.view(y, lambda u, n_y=geo[j].n_y: u[:, n_y:])
                                 for (y, (a, j)) in zip(p[0], src_g)] + p[1], 1)
                         for p in pieces(src_g, rows_g)])

        for ip, Lam in enumerate(lams):
            R, columns, Z = [], [], []
            f = -1 / (Lam * alpha)
            for g in parts:
                src_g = [j for (a, j) in by_src.get(g, [])]
                rows_g = by_row.get(g, [])
                n_src = sum(geo[j].n_xi + geo[j].n_x for j in src_g)
                coeff = alpha - int(g == self.own_group)
                if self.port_band and any(j in self.port_w for j in src_g):
                    w_columns = self.port_cols_of_block_w(g)
                    Z.append((w_columns,
                              ar.mm(ar.slice(parts[g][ip], slice(None), slice(0, n_src)),
                                    ar.cat([ar.view(self.port_w[j], lambda u, n_y=geo[j].n_y: u[n_y:])
                                            if j in self.port_w
                                            else ar.zeros(geo[j].n_xi + geo[j].n_x, len(w_columns))
                                            for j in src_g])),
                              coeff))
                if self.port_band and any(i in self.port_u for i in rows_g):
                    u_columns = self.port_cols_of_block_u(g)
                    Z.append((u_columns,
                              ar.mm(ar.slice(parts[g][ip], slice(None), slice(n_src, None)),
                                    ar.cat([self.port_u[i] if i in self.port_u
                                            else ar.zeros(self.n_rows[i], len(u_columns))
                                            for i in rows_g])),
                              coeff))
            if Z:
                require('total_share' not in self.groups or self.groups['total_share'](s) == 1,
                        'the shares of a band source with ports add up to 1')
                x, y = self.port_column_matrix(Z, Z[0][1].shape[0])
                R.append(x)
                columns.append(y)
                if self.info is not None:
                    self.info.setdefault('column_sources', set()).add(s)
            if not R:
                continue
            R = ar.cat(R, 1)
            columns = torch.cat(columns)
            ar.accumulate(self.F, columns, columns, ar.hm(R, R), f)
            if self.own_group in parts:
                self.add_sym(torch.cat([self.ix_x[j] for (a, j) in by_src.get(self.own_group, [])]
                                       + [self.ix_rows[i] for i in by_row.get(self.own_group, [])]),
                             columns, ar.hm(parts[self.own_group][ip], R), f)



CLOSING_WEIGHTS = ('e', 'e_omega', 'a_vK', 'A_om', 'A_s', 'A_v')

CROSS_PAIRS = ((1, 2), (2, 0), (0, 1))


class Closings:












    def _closing_store(self):

        if not hasattr(self, 'closing_data'):
            self.closing_data = (self.product_store.setdefault('closing_data', {})
                                 if self.product_store is not None else {})
        return self.closing_data

    def closing_inverse(self, i, src):

        ar, groups = self.ar, self.groups
        if 'closing' not in groups:
            upsilon = groups['upsilon'](self.group_of[i], src)
            Gamma = self.geo[i].rows['Gamma']
            if ar.is_ball:
                return ar.evaluate(ar.scale(1 / Exact(upsilon), Gamma))
            return Gamma / upsilon
        md = self.modes[i]

        mirror = (src, md['l']) < (0, 0)
        g_row = self.group_of[i]
        if mirror:
            reflected = dict(n=-md['n'], l=-md['l'], omega=-md['omega'])
            if 'omega_ref' in md:
                reflected['omega_ref'] = -md['omega_ref']
            md = dict(md, **reflected)
            g_row, src = -g_row, -src
        coeffs = (tuple(groups['closing'](g_row, src, md)) + (0., 0., 0., 0.))[:8]
        a, b, k0, c_band, c_y, c_f, c_detune, h_detune = coeffs
        key = closing_key(md, src, coeffs, groups, self.harmonics)
        stored = self.opt.get('closing_memo',
                              self.product_store.setdefault('closing_memo', {})
                              if self.product_store is not None else None)
        if 'closing_base' in md:
            md = dict(md, **{w: md['closing_base'][w] for w in CLOSING_WEIGHTS})
        y_key = ('Y', md['n']) + tuple(md[w] for w in CLOSING_WEIGHTS)
        value_key = (md['n'], md['l'], src)
        if stored and key in stored:
            if self.info is not None:
                self.info.setdefault('closing_values', {}).update({value_key: stored[key][1]})
            M = stored[key][0]
            return ar.data(M.conj().resolve_conj() if mirror else M)
        data = self._closing_store()
        require(not c_detune, 'no term graded by the detuning of the tests')
        M = self._closing_matrix(md, src, a, b, k0, c_band, c_y, c_f, key, y_key, data)
        if self.info is not None:
            self.info.setdefault('closing_values', {})[value_key] = equality_key(M)
        if stored is not None:
            stored[key] = (M, (self.info or {}).get('closing_values', {}).get(value_key))
        return ar.data(M.conj().resolve_conj() if mirror else M)

    def _closing_matrix(self, md, src, a, b, k0, c_band, c_y, c_f, key, y_key, data):

        g = geometry(FLOATS, self.box, md['n'] * self.m, self.q, self.Q, 0)
        phi = g.rows['phi']
        cz = torch.complex128
        tri = torch.linalg.solve_triangular
        if not hasattr(g, 'closing_basis'):
            with working_precision(EXACT_BITS):
                rho = block(g.R.I if g.axis else g.R.R, self.Q1, self.Q1)
                D_r = block(g.R.D, self.Q1, self.Q1)
                D_z = block(g.Z.D, self.Q1, self.Q1)
            Gm = g.rows['Gamma'].to(cz)

            Km = sum(x.mH @ g.on_r(rho, x)
                     for p in phi
                     for x in (g.on_r(D_r, p.to(cz)), g.on_z(D_z, p.to(cz))))
            Km = Km + (2 * md['n'] * self.m / (self.box[0] + self.box[1])) ** 2 * Gm
            Rc = torch.linalg.cholesky(Gm)
            Ri = torch.linalg.inv(Rc)
            K2 = Ri @ Km @ Ri.mH
            e, V = torch.linalg.eigh((K2 + K2.mH) / 2)
            g.closing_basis = (Gm, Km, Rc @ V, e ** 2,
                               torch.stack([x[self.ix_low_q].to(cz) for x in phi]))
        Gm, Km, RV, e2, phi_low = g.closing_basis

        M = (RV * (a + b * e2 / (e2 + k0 ** 4))) @ RV.mH
        if (c_band or c_y or c_f) and 'W' not in data:
            entry = (product_rule(FLOATS),) + self.mult_key[1:]
            MULT_CACHE.setdefault(entry, None)
            MULT_CACHE[entry] = MULT_CACHE[entry] or FieldMultiplier(FLOATS, self.box, self.deg, self.Q)
            field_W = torch.cat([self.as_cx(self.fields[harmonic]['W']).conj()
                                 for harmonic in self.harmonics])
            data['W'] = MULT_CACHE[entry](field_W, self.q1, self.jr, self.jz).reshape(
                len(self.harmonics), 3, self.nj, self.q1 * self.q1)
        if c_band:
            band_key = ('B', md['n']) + key[3]
            if band_key not in data:
                live = [(pos, weight) for pos, weight in enumerate(key[3]) if weight]
                if live:
                    W = data['W'][[pos for pos, weight in live]] * self.as_cx(
                        [(2 / (self.r_low * weight)) ** .5 for pos, weight in live])[:, None, None, None]

                    Zc = torch.cat([W[:, u] @ phi_low[v] - W[:, v] @ phi_low[u]
                                    for u, v in CROSS_PAIRS]).flatten(0, 1)
                    data[band_key] = Zc.mH @ Zc
                else:
                    data[band_key] = 0
            M = M + c_band * data[band_key]
        if c_y or c_f:
            if y_key not in data:
                data[y_key] = self._band_caps(md, g, phi_low, tri, cz)
            S_by_dl, Z0, ZV = data[y_key]
            z = Z0 - 1j * float(md.get('omega_ref', md['omega'])) * ZV
            M = M + c_y * (S_by_dl.get(0, 0) + z.mH @ z) + c_f * S_by_dl.get(md['l'] - src, 0)

        diagonal_part = M.diagonal().real
        M = torch.tril(M, -1)
        return (M + M.mH + torch.diag(diagonal_part)).resolve_conj().contiguous()

    def _band_caps(self, md, g, phi_low, tri, cz):

        ny = g.n_y
        H = ((float(md['e']) * g.E + float(md['e_omega']) * g.E_omega
              - float(md['a_vK']) * g.top)[:ny, :ny]
             - float(md['A_om']) * g.yy_Om - float(md['A_s']) * g.yy_S - float(md['A_v']) * g.yy_V)
        dh = torch.rsqrt(H.diagonal().real.abs())
        Lh, bad = torch.linalg.cholesky_ex((H * dh[:, None] * dh[None]).to(cz))
        require(not bad and bool((Lh.diagonal().real > 0).all()),
                'H is positive definite (caps of the closing)')
        Oy = (g.Omega[:, :ny].to(cz) * dh[None]).reshape(3, self.nS, ny)
        Wl = self._closing_store()['W'][:, :, self.masked_rows(self.low_s_mask, 1)]
        x = torch.stack([Wl[:, u] @ phi_low[v] - Wl[:, v] @ phi_low[u] for u, v in CROSS_PAIRS], 1)
        B = sum(x[:, u].mH @ Oy[u] for u in range(3))
        nt = B.shape[1]
        Z = tri(Lh, B.mH.permute(1, 0, 2).reshape(ny, -1), upper=False).reshape(
            ny, len(self.harmonics), nt)
        S_by_dl = {}
        for dl in {harmonic[1] for harmonic in self.harmonics}:
            z = Z[:, [pos for pos, harmonic in enumerate(self.harmonics)
                      if harmonic[1] == dl and harmonic != (0, 0)]].reshape(-1, nt)
            S_by_dl[dl] = z.mH @ z

        def solve(X):
            return tri(Lh, (X[:, :ny].to(cz) * dh[None]).mH, upper=False)

        Z0 = solve(g.rows['y0'] + self.box[2] * g.rows['yZ']) + (
            Z[:, self.harmonics.index((0, 0))] if (0, 0) in self.harmonics else 0)
        return (S_by_dl, Z0, solve(g.rows['yV']))

    def close_sources(self, entries):






        ar, geo = self.ar, self.geo
        strip = 4096 if self.n_all < 25000 else 2048
        own = [j for j in range(self.n_modes) if self.is_own[j]]
        y_starts = [0]
        for j in own:
            y_starts.append(y_starts[-1] + geo[j].n_y)
        y_off = dict(zip(own, y_starts))
        n_skel = int(self.off_x[-1])
        port_cols = np.unique(np.concatenate(
            [np.zeros(0, dtype=np.int64)] + [k for entry in entries for (k, X, factor) in entry[2]]))
        n_r = sum(entry[1].shape[0] for entry in entries)
        C = ar.zeros(n_r, n_skel + len(port_cols))
        Y = ar.zeros(n_r, sum(geo[j].n_y for j in own))

        def parts(X):
            return X.parts() if ar.is_ball else (X,)

        everything = slice(None)
        row = 0
        W = torch.zeros((n_r, len(own)), dtype=torch.float64, device='cuda')
        for srcs, Ys, port_terms, eps in entries:
            r = slice(row, row + Ys.shape[0])
            row += Ys.shape[0]
            cu = [0]
            for j in srcs:
                cu.append(cu[-1] + geo[j].n_y + geo[j].n_xi + geo[j].n_x)
            sy = self.dev_index(np.concatenate(
                [cu[p] + np.arange(geo[j].n_y) for p, j in enumerate(srcs)]))
            sx = self.dev_index(np.concatenate(
                [np.arange(cu[p] + geo[j].n_y, cu[p + 1]) for p, j in enumerate(srcs)]))
            ty = self.dev_index(np.concatenate([y_off[j] + np.arange(geo[j].n_y) for j in srcs]))
            tx = torch.cat([self.ix_x[j] for j in srcs])
            require(len(set(srcs)) == len(srcs), 'each source mode once in a row of the closing')
            for c_part, y_part, source_part in zip(parts(C), parts(Y), parts(Ys)):
                c_part[r, tx] = source_part[:, sx]
                y_part[r, ty] = source_part[:, sy]
            for k, X, factor in port_terms:
                ar.accumulate(ar.slice(C, r, everything), None,
                              self.dev_index(n_skel + np.searchsorted(port_cols, k)), X, factor)

            norms = torch.zeros(len(own), dtype=torch.float64, device='cuda').index_add_(
                0, self.dev_index(np.concatenate([np.full(geo[j].n_y, own.index(j)) for j in srcs])),
                (ar.mid(Ys)[:, sy].abs() ** 2).sum(0)).sqrt()
            jj = self.dev_index([own.index(j) for j in srcs])
            W[r, jj] = 1 / (norms[jj] / norms.sum().clamp(min=1e-300) * (1 - 2 ** -20) + 2 ** -40)
            for j in srcs:
                self.y_touch[j] |= {('x', x) for x in srcs}
        eps = float(torch.stack([entry[3] for entry in entries]).max()) if ar.is_ball else 0.


        shapes = [(entry[0], entry[1].shape[0]) for entry in entries]
        entries.clear()
        Ys = port_terms = source_part = X = None
        require(0 <= eps < 1e-6 and len(own) < 1024
                and bool((torch.where(W > 0, 1 / W, 0.).sum(1) <= 1 - 2 ** -30).all())
                and bool(torch.isfinite(W).all()),
                'closing factors within 1e-6 and the shares 1/g_ij add up to at most 1 - 2^-30')
        f = 1 / (1 - Exact(eps))
        columns = self.dev_index(np.concatenate(
            [np.arange(n_skel), int(self.n_x - self.n_ports) + port_cols]))

        for a in range(0, len(columns), strip):
            b = a if ar.is_ball else 0
            ar.accumulate(self.F, columns[b:], columns[a:a + strip],
                          ar.hm(ar.slice(C, everything, slice(b, None)),
                                ar.slice(C, everything, slice(a, a + strip))), -f)
        per = strip // 340
        row_starts = [0]
        for srcs, n_rows in shapes:
            row_starts.append(row_starts[-1] + n_rows)
        YC = None
        for p, j in enumerate(own):
            if p % per == 0:
                y_start = y_off[j]
                YC = None
                width = sum(geo[x].n_y for x in own[p:p + per])
                YC = ar.hm(ar.slice(Y, everything, slice(y_start, y_start + width)), C)
            r = slice(y_off[j], y_off[j] + geo[j].n_y)

            ar.accumulate(self.Fy[j], None, columns,
                          ar.slice(YC, slice(y_off[j] - y_start, y_off[j] - y_start + geo[j].n_y),
                                   everything), -f)
            rows = self.dev_index(np.concatenate(
                [np.zeros(0, dtype=np.int64)]
                + [start + np.arange(n_rows)
                   for start, (srcs, n_rows) in zip(row_starts, shapes) if j in srcs]))
            if len(rows):

                y = ar.view(Y, lambda u: u[rows, r])
                self.Hyy[j] = ar.evaluate(self.Hyy[j] - ar.scale(
                    f, ar.hm(y, ar.evaluate(y * ar.data(W[rows, p][:, None].contiguous())))))

    def ports_times(self, A, srcs, n_cols):

        ar = self.ar
        offset = 0
        product = None
        step = max(1, int(4e7 / 540 / n_cols))
        for a in range(0, len(srcs), step):
            part = srcs[a:a + step]
            k = sum(self.OmV[j].shape[1] for j in part)
            x = ar.mm(ar.slice(A, slice(None), slice(offset, offset + k)),
                      ar.cat([self.port_w[j] if j in self.port_w else ar.zeros(self.OmV[j].shape[1], n_cols)
                              for j in part]))
            product = x if product is None else ar.evaluate(product + x)
            offset += k
        return product
