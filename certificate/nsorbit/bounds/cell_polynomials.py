










import math

import numpy as np
import torch
from flint import arb

from ..arith.balls import Ball, Exact, FusedKernel, band_apply, configure
from ..arith.checks import require
from ..arith.precision import working_precision
from ..arith.residue_product import raise_if_fault
from ..orbit.bases import cell_of
from .arb_tables import ball_vector, exact_ball
from .cylinder_jets import CylinderCalculus, RhoJets, ZERO
from .second_model_state import read_second_model, radial_breaks
from .traced_modes import SymbolicTile, TileGrid, BoxPoly, cell_spans, count_degree, leaf_degrees, mode_components

AMPLITUDES = 24
VELOCITY_FIELDS = ("u_r", "u_theta", "psi", "omega", "swirl")

EXTRA_LEAF_DEGREES = {
    'ri': (0, -1, 1, 0, 0, 0, 1),
    'Q': (0, 0, 0, 0, 0, 0.5, 1),
    'iQ': (0, 0, 0, 0, 0, -0.5, 1),
}

AMPLITUDE_GROUPS = (slice(0, 3), slice(3, 6), slice(6, 15), slice(15, 24))


def amplitude_expressions(tile, state, mode):

    comp = mode_components(tile, state, mode)
    cc = CylinderCalculus()

    def jets(name):
        return RhoJets(0, [[BoxPoly.of(comp[name][a][b]).terms.get((), ZERO) for b in range(3 - a)]
                           for a in range(3)])
    u, ut, wt = jets('u'), jets('ut'), jets('wt')
    i_mu = Exact(0, mode[0]) * state.m
    inv_r = cc.r_power[-1]

    v = [RhoJets(1, cc.add(u, ut.times_x(cc.x)).times_r_power(-1, inv_r).F),
         RhoJets(1, wt.times_r_power(-1, inv_r).F),
         cc.add(u.times_x(cc.x), ut.times_q(cc.x, cc.q), -1)]
    g = cc.gradient(v, i_mu)
    curl = [cc.add(g[2][1], g[1][2], -1), cc.add(g[0][2], g[2][0], -1), cc.add(g[1][0], g[0][1], -1)]
    G = cc.gradient(curl, i_mu)
    return ([cc.value(f) for f in v] + [cc.value(f) for f in curl]
            + [cc.value(g[a][b]) for a in range(3) for b in range(3)]
            + [cc.value(G[a][b]) for a in range(3) for b in range(3)])


def chebyshev_zeros(n):

    return [-(arb(2 * i + 1) / (2 * n)).cos_pi() for i in range(n)]


def affine_node(lo, hi, u):

    a, b = exact_ball(lo), exact_ball(hi)
    return (a + b) / 2 + (b - a) / 2 * u


class ChebyshevGrid(TileGrid):



    def __init__(self, L0, rc, state, breaks_t, breaks_x, n_t, n_x, t_cells, x_cells):
        with working_precision(300):
            zeros_t, zeros_x = chebyshev_zeros(n_t), chebyshev_zeros(n_x)
            t_nodes = [affine_node(breaks_t[c], breaks_t[c + 1], u) for c in range(*t_cells) for u in zeros_t]
            x_nodes = [affine_node(breaks_x[c], breaks_x[c + 1], u) for c in range(*x_cells) for u in zeros_x]
            self.origin = (t_cells[0], x_cells[0])
            TileGrid.__init__(self, L0, rc, breaks_t, breaks_x, n_t, n_x, state.beta_c, t_nodes=t_nodes,
                              x_nodes=x_nodes, t_cell=[c for c in range(*t_cells) for _ in range(n_t)],
                              x_cell=[c for c in range(*x_cells) for _ in range(n_x)])
            L0_ball = self.L0
            self.node_values['ri'] = ball_vector([(1 - t) / (L0_ball * t) for t in t_nodes])
            self.node_values['Q'] = ball_vector([(1 - x * x).sqrt() for x in x_nodes])
            self.node_values['iQ'] = ball_vector([1 / (1 - x * x).sqrt() for x in x_nodes])
        self.t_nodes, self.x_nodes = t_nodes, x_nodes
        self._prefactors = {}

    def set_cells(self, c0, c1, d0, d1):

        self.set_tile(c0 - self.origin[0], c1 - self.origin[0], d0 - self.origin[1], d1 - self.origin[1])
        self.cells = (c0, c1, d0, d1)

    @property
    def first_cell(self):

        return self.cells[:2] == (0, 1) and bool(self.t_breaks[0] == 0)

    def prefactor(self, axis, exponents):


        key = (axis, exponents)
        if key not in self._prefactors:
            with working_precision(300):
                if axis == 't':
                    pt, ps, pd = exponents
                    L0, rc = self.L0, self.rc
                    values = [t ** pt * (1 - t) ** ps / (L0 ** 2 * t * t + rc ** 2 * (1 - t) ** 2) ** pd
                              for t in self.t_nodes]
                else:
                    values = [(1 - x * x).sqrt() ** int(round(2 * exponents)) for x in self.x_nodes]
                require(all(v.rad() <= abs(v.mid()) * 2.0 ** -53 for v in values),
                        'radius of the prefactor balls <= u |midpoint|')
                self._prefactors[key] = torch.tensor([float(v.mid()) for v in values], dtype=torch.float64,
                                                     device='cuda')
        return self._prefactors[key][self.t_slice if axis == 't' else self.x_slice]


