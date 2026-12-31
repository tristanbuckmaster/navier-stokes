







import collections
import concurrent.futures
import dataclasses
import gc
import math
import multiprocessing
import os
import threading
import time
from fractions import Fraction

import numpy as np
import torch

from nsorbit.arith import backends, balls, float_checks, front, residue_product
from nsorbit.cells import cell_geometry, elimination, field_products
from nsorbit.cells.band_closing import closing_key
from nsorbit.cells.block_zero import RealBlockZero, congruence_pair
from nsorbit.cells.cell_form import cell_form, equality_keys_of_matrices
from nsorbit.cells.columns import HOLD_PARTS, add_columns, column_data, port_matrices
from nsorbit.cells.elimination import batch_from_ball, hermitian_ball
from nsorbit.cells.leaf_data import CellBlock, short_tag
from nsorbit.cells.skeleton import block_numbering
from nsorbit.data import CheckFailed, require

MIN_KEYS = ('lam_s', 'lam_v', 'beta_s', 'beta_v', 'Lam_s', 'Lam_v')
NOT_IN_CLASS = ('omega', 'omega_ref', 'k0_base', 'closing_base')
FAILURES = (CheckFailed, residue_product.ArithmeticFault)
NOT_DEFINITE = 'positive definite'
STORE_AS_FORM = 1500
POOL_SLOTS = 3
POOL_BYTES = 2 ** 28
PIN_LIMIT = 10e9


def mirror(i):

    if isinstance(i, tuple) and i and isinstance(i[0], int):
        return (-i[0],) + i[1:]
    return i


def on_card(a):
    return torch.as_tensor(np.asarray(a, dtype=np.float64), device='cuda')


class PinnedPool:



    def __init__(self):
        self.lock = threading.Lock()
        self.free = []
        self.made = 0

    def take(self):

        with self.lock:
            if self.free:
                return self.free.pop()
            if self.made >= POOL_SLOTS:
                return None
            self.made += 1
        return torch.empty(POOL_BYTES, dtype=torch.uint8, pin_memory=True)

    def give_back(self, buffers):
        with self.lock:
            self.free.extend(buffers)


POOL = PinnedPool()


def to_host(side, *ts, pool=None):




    side.wait_stream(torch.cuda.current_stream())
    host, taken = [], []
    with torch.cuda.stream(side):
        for t in ts:
            n = t.numel() * t.element_size()
            b = pool.take() if pool is not None and t.is_contiguous() and n <= POOL_BYTES else None
            if b is None:
                host.append(t.to('cpu', non_blocking=True))
            else:
                taken.append(b)
                host.append(b[:n].view(t.dtype).view(t.shape).copy_(t, non_blocking=True))
        done = torch.cuda.Event()
        done.record()
    for t in ts:
        t.record_stream(side)
    return host, done, taken


def class_key(d, L):

    n_modes = len(d['modes'])
    shape = []
    for p, x in enumerate(d['modes'] + d['band']):
        if p < n_modes and x['l'] == L:
            shape.append(tuple(sorted((k, v - L if k == 'l' else v) for k, v in x.items() if k not in NOT_IN_CLASS)))
        else:
            shape.append((x['n'], x['l'] - L, x.get('Lam_v', 0) is None))
    g = d['groups']
    closings = None
    if g is not None:
        sees = [g['share']((x['n'], x['l']), L) > 0 for x in d['modes'] + d['band']]
        keys = []
        harmonics = list(d['fields'])
        for x in d['modes']:
            if x['l'] not in d['blocks']:
                continue
            for b in ([b for b in d['blocks'] if b != L] if x['l'] == L else [L]):
                coefficients = (tuple(g['closing'](x['l'], b, x)) + (0., 0., 0., 0.))[:8]
                keys.append(closing_key(x, b, coefficients, g, harmonics))
        closings = (sees, keys)
    with_columns = L if d['hold'] or d['ports'] else None
    return repr((shape, closings, d['opt'], [b - L for b in d['blocks']], with_columns))


def merged(D, blocks):

    L0 = blocks[0]
    d = dict(D[L0])
    if len(blocks) == 1:
        return d
    for kind in ('modes', 'band'):
        entries = []
        for i, x in enumerate(D[L0][kind]):
            if kind == 'modes' and x['l'] == L0:
                entries.append(x)
                continue
            least = {k: min(D[l][kind][i][k] for l in blocks) for k in MIN_KEYS if x.get(k) is not None}
            entries.append(dict(x, **least))
        d[kind] = entries
    if d['groups']:
        def share(s, g):
            return min(D[l]['groups']['share']((s[0], s[1] - L0 + l), g - L0 + l) for l in blocks)
        d['groups'] = dict(d['groups'], share=share)
    return d


