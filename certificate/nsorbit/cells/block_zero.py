






import ctypes
import itertools

import numpy as np
import torch

from nsorbit.arith import front, residue_product
from nsorbit.arith.backends import BallBackend
from nsorbit.arith.balls import Ball, ball_of_pair, compile_kernel, guard_indices, short_product
from nsorbit.cells.field_products import column_weights
from nsorbit.cells.cell_form import cell_form, equality_keys_of_matrices
from nsorbit.cells.columns import HOLD_PARTS, column_data, is_global, port_matrices
from nsorbit.cells.leaf_data import CellBlock
from nsorbit.cells.skeleton import block_numbering
from nsorbit.data import require

F64 = torch.float64
SUM_UP = 1 + 2 ** -30
TERMS = 4096 + 16
CR = TERMS * 2 ** -101
VERTEX_SIGNS = (1, -1, -1, 1)


def plane_sign(q, kind, i):




    if kind == 2:
        return VERTEX_SIGNS[i]
    require(0 <= i < 6 * q + 8, 'datum of a plane segment')
    return -1 if q + 2 <= i < 4 * q + 7 else 1


def half_lattice(j, l):

    if (l, j) >= (0, 0):
        return (j, l, 1)
    return (-j, -l, -1)


def re_part(p, p2, s, s2):


    if p == p2:
        return (0, 1) if p == 0 else (0, s * s2)
    return (1, -s2) if p == 0 else (1, s)


def pow2(e):

    e = torch.as_tensor(e).to(torch.int64)
    require(bool(((e >= -1022) & (e <= 1023)).all()), 'power of two in the normal range')
    return ((e + 1023) << 52).view(torch.float64)


def column_weights_of(d):

    return pow2(front.pow2_exponent(torch.sqrt(torch.abs(torch.real(d)))))


def on_card(a):
    return torch.as_tensor(a, device='cuda')


def hermitian(t):

    lower = torch.tril(on_card(t))
    return (lower + torch.tril(lower, -1).mH).resolve_conj()


def part(Y, im):

    return [torch.view_as_real(t)[..., im] for t in Y]


SCALED_SUM_SOURCE = r'''
// out[target] += scale * src[source] on pairs hi + lo; a zero leading word leaves the entry unchanged
__global__ void scaled_sum(double *out_hi, double *out_lo, const i64 *row_to, const i64 *col_to,
                           const double *src_hi, const double *src_lo, const i64 *row_from, const i64 *col_from,
                           i64 n_rows, i64 n_cols, i64 out_rs, i64 out_cs, i64 src_rs, i64 src_cs, double scale)
{
    const i64 k = (i64)blockDim.x * blockIdx.x + threadIdx.x;
    if (k >= n_rows * n_cols)
        return;
    const i64 r = k / n_cols, s = k % n_cols;
    const i64 target = (row_to ? row_to[r] : r) * out_rs + (col_to ? col_to[s] : s) * out_cs;
    const i64 source = (row_from ? row_from[r] : r) * src_rs + (col_from ? col_from[s] : s) * src_cs;
    const double x = src_hi[source];
    if (x == 0.)
        return;
    double p, e, h, l;
    pair_prod(scale, 0., x, src_lo[source], p, e);
    pair_sum(out_hi[target], out_lo[target], p, e, h, l);
    out_hi[target] = h;
    out_lo[target] = l;
}

extern "C" int launch(double *out_hi, double *out_lo, const i64 *row_to, const i64 *col_to,
                      const double *src_hi, const double *src_lo, const i64 *row_from, const i64 *col_from,
                      i64 n_rows, i64 n_cols, i64 out_rs, i64 out_cs, i64 src_rs, i64 src_cs, double scale,
                      cudaStream_t stream)
{
    const i64 total = n_rows * n_cols;
    scaled_sum<<<(unsigned)((total + 255) / 256), 256, 0, stream>>>(out_hi, out_lo, row_to, col_to, src_hi, src_lo,
        row_from, col_from, n_rows, n_cols, out_rs, out_cs, src_rs, src_cs, scale);
    return (int)cudaGetLastError();
}
'''


def _pointer(t):
    return None if t is None else ctypes.c_void_p(t.data_ptr())