def amplitude_program(grid, state, mode):


    key = ('amplitudes', mode, grid.first_cell) + tuple(
        grid.is_active(s) for scalars in state.modes[mode].values() for s in scalars)
    if key not in state.programs:
        tile = SymbolicTile(grid)
        out = amplitude_expressions(tile, state, mode)
        index = [i for i in range(AMPLITUDES) if isinstance(out[i], Ball)]
        kernel = FusedKernel([Ball('to_complex', (out[i],), True, (3, 5)) for i in index])

        orders = {}
        for y in kernel.symbols:
            if y[0] == 'J':
                orders.setdefault(y[1], {}).setdefault(y[3], []).append(y[2])
        scalars = []
        for skey, by_x in orders.items():
            x_orders = tuple(sorted(by_x))
            scalars.append((skey, tile.scalars[skey], x_orders, [tuple(sorted(by_x[b])) for b in x_orders]))
        state.programs[key] = dict(kernel=kernel, index=index, scalars=scalars,
                                   expressions=[out[i] for i in index], tile=tile, degrees={},
                                   first=grid.first_cell)
    return state.programs[key]


def counted_degrees(grid, program, cap):

    if cap not in program['degrees']:
        base = leaf_degrees(grid, program['tile'], program['first'], degree_cap=cap)

        def leaf(y):
            return EXTRA_LEAF_DEGREES[y[0]] if y[0] in EXTRA_LEAF_DEGREES else base(y)
        subexpression_counts = {}
        found = []
        for expr in program['expressions']:
            nt, pt, ps, pd, nx, pq, exact = count_degree(expr, leaf, subexpression_counts, same_parity=True)
            require(exact == 1, "no phase factor exp(i c Phi) inside an amplitude")
            if program['first'] and pt < 0:

                nt, pt = nt + pt, 0
            found.append((nt, pt, ps, pd, nx, pq))
        program['degrees'][cap] = found
    return program['degrees'][cap]


def node_amplitudes(grid, state, mode):

    program = amplitude_program(grid, state, mode)
    kernel = program['kernel']
    bind = {}
    for y in kernel.symbols:
        if y[0] != 'J':
            value = grid.node_values[y[0]][grid.x_slice if y[0] in ('x', 'q', 'Q', 'iQ') else grid.t_slice]
            bind[y] = value[:, None] if y[-1] else value[None, :]
    for skey, scalar, x_orders, t_orders in program['scalars']:
        block = grid.coefficient_block(scalar)
        along_x = band_apply(grid.tile_table('x', scalar.x_space, scalar.degree[1], skey[2:], x_orders),
                             scalar.coefficient_block(*block), 1)
        for b, a, Y in zip(x_orders, t_orders, along_x):
            along_t = band_apply(grid.tile_table('t', scalar.t_space, scalar.degree[0], skey[1], a), Y, 0)
            for a_, jet in zip(a, along_t):
                bind['J', skey, a_, b] = jet
    results = kernel.run((grid.tile_nt, grid.tile_nx), bind)[0]
    H = torch.zeros((AMPLITUDES, grid.tile_nt, grid.tile_nx), dtype=torch.complex128, device='cuda')
    R = torch.zeros((AMPLITUDES, grid.tile_nt, grid.tile_nx), dtype=torch.float64, device='cuda')
    for i, x in zip(program['index'], results):
        H[i] = x[0]

        R[i] = (x[2] + (x[1].abs() if x[1] is not None else 0)) * (1 + 1e-14)
    return program, H, R