def common_part(D, blocks):


    L0 = blocks[0]
    sources, shares = {}, {}
    for l in blocks:
        g = D[l]['groups']
        for kind in ('modes', 'band'):
            for x in D[l][kind]:
                rel = x['l'] - l
                y = sources.setdefault((kind, rel, x['n']), dict(x, l=rel + L0, omega=0))
                require((y.get('Lam_v', 0) is None) == (x.get('Lam_v', 0) is None) and y.get('k0_base') == x.get('k0_base'),
                        'the sources of the common part have one kind and one K_0')
                for a in MIN_KEYS:
                    if x.get(a) is not None:
                        y[a] = min(y[a], x[a])
                if g:
                    v = g['share']((x['n'], x['l']), l)
                    s = (x['n'], rel + L0)
                    old = shares.get(s)
                    shares[s] = min(old or v, v or old or v)
    as_mode = {k[1:] for k in sources if k[0] == 'modes'}
    as_band = {k[1:] for k in sources if k[0] == 'band'}
    require(not (as_mode & as_band), 'a source is a mode or a band mode, not both')
    order = sorted(sources, key=lambda k: (k[1] != 0, k[1], k[2]))
    modes = [sources[k] for k in order if k[0] == 'modes']
    band = [sources[k] for k in order if k[0] == 'band']
    g0 = D[L0]['groups']
    groups = g0 and dict(g0, share=lambda s, b: shares[s] if b == L0 else Fraction(0))
    used = {(rel, n): tuple(v.get(a) for a in MIN_KEYS) + (str(shares.get((n, rel + L0), 1)),)
            for (_, rel, n), v in sources.items()}
    return modes, band, groups, used


def memory_need(S, c, memory):

    cell = S.cells['cells'][c]
    nh, J = cell.get('nh', 30), cell['J']
    ported = bool(S.columns and cell['DL'] and cell.get('xc', True))
    per_entry = 9e-8 if cell['coupled'] else 6e-8
    return (3 + (3 + .4 * J) * ported + min(memory['memo'], 2 + .15 * nh) + .1 * nh + .7 * J
            + per_entry * (372 * (2 * J + 1)) ** 2)


def whole_card(S, c, memory):

    return memory_need(S, c, memory) > memory['card'] / 2 and S.cells['cells'][c].get('nh', 30) >= 100


def card_booking(S, c, memory):

    g = memory_need(S, c, memory)
    return max(g, memory['card']) if whole_card(S, c, memory) else g


def memo_budget(S, c, blocks, memory):

    cell = S.cells['cells'][c]
    nh, J = cell.get('nh', 30), cell['J']
    base = min(memory['memo'], 2 + .15 * nh)
    if not whole_card(S, c, memory):
        return base
    ports = column_data(S, c, min(blocks), True)[1] if S.columns else None
    n_c = 100 + (len(ports['ids']) if ports else 0)
    n = 2 * J + 1
    N = 372 * n + n_c
    square = 40e-9 * N ** 2
    strip = 40e-9 * 250 * n * N
    if square + strip >= memory['host']:
        strip = 0
    rest = square + strip + 16e-6 * n * n_c + .33 * n + .02 * nh + 9
    return max(base, min(24, 2 + .15 * nh, memory['card'] - 9 - rest))