def add_scaled(D, row_to, col_to, X, row_from, col_from, scale):

    rows = next(len(t) for t in (row_to, row_from, X[0]) if t is not None)
    width = next(len(t) for t in (col_to, col_from, X[0].t()) if t is not None)
    require(2.0 ** -300 < abs(scale) < 2.0 ** 300, 'the scale is a moderate double')
    require(D[0].stride() == D[1].stride() and X[0].stride() == X[1].stride()
            and all(t.dtype == F64 for t in (D[0], D[1], X[0], X[1])),
            'both parts of a pair have one layout, in doubles')
    indices = (row_to, col_to, row_from, col_from)
    require(all(t.dtype == torch.int64 and t.is_contiguous() for t in indices if t is not None),
            'index lists are contiguous 64-bit integers')
    sizes = (D[0].shape[0], D[0].shape[1], X[0].shape[0], X[0].shape[1])
    require(all((len(t) if t is not None else n) == m
                for t, n, m in zip(indices, sizes, (rows, width, rows, width))),
            'index lists and shapes agree')
    require(rows * width < 2 ** 39, 'size of the sum')
    guard_indices(row_to, D[0].shape[0])
    guard_indices(col_to, D[0].shape[1])
    guard_indices(row_from, X[0].shape[0], False)
    guard_indices(col_from, X[0].shape[1], False)
    if rows * width == 0:
        return
    i64 = ctypes.c_longlong
    status = compile_kernel(SCALED_SUM_SOURCE).launch(
        _pointer(D[0]), _pointer(D[1]), _pointer(row_to), _pointer(col_to),
        _pointer(X[0]), _pointer(X[1]), _pointer(row_from), _pointer(col_from),
        i64(rows), i64(width), i64(D[0].stride(0)), i64(D[0].stride(1)), i64(X[0].stride(0)), i64(X[0].stride(1)),
        ctypes.c_double(scale), ctypes.c_void_p(torch.cuda.current_stream(D[0].device).cuda_stream))
    require(status == 0, 'the scaled sum ran')


def add_real_form(H, a0, a1, b0, b1, Y, pa, sa, pb, sb, f):




    def pick(positions, signs, low, high, sign):
        return np.nonzero((low <= positions) & (positions < high) & (signs == sign))[0]

    for p, p2, s in itertools.product((0, 1), (0, 1), (1, -1)):
        rows = pick(pa[p], sa, a0, a1, s)
        if len(rows) == 0:
            continue
        for s2 in (1, -1):
            right = pick(pb[p2], sb, b0, b1, s2)
            if len(right) == 0:
                continue
            which, sign = re_part(p, p2, s, s2)
            add_scaled(H, on_card(pa[p][rows] - a0), on_card(pb[p2][right] - b0), part(Y, which),
                       on_card(rows), on_card(right), f * sign)


def schur_loss(X, wa, wb, cr):

    row_sums = torch.zeros((2, len(wa)), dtype=F64, device='cuda')
    column_sums = torch.zeros((2, len(wb)), dtype=F64, device='cuda')
    if X[0].numel():
        front.abs_sums(X[0], X[1], row_sums[0], column_sums[0], 1 / wa, 1 / wb)
        if len(X) > 2:
            front.abs_sums(X[2], None, row_sums[1], column_sums[1], 1 / wa, 1 / wb)
    return (wa * (row_sums[0] * cr + row_sums[1]) * SUM_UP,
            wb * (column_sums[0] * cr + column_sums[1]) * SUM_UP)


def subtract_loss(H, a0, a1, positions, lam):

    v = torch.zeros(a1 - a0, dtype=F64, device='cuda')
    require(bool((torch.isfinite(lam) & (lam >= 0)).all()), 'the loss is finite and >= 0')
    for p in positions:
        inside = np.nonzero((a0 <= p) & (p < a1))[0]
        v.index_add_(0, on_card(p[inside] - a0), lam[on_card(inside)])
    front.add_to_diagonal(H[0], H[1], torch.clamp(v * SUM_UP, min=2.0 ** -600), -1.)


def _is_selection(T):
    T = np.asarray(T)
    return bool(np.isin(T, (0, 1)).all() and (T.sum(axis=0) == 1).all())