def chebyshev_transform(n):

    A = np.zeros((n, n))
    with working_precision(300):
        for k in range(n):
            sign, weight = (-1) ** k, arb(2 if k else 1) / n
            for i in range(n):

                angle = arb(k * (2 * i + 1)) / (2 * n)
                A[k, i] = float((sign * angle.cos_pi() * weight).mid())
    return torch.tensor(A, dtype=torch.float64, device='cuda')


def functions_on_cells(space, deg, breaks):


    if space[0] == 'hs':
        _, _, nl, p, _ = space
        start = cell_of(space, breaks) * (p - 1)
        indices = start[:, None] + np.arange(p + nl - 1)[None]
        degrees = np.concatenate([np.full(nl, 2 * nl - 1), 2 * nl + np.arange(p - nl - 1),
                                  np.full(nl, 2 * nl - 1)]).astype(np.int64)
        return indices, degrees
    span = np.array(cell_spans(space, deg, breaks, range(len(breaks) - 1)))
    return span[:, None] + np.arange(-deg, 1)[None], np.zeros(deg + 1, int)


def active_cells(state, breaks_t, breaks_x, x0):


    n_t, n_x = len(breaks_t) - 1, len(breaks_x) - 1 - x0
    found = {}
    for mode, fields in state.modes.items():
        if not any(name in fields for name in VELOCITY_FIELDS):
            continue
        act = np.zeros((n_t, n_x), bool)
        deg_t = np.zeros((n_t, n_x), int)
        deg_x = np.zeros((n_t, n_x), int)
        for scalars in fields.values():
            for scalar in scalars:
                coo = scalar.matrix.tocoo()
                stored = np.zeros(scalar.shape, bool)
                keep = coo.data != 0
                stored[coo.row[keep], coo.col[keep]] = True
                if not stored.any():
                    continue
                I, gt = functions_on_cells(scalar.t_space, scalar.degree[0], breaks_t)
                J, gx = functions_on_cells(scalar.x_space, scalar.degree[1], breaks_x)
                J = J[x0:]
                block = stored[I[:, :, None, None], J[None, None]]
                along_t = block.any(3)
                along_x = block.any(1)
                act |= along_t.any(1)
                deg_t = np.maximum(deg_t, (along_t * gt[None, :, None]).max(1))
                deg_x = np.maximum(deg_x, (along_x * gx[None, None, :]).max(2))
        found[mode] = (act, deg_t, deg_x)
    return found