class CellLeaves:


    def __init__(self, S, zero, c, maps, fields):
        self.S, self.zero, self.c, self.maps, self.fields = S, zero, c, maps, fields
        cell = S.cells['cells'][c]
        self.box, self.J, self.coupled = cell['box'], cell['J'], cell['coupled']
        self.js = list(range(-self.J, self.J + 1))
        self.host_limit = self.snapshot_host_limit = None

    def data(self, l):

        S, js = self.S, self.js
        cb = CellBlock(S, self.c, l, self.fields)
        try:
            Q = cb.degree()
            cb.start_degree(Q, S.lowering_memo)
            band = cb.band_of(js)
            modes = [cb.mode(n, k) for k in cb.blocks for n in js] + [cb.mode(*x) for x in cb.extra_modes]
            return dict(hold=cb.hold_columns(js), ports=cb.ports, modes=modes, band=band, fields=self.fields,
                        opt=dict(q=S.q, Q=Q, theta_B=S.opt.theta_B), groups=cb.groups, blocks=cb.blocks, tag=cb.tag(),
                        free_data=cb.free_data_table({(x['n'], x['l']) for x in band}, {}))
        except FAILURES as e:
            return str(e)

    def _maps_on(self, l):
        T, B = self.maps[l]
        return [T[abs(j)] for j in self.js], [B[abs(j)] for j in self.js]

    def run(self, blocks, xi_volume, memo_bytes, emit=None):




        S, c, J, coupled, js = self.S, self.c, self.J, self.coupled, self.js
        R, out, D, classes = {}, {}, {}, {}
        for l in blocks:
            if l == 0:
                continue
            D[l] = self.data(l)
            if isinstance(D[l], str):
                R[l] = (None, D[l])
            else:
                classes.setdefault(class_key(D[l], l), []).append(l)

        cell_geometry.CACHE_SIZE[True] = cell_geometry.CACHE_SIZE[False] = J + 2
        products = field_products.MULT_CACHE
        while len(products) > 2:
            products.pop(next(iter(products)))
        ar = backends.BallBackend(smw=S.engine['smw'])
        side = torch.cuda.Stream()
        shared = {} if len(blocks) > 1 else None
        closing_memo = {}
        limits = dict(memo_budget=memo_bytes, host_limit=self.host_limit, snapshot_host_limit=self.snapshot_host_limit)

        def reset_after_fault(e):

            word_set = residue_product.clear_faults()
            hit = isinstance(e, residue_product.ArithmeticFault) or word_set
            if hit:
                closing_memo.clear()
                cell_geometry.CACHE_GEOM.clear()
                products.clear()
                if shared is not None:
                    shared.clear()
            return hit

        def fail(members, e):
            for b in members:
                if b not in R:
                    R[b] = (None, str(e))

        if 0 in blocks:
            try:
                zero_pairs, rec = self.zero.cell(c, self.fields, shared if shared is not None else {}, limits)
                out[0] = ([(h, lo, None) for h, lo in zero_pairs], [])
                R[0] = (rec['Q'], rec['tag'], rec)
            except FAILURES as e:
                R[0] = (None, str(e))
                reset_after_fault(residue_product.ArithmeticFault('block 0'))
            gc.collect()
            if J >= 20:
                torch.cuda.empty_cache()

        plain = [l for members in classes.values() for l in members if not (D[l]['hold'] or D[l]['ports'])]
        A = None
        if (len(classes) > 1 and len(plain) > 1 and S.opt.common_part
                and len({D[l]['opt']['Q'] for l in plain}) == 1):
            A = common_part(D, plain)

        def omegas(l):
            return [x['omega'] for x in D[l]['modes'] if x['l'] == l]

        for members in sorted(classes.values(), key=lambda m: m[0] in plain):
            L0 = members[0]
            d = merged(D, members)
            a = A if L0 in plain else None
            info = {}
            hold = d['hold']
            hold_modes = [i for i, j in enumerate(js) if any((j, L0) in hold[p] for p in HOLD_PARTS)] if hold else []
            kh = 2 * hold['k'] if hold else 0
            single = coupled and len(members) == 1 and bool(hold or d['ports'])
            opt = dict(d['opt'], xi_volume=xi_volume,
                       frequency_form=None if single else 'coupled' if coupled else 'uncoupled',
                       closing_memo=closing_memo, memo=shared, **limits, common_part_A=a and a[:3],
                       hold_owner=hold_modes[0] if hold_modes else 0)
            try:
                Z = cell_form(ar, self.box, S.m, [x if single else dict(x, omega=0) for x in d['modes']], d['band'],
                              d['fields'], opt, hold_cols=hold,
                              ports=port_matrices(S, d['ports'], 0, 'cuda') if d['ports'] else None,
                              groups=d['groups'], info=info)
                equality_keys_of_matrices(info)
            except FAILURES as e:
                fail(members, e)
                reset_after_fault(e)
                continue
            torch.cuda.synchronize()

            def summary(l):
                shift = l - L0
                g = d['groups']
                used = {(x['n'], x['l'] + shift): tuple(x.get(k) for k in MIN_KEYS)
                        + (str(g['share']((x['n'], x['l']), L0)) if g else '1',) for x in d['modes'] + d['band']}
                free = dict(D[l]['free_data'], wa=info.get('shares'), bpc=info.get('band_port_coefficients') or {},
                            column_sources=sorted(info.get('column_sources') or []), xq=xi_volume, cls=list(members),
                            common=a and (plain, a[3]), used=used)
                M = {(n, p + shift, q + shift): v for (n, p, q), v in info.get('closing_values', {}).items()}
                K0 = {(n, p + shift): v for (n, p), v in info.get('K0_values', {}).items()}
                return d['opt']['Q'], D[l]['tag'], dict(M=M, K0=K0, free_data=free, base=L0)

            if coupled:
                for l in members:
                    if J >= 22:
                        torch.cuda.empty_cache()
                    try:
                        if single:
                            (h, lo), k = Z[0], Z[1]['n_xi']
                            nc = int(Z[1]['n_x'] - int(Z[1]['off_x'][-1]))
                            Z = None
                        else:
                            (h, lo), k, nc = Z.block(omegas(l)), Z.n_xi, Z.n_cols
                        Ts, Bs = self._maps_on(l)
                        if nc > 0:
                            Ts.append(np.eye(nc))
                            Bs.append(None)

                        w2 = field_products.column_weights(h.diagonal()[k:], len(h) - k - nc, len(h) - k) if nc else None
                        report = front.eliminate_front(h, lo, k, n_add=0, margin=3, margin1=1, weights2=w2)
                        require(report.n_raised == 0, 'the interior of the leaf is positive definite')
                        h, lo = congruence_pair(h[k:, k:], lo[k:, k:], Ts, Bs, n_cols=nc)
                        residue_product.raise_if_fault()
                    except FAILURES as e:
                        R[l] = (None, str(e))
                        if reset_after_fault(e):
                            fail(members, e)
                            break
                        continue
                    if emit is None:
                        (h, lo), done, _ = to_host(side, h, lo)
                        out[l] = ([(h, lo, None)], [done])
                    else:
                        (h, lo), done, taken = to_host(side, h, lo, pool=POOL)
                        emit(l, [(h, lo, None)], [done], taken)
                    R[l] = summary(l)
            else:
                try:
                    O = Z.blocks([omegas(l) for l in members])
                except FAILURES as e:
                    fail(members, e)
                    reset_after_fault(e)
                    continue
                n_cols = Z.n_cols
                pairs = {}
                for i_n in range(len(js)):

                    batches = {}
                    for i, l in enumerate(members):
                        batches.setdefault((id(O[i, i_n][0]), id(self.maps[l][0])), []).append(i)
                    for batch in batches.values():
                        Ts, Bs = self._maps_on(members[batch[0]])
                        rows = torch.tensor([O[i, i_n][1] for i in batch], device='cuda')
                        X = ar.view(O[batch[0], i_n][0], lambda t: t[rows])
                        T, Tb = Ts[i_n], Bs[i_n]
                        if n_cols:
                            kept = np.arange(0 if i_n in hold_modes else kh, n_cols)
                            a_, b_ = T.shape
                            x = np.zeros((3, a_ + n_cols, b_ + len(kept)))
                            x[:, :a_, :b_] = [T, 0 * T, 0 * T] if Tb is None else Tb
                            x[0, a_ + kept, b_ + np.arange(len(kept))] = 1
                            T, Tb = x[0], (None if Tb is None else x)
                            if i_n not in hold_modes:
                                low = torch.tril(ar.mid(X))
                                require(bool((low[:, a_:a_ + kh, :] == 0).all() and (low[:, :, a_:a_ + kh] == 0).all()),
                                        'hold columns vanish on the modes without holds')
                        T = on_card(T)
                        if Tb is None:
                            p = T.argmax(0)
                            require(bool((T.sum(0) == 1).all() and ((T == 0) | (T == 1)).all()),
                                    'a map without balls is a selection')
                            X = ar.view(hermitian_ball(ar, X), lambda t: t[:, p[:, None], p[None]])
                        else:

                            Tb = ar.as_complex(balls.Ball.leaf(*on_card(Tb))).view(
                                lambda t: t[None].expand(len(batch), -1, -1))
                            X = balls.short_product_batch(Tb, balls.short_product_batch(hermitian_ball(ar, X), Tb), True)
                        (h, lo), done, _ = to_host(side, *batch_from_ball(X, len(kept) if n_cols else 0)[:2])
                        for z, i in enumerate(batch):
                            pairs[i, i_n] = (h, lo, z), done
                residue_product.raise_if_fault()
                for i, l in enumerate(members):
                    parts, ready = zip(*(pairs[i, i_n] for i_n in range(len(js))))
                    out[l] = (list(parts), list(ready))
                    R[l] = summary(l)
            Z = O = None
            gc.collect()
        return R, out