def congruence_pair(h, l, Ts, Bs, bits=104, n_cols=0):



    h, l = hermitian(h), hermitian(l)
    h.diagonal().imag.zero_()
    l.diagonal().imag.zero_()
    row_end = list(itertools.accumulate((T.shape[0] for T in Ts), initial=0))
    col_end = list(itertools.accumulate((T.shape[1] for T in Ts), initial=0))
    require(row_end[-1] == h.shape[0], 'the maps T cover the unknowns')
    picks = [np.asarray(T).argmax(axis=0) for T in Ts]
    require(all(B is not None or _is_selection(T) for T, B in zip(Ts, Bs)), 'a map without a ball map is a selection')
    if all(B is None for B in Bs):
        order = on_card(np.concatenate([row_end[i] + picks[i] for i in range(len(Ts))]))
        return h[order][:, order], l[order][:, order]
    maps = [on_card(pick) if B is None else Ball.leaf(*on_card(B)) for pick, B in zip(picks, Bs)]
    backend = BallBackend(bits)
    total = col_end[-1]
    blocks = [(row_end[i], row_end[i + 1], col_end[i], col_end[i + 1], maps[i]) for i in range(len(Ts))]

    Y = backend.zeros(total, h.shape[0])
    S = ball_of_pair(h.contiguous(), l.contiguous())
    for r0, r1, c0, c1, T in blocks:
        if torch.is_tensor(T):
            piece = S.view(lambda u: u[r0 + T])
        else:
            piece = short_product(T, S[r0:r1], True)
        for target, source in zip(Y.parts(), piece.parts()):
            target[c0:c1].copy_(source)
    del S, h, l

    Z = backend.zeros(total, total)
    for r0, r1, c0, c1, T in blocks:
        if torch.is_tensor(T):
            piece = Y.view(lambda u: u[c0:, r0 + T].t())
        else:
            piece = short_product(T, Y.view(lambda u: u[c0:, r0:r1].t()), True)
        for target, source in zip(Z.parts(), piece.parts()):
            target[c0:, c0:c1].copy_(source.t())
    del Y
    weights = column_weights(Z.parts()[0].diagonal(), total - n_cols, total)
    return front.form_below_ball(Z, 0, (0, weights))[:2]