def cell_rows(state, L0, rc, breaks_t, breaks_x, rows, n_t=None, n_x=None, tile_rows=3):

    breaks_x = np.unique(np.r_[breaks_x, 0.])
    x0 = int(np.searchsorted(breaks_x, 0.))
    require(breaks_x[x0] == 0., "x = 0 is a breakpoint")
    n_rad = len(breaks_t) - 1
    n_ang = len(breaks_x) - 1 - x0
    rows = (rows[0], min(rows[1], n_rad))
    activity = active_cells(state, breaks_t, breaks_x, x0)
    keys = sorted(activity)
    top = max(max(s.degree) for k in keys for scalars in state.modes[k].values() for s in scalars)
    n_t = n_t or top + 17
    n_x = n_x or top + 11
    require(n_t + n_x <= 100, "at most 100 Chebyshev nodes per cell in t and x together")
    m, beta_c = state.m_int, state.beta_c
    meta = dict(L0=float(L0), rc=float(rc), m=int(m), a=float(beta_c) / (2 * m), beta_c=float(beta_c),
                tb=np.asarray(breaks_t, float), xb=np.asarray(breaks_x[x0:], float), Nt=n_t, Nx=n_x,
                guards=state.guards, modes=np.array([(k[0], (k[0] + k[1]) // 2) for k in keys]),
                w=np.array([-k[1] for k in keys]))
    configure(keep_low_parts=True)
    try:
        return rows_on_grid(state, L0, rc, breaks_t, breaks_x, rows, n_t, n_x, tile_rows, x0, n_ang, activity,
                            keys, meta)
    finally:
        configure(keep_low_parts=False)


def rows_on_grid(state, L0, rc, breaks_t, breaks_x, rows, n_t, n_x, tile_rows, x0, n_ang, activity, keys, meta):
    grid = ChebyshevGrid(L0, rc, state, breaks_t, breaks_x, n_t, n_x, rows, (x0, x0 + n_ang))
    At, Ax = chebyshev_transform(n_t), chebyshev_transform(n_x)
    stats = dict(cell_modes=0, size_bytes=0, relative_error=0., beyond_degree=0., negative_q_power=0,
                 max_degree_t=0, max_degree_x=0)
    out = {}
    c1 = rows[0]
    while c1 < rows[1]:

        c0 = c1
        c1 = min(rows[1], c0 + (1 if breaks_t[c0] == 0 else tile_rows))
        cells = {(i, j): [] for i in range(c0, c1) for j in range(n_ang)}
        for kn, k in enumerate(keys):
            act, deg_t, deg_x = activity[k]
            if not act[c0:c1].any():
                continue
            rows_on = c0 + np.nonzero(act[c0:c1].any(1))[0]
            cols_on = np.nonzero(act[c0:c1].any(0))[0]
            r0, r1 = int(rows_on.min()), int(rows_on.max()) + 1
            q0, q1 = int(cols_on.min()), int(cols_on.max()) + 1
            grid.set_cells(r0, r1, x0 + q0, x0 + q1)
            mode_on_box(grid, state, k, kn, activity[k], (r0, r1, q0, q1), n_t, n_x, At, Ax, cells, stats)
        raise_if_fault()
        for i in range(c0, c1):
            out[i] = {j: cell_entry(cells[i, j], stats) for j in range(n_ang) if cells[i, j]}
    return meta, out, stats


def mode_on_box(grid, state, k, kn, activity, box, n_t, n_x, At, Ax, cells, stats):


    act, deg_t, deg_x = activity
    r0, r1, q0, q1 = box
    program, H, R = node_amplitudes(grid, state, k)
    index = program['index']
    full = counted_degrees(grid, program, (99, 99))

    V = torch.zeros_like(H)
    E = torch.zeros_like(R)
    on = act[r0:r1, q0:q1].astype(bool)
    t_on = torch.as_tensor(np.repeat(on.any(1), n_t), device=H.device)
    x_on = torch.as_tensor(np.repeat(on.any(0), n_x), device=H.device)
    for i, (nt, pt, ps, pd, nx, pq) in zip(index, full):
        require(nt < n_t and nx < n_x, "more nodes than the counted degree in t and in x (mode %s, amplitude %d)" % (k, i))
        f_t, f_x = grid.prefactor('t', (pt, ps, pd)), grid.prefactor('x', pq)
        used = torch.cat([torch.where(t_on, f_t.abs(), 1.), torch.where(x_on, f_x.abs(), 1.)])
        require(bool(((used >= 2.0 ** -500) & (used <= 2.0 ** 500)).all()),
                "prefactors finite and in [2^-500, 2^500] on the active cells (mode %s, amplitude %d)" % (k, i))
        pf = f_t[:, None] * f_x[None, :]
        V[i] = H[i] / pf
        E[i] = R[i] / pf * (1 + 1e-15) + V[i].abs() * 1e-15
    a, b = r1 - r0, q1 - q0

    Vc = V.reshape(AMPLITUDES, a, n_t, b, n_x).permute(1, 3, 0, 2, 4)
    contraction = 'mr,ijlrs,ns->ijlmn'
    coef = torch.complex(torch.einsum(contraction, At, Vc.real, Ax), torch.einsum(contraction, At, Vc.imag, Ax))
    largest = Vc.abs().amax((-1, -2))
    emax = E.reshape(AMPLITUDES, a, n_t, b, n_x).permute(1, 3, 0, 2, 4).amax((-1, -2))

    de = (4 * emax + 1e-13 * largest) * (1 + 1e-12)
    coef, largest, de = coef.cpu().numpy(), largest.cpu().numpy(), de.cpu().numpy()
    for ii in range(a):
        for j in np.nonzero(act[r0 + ii])[0]:
            jj = j - q0
            low = counted_degrees(grid, program, (max(int(deg_t[r0 + ii, j]), 1), max(int(deg_x[r0 + ii, j]), 1)))
            exps = np.zeros((AMPLITUDES, 4), np.float64)
            amplitude_degrees = np.zeros((AMPLITUDES, 2), np.int64)
            C = coef[ii, jj].copy()
            inside = np.zeros(C.shape, bool)
            require(all(u[1:4] == v[1:4] and u[5] == v[5] and u[0] <= v[0] and u[4] <= v[4] for u, v in zip(low, full)),
                    "the lower degree count keeps the powers and does not raise the degrees")
            for i, (nt, pt, ps, pd, nx, pq) in zip(index, low):
                exps[i] = (pt, ps, pd, pq)
                amplitude_degrees[i] = (nt, nx)
                inside[i, :nt + 1, :nx + 1] = True
            beyond = np.abs(np.where(inside, 0, C)).max((-1, -2))
            stats['beyond_degree'] = max(stats['beyond_degree'], float((beyond / np.maximum(de[ii, jj], 1e-300)).max()))
            require(bool((beyond <= de[ii, jj] * (1 + 1e-9)).all()),
                    "every Chebyshev coefficient beyond the counted degree is within its error bound (mode %s, cell %d, %d)"
                    % (k, r0 + ii, j))
            nt_k, nx_k = amplitude_degrees[:, 0].max() + 1, amplitude_degrees[:, 1].max() + 1
            C[~inside] = 0
            cells[r0 + ii, j].append((kn, exps, C[:, :nt_k, :nx_k].copy(), de[ii, jj], amplitude_degrees, largest[ii, jj]))
            stats['negative_q_power'] += 1 if (exps[:, 3] < 0).any() else 0


def cell_entry(parts, stats):

    amplitude_degrees = np.array([p[4] for p in parts])
    NT, NX = int(amplitude_degrees[:, :, 0].max()) + 1, int(amplitude_degrees[:, :, 1].max()) + 1
    de = np.array([p[3] for p in parts])
    e = de * (amplitude_degrees[:, :, 0] + 1) * (amplitude_degrees[:, :, 1] + 1) * (1 + 1e-12)
    h = len(parts)
    coefficients = np.zeros((h, AMPLITUDES, NT, NX), np.complex128)
    for n, p in enumerate(parts):
        coefficients[n, :, :p[2].shape[1], :p[2].shape[2]] = p[2]
    largest = np.array([p[5] for p in parts])
    stats['cell_modes'] += h
    stats['size_bytes'] += 16 * h * AMPLITUDES * NT * NX
    stats['max_degree_t'] = max(stats['max_degree_t'], NT - 1)
    stats['max_degree_x'] = max(stats['max_degree_x'], NX - 1)
    for g in AMPLITUDE_GROUPS:
        stats['relative_error'] = max(stats['relative_error'],
                                      float((e[:, g].max(1) / np.maximum(largest[:, g].max(1), 1e-300)).max()))
    return dict(mode=np.array([p[0] for p in parts]), exponents=np.array([p[1] for p in parts]),
                coefficients=coefficients, err_sum=e, err_coef=de, degrees=amplitude_degrees, largest_value=largest)


def merge_stats(parts):

    added = ('cell_modes', 'size_bytes', 'negative_q_power')
    return {key: (sum if key in added else max)(p[key] for p in parts) for key in parts[0]}


def cell_polynomial_unit(ctx, rows, tile_rows=3):

    state, L0, rc, bt, bx = read_second_model(ctx.data.root)
    meta, out, stats = cell_rows(state, L0, rc, bt, bx, rows, tile_rows=tile_rows)
    ranges = range_summary(meta, out)
    require_ranges(ranges)
    for i in out:
        ctx.store.put('row_%d' % i, arrays={'%d:%s' % (j, name): array for j, entry in out[i].items()
                                            for name, array in entry.items()})
    ctx.store.put('cell_polynomials', arrays={name: meta[name] for name in ('tb', 'xb', 'modes', 'w')},
                  summary=dict(L0=meta['L0'], rc=meta['rc'], m=meta['m'], a=meta['a'], beta_c=meta['beta_c'],
                              Nt=meta['Nt'], Nx=meta['Nx'], guards=meta['guards'], rows=[int(rows[0]), int(rows[1])],
                              stats=stats, ranges=ranges))
    return meta, out


ROW_RANGES = ((0, 12), (12, 16), (16, 19), (19, 22), (22, 25), (25, 28), (28, 31), (31, 35), (35, 41), (41, 52),
              (52, 72))


def row_ranges(ctx):

    n = len(radial_breaks(ctx.data.root)) - 1
    covers = (ROW_RANGES[0][0] == 0 and ROW_RANGES[-1][1] == n and all(a < b for a, b in ROW_RANGES)
              and all(p[1] == q[0] for p, q in zip(ROW_RANGES, ROW_RANGES[1:])))
    require(covers, "the row ranges cover the radial cells 0 to n exactly")
    return list(ROW_RANGES)


def range_summary(meta, rows_out):


    tb, xb = np.asarray(meta['tb'], float), np.asarray(meta['xb'], float)
    L0, rc = float(meta['L0']), float(meta['rc'])
    Nt, Nx = int(meta['Nt']), int(meta['Nx'])
    ends_t = np.array([-math.cos(math.pi / (2 * Nt)), math.cos(math.pi / (2 * Nt))])
    ends_x = np.array([-math.cos(math.pi / (2 * Nx)), math.cos(math.pi / (2 * Nx))])
    t_mind = rc * rc / (L0 * L0 + rc * rc)
    s = dict(components=0, violations=0, largest_value_min=math.inf, largest_value_max=0., err_coef_min=math.inf,
             err_sum_over_largest_max=0., prefactor_log2_min=math.inf, prefactor_log2_max=-math.inf,
             smallest_coefficient_part=math.inf)
    for i in sorted(rows_out):
        for j, entry in rows_out[i].items():
            C = np.ascontiguousarray(entry['coefficients'], dtype=np.complex128)
            ex = np.asarray(entry['exponents'], float)
            e = np.asarray(entry['err_sum'], float)
            de = np.asarray(entry['err_coef'], float)
            vm = np.asarray(entry['largest_value'], float)
            nonzero = np.maximum(np.abs(C.real), np.abs(C.imag)).max((-1, -2)) > 0
            pos = vm > 0
            s['violations'] += (sum(int(np.count_nonzero(~np.isfinite(a))) for a in (C.view(np.float64), e, de, vm))
                                + int(np.count_nonzero(nonzero & ~pos)) + int(np.count_nonzero(pos & (e < de))))
            s['components'] += int(np.count_nonzero(pos))
            if pos.any():
                s['largest_value_min'] = min(s['largest_value_min'], float(vm[pos].min()))
                s['largest_value_max'] = max(s['largest_value_max'], float(vm.max()))
                s['err_coef_min'] = min(s['err_coef_min'], float(de[pos].min()))
                s['err_sum_over_largest_max'] = max(s['err_sum_over_largest_max'], float((e[pos] / vm[pos]).max()))
            parts = np.concatenate([np.abs(C.real).ravel(), np.abs(C.imag).ravel()])
            parts = parts[parts > 0]
            if parts.size:
                s['smallest_coefficient_part'] = min(s['smallest_coefficient_part'], float(parts.min()))
            t = (tb[i] + tb[i + 1]) / 2 + (tb[i + 1] - tb[i]) / 2 * ends_t
            x = (xb[j] + xb[j + 1]) / 2 + (xb[j + 1] - xb[j]) / 2 * ends_x
            lt, ls, lq = np.log2(t), np.log2(1 - t), np.log2(1 - x * x)
            e2 = np.array([t[0], t[1]])
            ld = np.log2(L0 * L0 * e2 ** 2 + rc * rc * (1 - e2) ** 2)
            if t[0] < t_mind < t[1]:

                ld = np.append(ld, math.log2(L0 * L0 * t_mind * t_mind + rc * rc * (1 - t_mind) ** 2))
            P = ex[pos]
            if len(P):
                P0, P1, P2, P3 = P[:, 0], P[:, 1], P[:, 2], P[:, 3]

                def F(f):
                    return (f(P0 * lt[0], P0 * lt[1]) + f(P1 * ls[0], P1 * ls[1]) + f(-P2 * ld.min(), -P2 * ld.max())
                            + f(P3 * lq[0], P3 * lq[1]))
                s['prefactor_log2_min'] = min(s['prefactor_log2_min'], float(F(np.minimum).min()))
                s['prefactor_log2_max'] = max(s['prefactor_log2_max'], float(F(np.maximum).max()))
    return s


def join_range_summaries(parts):

    added = ('components', 'violations')
    smallest = ('largest_value_min', 'err_coef_min', 'prefactor_log2_min', 'smallest_coefficient_part')
    return {key: (sum if key in added else min if key in smallest else max)(p[key] for p in parts) for key in parts[0]}


def require_ranges(s):

    require(s['violations'] == 0, "the cell polynomials' numbers are finite, coefficients vanish where the node values do, err_sum >= err_coef")
    require(2. ** -400 <= s['largest_value_min'] and s['largest_value_max'] <= 2. ** 400, "2^-400 <= largest node value <= 2^400")
    require(s['err_coef_min'] >= 2. ** -460, "every coefficient error bound is >= 2^-460")
    require(-900 <= s['prefactor_log2_min'] and s['prefactor_log2_max'] <= 900, "log2 of every prefactor at the extreme nodes lies in [-900, 900]")