def task(S, zero, c, maps, fields, memory, emit=None):


    blocks = sorted(maps)
    memo_bytes = memo_budget(S, c, blocks, memory) * 1e9
    leaves = CellLeaves(S, zero, c, maps, fields)
    leaves.host_limit, leaves.snapshot_host_limit = memory['host'] * 1e9, memory['snapshot'] * 1e9
    R, out = leaves.run(blocks, 0, memo_bytes, emit)
    xq = 0
    while True:
        retries = S.opt.volume_retries
        bad = [l for l in blocks if l != 0 and R[l][0] is None and NOT_DEFINITE in R[l][1]] if retries else []
        xq += 1
        if not bad or xq > min(retries, S.Q_of[c] - S.q - 2):
            return R, out
        R2, out2 = leaves.run(bad, xq, memo_bytes, emit)
        R.update(R2)
        out.update(out2)




FORM_KEYS = ('c', 'w0', 'theta', 'Q', 'oversampling', 'l_star', 'eta_floor', 'eta_gain', 'eta_margin',
             'upsilon_gain', 'upsilon_strain', 'shares', 'shares_low', 'l_shares_low', 'theta_B', 'beta_max',
             'beta_gain', 'beta_add', 'lowering_reach', 'runs', 'closing_base_from')
TASK_COST = 60