class RealBlockZero:








    def __init__(self, S):
        self.S = S
        self.layout, self.leaves, self.maps, self.meta = self.build()

    def build(self):
        S = self.S
        q = S.q
        D, float_maps, ball_maps, ids, plane, _ = block_numbering(S, 0)
        cells = S.cells['cells']
        active = sorted(c for c in cells if S.last_block(c) >= 0)
        n = D.count

        def real_unknown(g, p):
            return 2 * g + p


        dropped, keep = set(), []
        for g, j, i, _, b in plane:
            if half_lattice(j, 0)[2] < 0:
                continue
            s = plane_sign(q, 2 if b == -1 else 4, i)
            if (j, 0) == half_lattice(-j, -j)[:2]:
                dropped.add(real_unknown(g, 1 if s > 0 else 0))
            else:
                keep += [real_unknown(g, 0), real_unknown(g, 1)]


        total = 2 * n
        columns_of_cell = {c: column_data(S, c, None, True) for c in active} if S.columns else {}
        hold_count = max((holds['k'] for holds, _ in columns_of_cell.values() if holds), default=0)
        ports = sorted({i for _, port_data in columns_of_cell.values() if port_data for i in port_data['ids']},
                       key=lambda i: (is_global(i), i))
        port_slot = {i: slot for slot, i in enumerate(ports)}
        g0 = total
        total += 2 * hold_count + 2 * len(ports)
        groups, start = [], g0
        group_names = ('kappa', 'zeta', 'eta_re', 'eta_im')
        group_kinds = ('slaved', 'free', 'free', 'free')
        group_sizes = (hold_count, hold_count, len(ports), len(ports))
        for name, kind, size in zip(group_names, group_kinds, group_sizes):
            groups.append((name, kind, start + np.arange(size)))
            start += size

        def column_ids(c, key):
            holds, port_data = columns_of_cell.get(c) or (None, None)
            found = []
            if holds:
                J = cells[c]['J']
                modes = set().union(*(holds[part].keys() for part in HOLD_PARTS))
                require(holds['k'] == hold_count
                        and all(abs(n) <= J and l >= 0 and (l != 0 or (-n, 0) in modes) for n, l in modes),
                        'holds of block 0 on both signs of n, all of the same size')
                if key == 'C':
                    carries = any(l == 0 for _, l in modes)
                elif len(key) == 1:
                    carries = any(l == key[0] for _, l in modes)
                else:
                    carries = (key[1], key[0]) in modes
                if carries:
                    found += range(g0, g0 + 2 * hold_count)
            if port_data:
                slot = np.array([port_slot[i] for i in port_data['ids']], dtype=np.int64)
                found += (g0 + 2 * hold_count + slot).tolist()
                complex_port = ~np.array(port_data['re'], dtype=bool)
                found += (g0 + 2 * hold_count + len(ports) + slot[complex_port]).tolist()
            return found

        count = np.zeros(total - g0, dtype=np.int64)
        layout, leaves = {}, []
        for c in active:
            J, coupled = cells[c]['J'], cells[c]['coupled']
            X = {}
            for j in ids[c]:
                if j >= 0:
                    for p in ((0,) if j == 0 else (0, 1)):
                        unknowns = real_unknown(np.asarray(ids[c][j], dtype=np.int64), p)
                        unknowns[np.array([u in dropped for u in unknowns.tolist()], dtype=bool)] = -1
                        X[(j, p)] = unknowns
            keys = [(0,)] if coupled else sorted({(0, abs(j)) for j, _ in X})
            for key in keys:
                position, leaf_unknowns, cut = {}, [], []
                for p in (0, 1):
                    first = len(leaf_unknowns)
                    for j in range(-J, J + 1):
                        if (j, p) in X and (coupled or j == key[1]):
                            g = X[(j, p)]
                            live = g >= 0
                            where = np.full(len(g), -1, dtype=np.int64)
                            where[live] = len(leaf_unknowns) + np.arange(np.count_nonzero(live))
                            leaf_unknowns += g[live].tolist()
                            position[(j, 0, 'x', p)] = where
                    if len(leaf_unknowns) > first:
                        cut.append((first, len(leaf_unknowns), 0, 'x'))

                pieces = [(a[0], a[1], b[0], b[1], 0) for i, a in enumerate(cut) for b in cut[:i + 1]]
                column_list = column_ids(c, key)
                if column_list:
                    first = len(leaf_unknowns)
                    leaf_unknowns += column_list
                    position['c'] = first + np.arange(len(column_list))
                    end = len(leaf_unknowns)
                    pieces += [(first, end, a[0], a[1], 0) for a in cut]
                    pieces.append((first, end, first, end, 0))
                    cut.append((first, end, -2, 'c'))
                column_list = np.asarray(column_list, dtype=np.int64)
                np.add.at(count, column_list - g0, 1)
                signs = np.where(column_list < g0 + hold_count, 1., -1.)
                layout[(c, key)] = dict(csg=signs, pos=position, pieces=pieces, cut=cut, chi=[], free=0,
                                        n=len(leaf_unknowns))
                leaves.append((c, key, np.array(leaf_unknowns, dtype=np.int64)))

        with_columns = [u[layout[(c, key)]['pos']['c']] for c, key, u in leaves if 'c' in layout[(c, key)]['pos']]
        used = np.unique(np.concatenate(with_columns)) if with_columns else np.zeros(0, dtype=np.int64)
        real_port_ids = {i for _, port_data in columns_of_cell.values() if port_data
                         for i, real in zip(port_data['ids'], port_data['re']) if real}
        require(len(used) == 2 * hold_count + 2 * len(ports) - len(real_port_ids), 'every column of block 0 is used once')
        column_groups = []
        for name, kind, members in groups:
            inside = np.isin(members, used)
            column_groups.append((name, kind, members[inside], np.where(inside)[0]))
        keep += used.tolist()

        meta = dict(kept=np.array(keep, dtype=np.int64), groups=column_groups, ports=ports, plane=np.array(plane), n=n,
                    q=q, real_ports=[i for i in ports if i in real_port_ids],
                    column_sign_count=np.where(used < g0 + hold_count, 1, -1) * count[used - g0],
                    stage=np.ones(total, dtype=np.int8))
        return layout, leaves, (float_maps, ball_maps), meta

    def complex_leaves(self, c, fields, products, limits):





        S = self.S
        float_maps, ball_maps = self.maps[0][c], self.maps[1][c]
        J, coupled = S.cells['cells'][c]['J'], S.cells['cells'][c]['coupled']
        block = CellBlock(S, c, 0, fields, real=True)
        Q = block.degree()
        block.start_degree(Q, S.lowering_memo)
        ports = port_matrices(S, block.ports, 1, 'cuda') if block.ports else None
        ball_arithmetic = BallBackend()
        info, out, band = {}, [], set()
        for js in ([list(range(-J, J + 1))] if coupled else [[j] for j in range(-J, J + 1)]):
            band_modes = block.band_of(js)
            band |= {(x['n'], x['l']) for x in band_modes}
            modes = ([block.mode(n, l) for l in block.blocks for n in js]
                     + [block.mode(*x) for x in block.extra_modes if x[0] in js])
            M, index = cell_form(ball_arithmetic, block.box, S.m, modes, band_modes, fields,
                                 dict(memo=products, q=S.q, Q=Q, theta_B=S.opt.theta_B, **limits),
                                 hold_cols=block.hold_columns(js), info=info, groups=block.groups, ports=ports)
            require(block.coupled or index['n_all'] <= 20000, 'an uncoupled leaf of block 0 has at most 20,000 unknowns')
            n_xi = index['n_xi']
            n_columns = int(index['n_x'] - int(index['off_x'][-1]))
            maps_T = [float_maps[abs(j)] for j in js]
            balls_T = [ball_maps[abs(j)] for j in js]
            if n_columns > 0:
                maps_T.append(np.eye(n_columns))
                balls_T.append(None)
            h, lo = M
            weights_of_columns = (column_weights(h.diagonal()[n_xi:], len(h) - n_xi - n_columns, len(h) - n_xi)
                                if n_columns else None)
            elimination = front.eliminate_front(h, lo, n_xi, n_add=0, margin=3, margin1=1, weights2=weights_of_columns)
            require(elimination.n_raised == 0, 'the interior of the leaf is positive definite')
            del M
            h, lo = congruence_pair(h[n_xi:, n_xi:], lo[n_xi:, n_xi:], maps_T, balls_T, n_cols=n_columns)
            blocks_of_leaf = [(j, 'x', float_maps[abs(j)].shape[1]) for j in js]
            size = h.shape[0] - sum(x[2] for x in blocks_of_leaf)
            out.append(((h.cpu(), lo.cpu()), blocks_of_leaf + [(0, 'c', size)] if size > 0 else blocks_of_leaf))
        residue_product.raise_if_fault()
        equality_keys_of_matrices(info)
        return out, dict(Q=Q, tag=block.tag(), M=info.get('closing_values') or {}, K0=info.get('K0_values') or {},
                         free_data=block.free_data_table(band, info))

    def positions(self, c, key, K):


        position = self.layout[(c, key)]['pos']

        def part_positions(p):
            return np.concatenate([
                position['c'][-size:] if kind == 'c' and p == 0
                else position.get(half_lattice(j, 0)[:2] + (kind, p), np.full(size, -1, dtype=np.int64))
                for j, kind, size in K])

        signs = np.concatenate([np.full(size, half_lattice(j, 0)[2], dtype=np.int64) for j, _, size in K])
        return [part_positions(0), part_positions(1)], signs

    def real_leaf(self, c, key, pieces):


        entry = self.layout[(c, key)]
        n = entry['n']
        H = [torch.zeros((n, n), dtype=F64, device='cuda') for _ in range(2)]
        losses = []
        for pair, K in pieces:
            require(sum(size for _, kind, size in K if kind == 'c') == len(entry['pos'].get('c', [])),
                    'each piece of a leaf has as many columns as the leaf')
            pa, sa = self.positions(c, key, K)
            pair = [hermitian(t) for t in pair]
            add_real_form(H, 0, n, 0, n, pair, pa, sa, pa, sa, 1.)
            w = column_weights_of(pair[0].diagonal())
            if 'c' in entry['pos']:
                w = torch.where(on_card(pa[0]) >= int(entry['pos']['c'][0]), torch.clamp(w, min=2.0 ** -8), w)
            a, b = schur_loss(pair, w, w, CR)
            losses.append((pa, (a + b) * SUM_UP))
        for pa, lam in losses:
            subtract_loss(H, 0, n, pa, lam)
        return H[0], H[1]

    def cell(self, c, fields, products, limits):

        complex_pairs, summary = self.complex_leaves(c, fields, products, limits)
        by_harmonic = {K[0][0]: (pair, K) for pair, K in complex_pairs}
        out = []
        for cell_of_leaf, key, _ in self.leaves:
            if cell_of_leaf != c:
                continue

            pieces = complex_pairs if key == (0,) else [by_harmonic[j] for j in {key[1], -key[1]}]
            hi, lo = self.real_leaf(c, key, pieces)
            out.append((hi.cpu(), lo.cpu()))
        residue_product.raise_if_fault()
        return out, summary