def _leaf_file(c):

    return '_'.join(str(x) for x in c) + '.npz'


def _leaf_name(l, c):
    return '_'.join(str(x) for x in (l,) + tuple(c))


def _cost(S, c, blocks):

    K = S.cells['cells'][c]
    J, h = K['J'], K.get('nh', 30)
    n = 2 * J + 1
    ported = bool(S.columns and K['DL'] and K.get('xc', True))
    per_block = .2 + .0012 * n * n * K['coupled'] + .01 * n + ported * (1.5 + .001 * h * n + .003 * n * n)
    return 1.5 + .15 * J + .004 * h * n + len(blocks) * per_block


def task_list(S, cells, blocks, active, maps_of_block):

    shapes = {}
    for c in cells:
        b = S.cells['cells'][c]['box']
        shapes.setdefault((b[0], b[1], b[3] - b[2]), []).append(c)
    cost = {c: _cost(S, c, blocks) for c in cells}
    cell_groups = []
    for group in shapes.values():
        a = []
        for c in sorted(group, key=cost.__getitem__, reverse=True):
            a.append(c)
            if sum(cost[x] for x in a) > TASK_COST:
                cell_groups.append(a)
                a = []
        if a:
            cell_groups.append(a)
    cell_groups.sort(key=lambda t: sum(cost[x] for x in t), reverse=True)
    cell_groups = [[(c, {l: maps_of_block[l](c) for l in blocks if c in active[l]}) for c in t] for t in cell_groups]
    if S.opt.split_large is None:
        return cell_groups
    J0, cuts = S.opt.split_large
    edges = [-1] + list(cuts) + [10 ** 6]

    def large(c):
        K = S.cells['cells'][c]
        return K['J'] >= J0 and K['coupled'] and K['DL'] and K.get('xc', True)

    out = []
    for t in cell_groups:
        for c, per_block in t:
            if large(c):
                for a, b in zip(edges[:-1], edges[1:]):
                    part = {l: v for l, v in per_block.items() if a <= l < b}
                    if part:
                        out.append([(c, part)])
    for t in cell_groups:
        rest = [x for x in t if not large(x[0])]
        if rest:
            out.append(rest)
    return out


class BlockRange:


    def __init__(self, S, blocks):
        blocks = list(blocks)
        require(len(blocks) > 0 and blocks[0] >= 0 and blocks == list(range(blocks[0], blocks[0] + len(blocks))),
                'a range of consecutive blocks')
        self.S, self.blocks = S, blocks
        cells = S.cells['cells']
        self.active = {l: frozenset(c for c in cells if S.last_block(c) >= l) for l in blocks}
        self.numbering = {}
        for l in blocks:
            if self.active[l] not in self.numbering:
                self.numbering[self.active[l]] = block_numbering(S, l)
        if S.columns:
            S.column_index.prefetch(sorted(set().union(*self.active.values())))
        self.zero = RealBlockZero(S) if 0 in blocks else None
        if self.zero is not None:
            zero_maps, theirs = self.zero.maps[0], self.of(0)[1]
            require(all(len(zero_maps[c]) == len(theirs[c]) and all(np.array_equal(x, y) for x, y in zip(zero_maps[c], theirs[c]))
                        for c in cells), 'block 0 has the numbering of its range')

    def of(self, l):
        return self.numbering[self.active[l]]

    def maps(self, l):

        numbering = self.of(l)
        return lambda c: (numbering[1][c], numbering[2][c])

    def index(self, l, entries):

        S = self.S
        boxes = {c: K['box'] for c, K in S.cells['cells'].items()}
        options = dataclasses.asdict(S.opt)
        shared = short_tag(([(k, options[k]) for k in FORM_KEYS], sorted(boxes.items()), sorted(S.Q_of.items())))
        per_cell = dict(Q={c: r[0] for c, r in entries.items()}, tag={c: r[1] for c, r in entries.items()},
                        summary={c: r[2] for c, r in entries.items()})
        if l == 0:
            zero, meta = self.zero, self.zero.meta
            leaves, seen = [], {}
            for c, key, ids in zero.leaves:
                slot = seen.get(c, 0)
                seen[c] = slot + 1
                leaves.append((c, key, ids, _leaf_name(0, c), slot))
            extra = dict(block=0, n_ids=meta['n'], q=S.q, plane_rows=meta['plane'], lc=0, first_block=0,
                         group_bounds=[0, 1], column_groups=meta['groups'], ports=meta['ports'],
                         real_ports=meta['real_ports'], aid_counts=meta['column_sign_count'], aid_beta=0., n_chi=0,
                         free=0, options=options, shared=shared, **per_cell)
            return dict(complex=False, leaves=leaves, kept=meta['kept'], stage=meta['stage'], layout=zero.layout,
                        boxes=boxes, extra=extra)
        numbering = self.of(l)
        D, plane, leaves = numbering[0], numbering[4], numbering[5]
        groups, columns = [], []
        if S.columns:
            leaves, columns, _ = add_columns(S, leaves, sorted(self.active[l]), l, D.count)

            pid = [x[:2] if x[0] in ('kappa', 'zeta') else x[1] if x[2] > 0 else mirror(x[1]) for x in columns]
            for name, kind in (('kappa', 'slaved'), ('zeta', 'free'), ('eta_real', 'free'), ('eta', 'free')):
                at = [i for i, x in enumerate(columns) if x[0] == name]
                groups.append((name, kind, D.count + np.array(at), [pid[i] for i in at]))
        kept = np.concatenate([np.asarray([x[0] for x in plane], np.int64)]
                              + [np.asarray(g[2], np.int64) for g in groups])
        leaves = [(c, key, ids, _leaf_name(l, c), slot) for c, key, ids, _, slot in leaves]
        extra = dict(block=l, n_ids=D.count, q=S.q, plane_rows=np.array(plane), columns=columns,
                     column_groups=groups, options=options, shared=shared, **per_cell)
        return dict(complex=True, leaves=leaves, kept=kept, boxes=boxes, extra=extra)


def merge_indexes(indexes):

    first = indexes[0]
    for x in indexes[1:]:
        require(x['extra']['block'] == first['extra']['block'] and x['extra']['n_ids'] == first['extra']['n_ids']
                and np.array_equal(x['kept'], first['kept']), 'indexes of one block and one numbering')
        require(not set(x['extra']['Q']) & set(first['extra']['Q']), 'indexes of disjoint cells')
    merged = dict(first, extra=dict(first['extra']))
    for key in ('Q', 'tag', 'summary'):
        merged['extra'][key] = {c: v for x in indexes for c, v in x['extra'][key].items()}
    return merged


def rebuild_lower(v, n):



    a = np.zeros((n, n), v.dtype)
    a[np.tril_indices(n)] = v
    i, j = np.triu_indices(n, 1)
    if np.iscomplexobj(a):
        a.real[i, j] = a.real[j, i]
        a.imag[i, j] = 0.0 - a.imag[j, i]
    else:
        a[i, j] = a[j, i]
    return a


def _same_bytes(x, y):

    return (x.shape == y.shape and x.dtype == y.dtype
            and np.array_equal(np.ascontiguousarray(x).view(np.uint8), np.ascontiguousarray(y).view(np.uint8)))


def leaf_reader(places, index):


    leaves = index['leaves']
    by_cell, slot = {}, []
    for i, x in enumerate(leaves):
        at = by_cell.setdefault(tuple(x[0]), [])
        slot.append(len(at))
        at.append(i)
    block = index['extra']['block']

    def path(c):
        found = [os.path.join(p, _leaf_file(c)) for p in places if os.path.exists(os.path.join(p, _leaf_file(c)))]
        require(len(found) == 1, 'the leaves of a cell lie in exactly one place of the block')
        return found[0]

    def read_leaf(i):
        k = slot[i]
        with np.load(path(tuple(leaves[i][0]))) as f:
            if 'lt_hi_%d' % k in f.files:
                hi, lo = f['lt_hi_%d' % k], f['lt_lo_%d' % k]
                n = (math.isqrt(8 * len(hi) + 1) - 1) // 2
                require(n * (n + 1) // 2 == len(hi), 'a lower triangle of order n has n(n + 1)/2 entries')
                return torch.from_numpy(rebuild_lower(hi, n)), torch.from_numpy(rebuild_lower(lo, n)), 0, 0
            return torch.from_numpy(f['hi_%d' % k]), torch.from_numpy(f['lo_%d' % k]), 0, 0

    def as_form(i):
        c, key, ids = leaves[i][:3]
        single = len(by_cell[tuple(c)]) == 1 if block == 0 else key == 'C'
        return single and len(ids) >= STORE_AS_FORM

    read_leaf.as_form = as_form
    read_leaf.block = block
    return read_leaf


_worker = {}
WRITERS = 3
WAIT = .05
WATCH = 5


def _cores(core_list_text):

    cores = set()
    for part in core_list_text.strip().split(','):
        if part:
            a, _, b = part.partition('-')
            cores.update(range(int(a), int(b or a) + 1))
    return cores


def _place_near(device):

    p = torch.cuda.get_device_properties(device)
    ids = tuple(getattr(p, k, None) for k in ('pci_domain_id', 'pci_bus_id', 'pci_device_id'))
    if None in ids:
        return
    try:
        with open('/sys/bus/pci/devices/%04x:%02x:%02x.0/numa_node' % ids) as f:
            node = int(f.read())
        if node < 0:
            return
        with open('/sys/devices/system/node/node%d/cpulist' % node) as f:
            cores = _cores(f.read()) & os.sched_getaffinity(0)
        if cores:
            os.sched_setaffinity(0, cores)
    except (OSError, ValueError):
        return


def _start_worker(make_setup, zero_state, cards, memory, out_dir, counter, booked, waiting, reads):
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
    with counter.get_lock():
        k = counter.value
        counter.value += 1
    card = k % len(cards)
    torch.cuda.set_device(int(cards[card]))
    torch.set_num_threads(1)
    _place_near(torch.cuda.current_device())
    torch.use_deterministic_algorithms(True)
    torch.utils.deterministic.fill_uninitialized_memory = False
    exact = (('reduced-precision products are off', not torch.backends.cuda.matmul.allow_tf32),
             ('the float32 product precision is the highest', torch.get_float32_matmul_precision() == 'highest'),
             ('no driver override', os.environ.get('NVIDIA_TF32_OVERRIDE', '0') == '0'),
             ('no library override', os.environ.get('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE', '0') == '0'))
    failed = [name for name, ok in exact if not ok]
    require(not failed, 'float32 products are exact; failed: ' + ', '.join(failed))
    float_checks.host()
    S = make_setup()
    mine = [list(x) for x in getattr(S, 'units_read', [])]
    require(all(x in reads for x in mine),
            'the leaves read the same results as the unit: ' + repr([x for x in mine if x not in reads])[:300])
    zero = None
    if zero_state is not None:
        zero = RealBlockZero.__new__(RealBlockZero)
        zero.S = S
        zero.layout, zero.leaves, zero.maps, zero.meta = zero_state
    _worker.update(S=S, zero=zero, memory=memory, out_dir=out_dir, booked=booked, waiting=waiting, card=card,
                   writers=concurrent.futures.ThreadPoolExecutor(WRITERS))


def _free_caches():

    cell_geometry.CACHE_GEOM.clear()
    field_products.MULT_CACHE.clear()
    gc.collect()
    torch.cuda.empty_cache()


def _resident():


    torch.cuda.synchronize()
    torch.cuda.empty_cache()
    return torch.cuda.memory_reserved() / 1e9


def _book(need, card_gb):




    booked, waiting, d = _worker['booked'], _worker['waiting'], _worker['card']
    whole = need >= card_gb
    g = need + _resident()
    freed = queued = False
    try:
        while True:
            with booked.get_lock():
                if (whole or waiting[d] == 0) and (booked[d] + g <= card_gb or booked[d] < .5):
                    booked[d] += g
                    if queued:
                        waiting[d] -= 1
                        queued = False
                    return g
                if whole and not queued:
                    waiting[d] += 1
                    queued = True
            if not freed:
                _free_caches()
                g = need + _resident()
                freed = True
            time.sleep(WAIT)
    finally:
        if queued:
            with booked.get_lock():
                waiting[d] -= 1


def _release(g):
    booked, d = _worker['booked'], _worker['card']
    with booked.get_lock():
        booked[d] -= g


def _leaf_path(l, c):

    name = os.path.join(str(l), _leaf_file(c))
    require(not os.path.isabs(name) and '..' not in name.split(os.sep), 'a leaf file lies inside the output folder')
    return os.path.join(_worker['out_dir'], name)


def _write_leaf(path, parts, ready, taken=()):




    for e in ready:
        e.synchronize()
    try:
        arrays, dense = {}, 0
        for k, (h, lo, z) in enumerate(parts):
            if z is not None:
                h, lo = h[z].clone(), lo[z].clone()
            h, lo = h.numpy(), lo.numpy()
            n = h.shape[0] if h.ndim == 2 else -1
            if h.shape == (n, n) and lo.shape == h.shape:
                lower = np.tril_indices(n)
                arrays['lt_hi_%d' % k] = h[lower]
                arrays['lt_lo_%d' % k] = lo[lower]
                continue
            arrays['hi_%d' % k] = h
            arrays['lo_%d' % k] = lo
            dense += 1
        with open(path + '.part', 'wb') as f:
            np.savez(f, **arrays)
        return dense
    finally:
        POOL.give_back(taken)


def _booked_cell(S, zero, c, maps, memory, emit):


    g = _book(card_booking(S, c, memory), memory['card'])
    try:
        return task(S, zero, c, maps, S.models(c), memory, emit)
    finally:
        gc.collect()
        torch.cuda.synchronize()
        torch.cuda.empty_cache()
        _release(g)


def _unpin(writes):



    if torch.cuda.host_memory_stats().get('reserved_bytes.current', 0) > PIN_LIMIT:
        concurrent.futures.wait(writes)
        elimination.HOST_ARENA.clear()
        gc.collect()
        torch.cuda.synchronize()
        torch._C._host_emptyCache()


def _run_cells(work):


    S, zero, memory = _worker['S'], _worker['zero'], _worker['memory']
    done, writes = [], []
    for c, maps in work:

        def emit(l, parts, ready, taken):
            path = _leaf_path(l, c)
            writes.append((_worker['writers'].submit(_write_leaf, path, parts, ready, taken), path, l))

        R, out = _booked_cell(S, zero, c, maps, memory, emit)
        for l, (parts, ready) in out.items():
            if parts:
                path = _leaf_path(l, c)
                writes.append((_worker['writers'].submit(_write_leaf, path, parts, ready), path, l))
        out = None
        _unpin([w for w, _, _ in writes])
        done.append((c, R))
    concurrent.futures.wait([w for w, _, _ in writes])
    _unpin([w for w, _, _ in writes])
    dense = collections.Counter()
    for w, _, l in writes:
        dense[l] += w.result()
    for _, path, _ in writes:
        os.replace(path + '.part', path)
    return done, dict(dense)


def leaves_of_blocks(make_setup, blocks, cells, out_dir, cards, memory, workers_per_card=2, parent_setup=None):





    S = parent_setup if parent_setup is not None else make_setup()
    reads = [list(x) for x in getattr(S, 'units_read', [])]
    blocks = list(blocks)
    rng = BlockRange(S, blocks)
    given = S.cells['cells'] if cells is None else cells
    chosen = sorted(c for c in given if c in rng.active[blocks[0]])
    for l in blocks:
        os.makedirs(os.path.join(out_dir, str(l)), exist_ok=True)
    work = task_list(S, chosen, blocks, rng.active, {l: rng.maps(l) for l in blocks})
    zero = rng.zero
    zero_state = None if zero is None else (zero.layout, zero.leaves, zero.maps, zero.meta)
    ctx = multiprocessing.get_context('forkserver')
    counter = ctx.Value('i', 0)
    booked = ctx.Array('d', len(cards))
    waiting = ctx.Array('i', len(cards), lock=False)
    entries = {l: {} for l in blocks}
    dense_pairs = {l: 0 for l in blocks}
    before = set(multiprocessing.active_children())
    with ctx.Pool(len(cards) * workers_per_card, _start_worker,
                  (make_setup, zero_state, cards, memory, out_dir, counter, booked, waiting, reads)) as pool:
        workers = [p for p in multiprocessing.active_children() if p not in before]
        left = collections.Counter(c for t in work for c, _ in t)
        results = pool.imap_unordered(_run_cells, work, chunksize=1)
        for _ in work:
            while True:
                try:
                    done, dense = results.next(WATCH)
                    break
                except multiprocessing.TimeoutError:
                    ended = ['%s (exit code %s)' % (p.name, p.exitcode) for p in workers if not p.is_alive()]
                    lost = sorted(c for c, k in left.items() if k > 0)
                    require(not ended, 'every worker process lives until the work is done; ended: %s; %d cells were '
                            'not computed: %s' % (', '.join(ended), len(lost),
                                                  ', '.join(map(str, lost[:20])) + (', ...' if len(lost) > 20 else '')))
            for c, R in done:
                left[c] -= 1
                for l, r in R.items():
                    entries[l][c] = r
            for l, n in dense.items():
                dense_pairs[l] += n
    result = {}
    for l in blocks:
        good = {c: r for c, r in entries[l].items() if r[0] is not None}
        failed = {c: r[1] for c, r in entries[l].items() if r[0] is None}
        result[l] = dict(rng.index(l, good), failed=failed, dense_pairs=dense_pairs[l], units_read=reads)
    return result
