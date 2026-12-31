


import math
import time
from fractions import Fraction

import numpy as np
import torch

from ..arith.balls import Ball, Exact, FusedKernel
from ..arith.checks import require
from ..arith.fma_products import known_answer_fp64
from ..arith.precision import working_precision
from ..arith.residue_product import raise_if_fault
from ..orbit.box import node_symbols, rounded_rule, slot_values
from ..orbit.cell_grid import CellGrid, on_card
from ..orbit.defect_program import (DefectFormulas, LEAF_DEGREE, SHAPES, cell_batches,
                                    families_of, number_keys, slot_degrees, symbol)
from ..orbit.polynomials import ZERO, BoxPolynomial, count_degree, is_zero, join_degrees
from ..orbit.tables import PRECISION
from ..orbit.torus import deal_cells, roots_of_unity, shaped_symbol
from .field_algebra import advection_pair, gradient_square, gradient_transpose, square_norm

U = 2.0 ** -53
UP = 1 + 1e-9

TEST_SIDE = ('adjoints', 'pins', 'potentials', 'pressures')
ALL_SIDES = ('base_state', 'tangents') + TEST_SIDE
POTENTIAL_PARTS = ('Theta', 'Phi', 'flux_r', 'flux_theta')
COMPONENTS = ('plus', 'minus', 'z')

THETA, PHI, FLUX, REMAINDER, ROUNDING, GROWTH = 0, 1, 2, 3, 4, 5
VALUE, GRADIENT, SHARP, SHARP_ROUNDING = 6, 7, 8, 9
N_COLUMNS = 10
VALUES = [0, 3, 6]

PROGRAMS = {}


class AdjointFormulas(DefectFormulas):



    def slots(self, kind):
        r2 = self.r_inv * self.r_inv
        q, q_inv, x, r_inv, ik = self.q, self.q_inv, self.x, self.r_inv, self.ik
        out = {}
        if kind[0] == 'U':
            w0 = Exact(Fraction(kind[1:]))
            kk = symbol('kk', 'k') if self.with_k else ZERO
            for c, comp in enumerate(COMPONENTS):
                theta = self.jets('Theta_' + comp)
                phi = self.jets('Phi_' + comp)
                flr = self.jets('flux_r_' + comp)
                flt = self.jets('flux_theta_' + comp)
                order = kk + (1, -1, 0)[c]
                lateral = c < 2
                if lateral:
                    m2 = 1 - order * order if self.with_k else ZERO
                else:
                    m2 = -(order * order)

                def laplacian(f):

                    s = f[2][0] + f[1][0] + q * f[0][2]
                    s = s - (4 if lateral else 2) * (x * f[0][1])
                    s = s - (2 * f[0][0] if lateral else ZERO)
                    s = s + m2 * (q_inv * f[0][0])
                    return r2 * s

                div = (flr[1][0] + 2 * flr[0][0] - q * flt[0][1]
                       + (3 if lateral else 2) * (x * flt[0][0]))
                out[c] = laplacian(theta) + w0 * laplacian(phi) - r_inv * div
                out[3 + c] = theta[0][0]
                out[6 + c] = phi[1][0]
                out[9 + c] = q * phi[0][1] - x * phi[0][0] if lateral else phi[0][1]
                out[12 + c] = order * phi[0][0] if lateral else order * (q_inv * phi[0][0])
                out[15 + c] = flr[0][0]
                out[18 + c] = flt[0][0]
        else:
            curl_curl = [ZERO, ZERO, ZERO]
            if any(sig[0] != 'pressure' for sig in self.signatures):
                a, b, c, dlam = self.spherical()

                w1 = -self.dx_q(c, 0, 1) - ik * b[0][0]
                w2 = ik * (q_inv * a[0][0]) - c[1][0] - c[0][0]
                w3 = b[1][0] + b[0][0] + a[0][1]
                if kind != 'X':
                    for i, f in enumerate((a, b, c)):
                        out[3 * i] = f[0][0]
                        out[3 * i + 1] = f[1][0]
                        out[3 * i + 2] = f[0][1]
                    for i, f in enumerate((a, b, c)):
                        out[9 + i] = ik * f[0][0]
                if kind == 'W':
                    out[12] = w1
                    out[13] = w2
                    out[14] = w3
                    out[15] = ik * (q_inv * a[0][0])
                else:
                    w1_x = -self.dx_q(c, 0, 2) - ik * b[0][1]
                    Dw2 = ik * (q_inv * a[1][0]) - c[2][0] - c[1][0]
                    Dw3 = b[2][0] + b[1][0] + a[1][1]
                    w3_x = b[1][1] + b[0][1] + a[0][2]

                    curl_curl = [r2 * v for v in (
                        -(q * w3_x - (2 * x) * w3) - ik * w2,
                        ik * (q_inv * w1) - Dw3,
                        Dw2 + w1_x)]
                    if kind == 'AL':

                        for i, f in enumerate((a, b, c)):
                            curl_curl[i] = curl_curl[i] - dlam[i] - f[0][0] * Fraction(1, 2)
            if kind == 'AL':
                pr = self.jets('pressure')
                grad_p = (pr[1][0], -pr[0][1], ik * (q_inv * pr[0][0]))
                for i in range(3):
                    curl_curl[i] = curl_curl[i] + r_inv * grad_p[i]
            if kind != 'W':
                for i in range(3):
                    out[12 + i] = curl_curl[i]
        return [(slot, power, coefficient)
                for slot, expr in out.items()
                for power, coefficient in BoxPolynomial.of(expr).terms.items()]


def potential_batches(grid, fields):

    families = families_of(grid, fields)
    groups = []
    for with_k in (1, 0):
        here = {sig: (m, grid.locate(sig[1], 't')[0], grid.locate(sig[2], 'x')[0])
                for sig, m in families.items() if sig[5] == with_k}
        active = np.logical_or.reduce([m['active'][mu, nu] for m, mu, nu in here.values()]
                                      + [np.zeros(len(grid.keys), dtype=bool)])
        if not active.any():
            continue
        members = [[(fi, G, mu, nu) for fi, G, on in m['members'] if on[mu, nu]]
                   for m, mu, nu in here.values()]
        fam_deg = tuple((max(int(m['degrees'][0, mu, nu]), 3),
                         max(int(m['degrees'][1, mu, nu]), 3),
                         m['t_order'])
                        for m, mu, nu in here.values())
        groups.append(dict(with_k=with_k, key_cols=np.nonzero(active)[0],
                            signatures=list(here), members=members,
                            n_fields=len(fields), velocity=True, fam_deg=fam_deg))
    return groups


def _program(b, kind, mv, chi_class):

    key = (b['with_k'], tuple(sig[0] for sig in b['signatures']), kind, mv, chi_class)
    if key not in PROGRAMS:
        slots = AdjointFormulas(b['with_k'], b['signatures'], mv, chi_class).slots(kind)
        require(all(v.complex_ and power == () for _, power, v in slots),
                'every slot is complex and free of kappa')
        kernel = (FusedKernel([Ball('to_complex', (v,), True, SHAPES['J']) for _, _, v in slots])
                  if slots else None)
        wanted = {}
        for sy in (kernel.symbols if kernel is not None else ()):
            if sy[0] == 'J':
                wanted.setdefault(sy[1], {}).setdefault(sy[3], []).append(sy[2])
        jets = {family: {o: tuple(sorted(orders[o])) for o in sorted(orders)}
                for family, orders in wanted.items()}
        PROGRAMS[key] = (kernel, slots, jets, {})
    return PROGRAMS[key]


def _max_abs_keys(grid, cols):

    return np.abs(grid.keys[cols]).max(axis=0, initial=0)


def plan_slots(grid, fields, kind, mv=False):

    if kind.startswith('U'):
        groups = potential_batches(grid, fields)
    else:
        groups = sorted(cell_batches(grid, fields, kind), key=lambda b: not b['velocity'])
    programs, degrees = [], {}
    for b in groups:
        P = _program(b, kind, mv, grid.chi_class[grid.i])
        programs.append(P)
        fam_signatures, fd = b['signatures'], b['fam_deg']
        if kind.startswith('U') and grid.at_ends[1]:

            gain = [min(F['families'][sig].order_one for F in fields if sig in F['families'])
                    for sig in fam_signatures]
            gain = [min(g, d[0]) for g, d in zip(gain, fd)]
            fam_signatures = [sig[:3] + ((sig[3][0], sig[3][1] + g),) + sig[4:]
                              for sig, g in zip(fam_signatures, gain)]
            fd = tuple((d[0] - g,) + tuple(d[1:]) for d, g in zip(fd, gain))
        for (slot, _, _), degree in zip(P[1], slot_degrees(grid, P, fam_signatures, fd)):
            degrees[slot] = join_degrees(degrees.get(slot), degree)
    empty = np.zeros(0, dtype=np.int64)
    vel_keys = np.concatenate([b['key_cols'] for b in groups if b['velocity']] + [empty])
    all_keys = np.concatenate([b['key_cols'] for b in groups] + [empty])
    require(len(np.unique(all_keys)) == len(all_keys), 'each key in one batch')
    return {'key_groups': groups, 'programs': programs, 'slot_deg': degrees,
            'vel_keys': vel_keys, 'all_keys': all_keys,
            'vel_jmax': _max_abs_keys(grid, vel_keys), 'all_jmax': _max_abs_keys(grid, all_keys),
            'n_fields': len(fields)}


def amplitudes(grid, slot_plan, which, n_slots):


    which = list(which)
    restricted_groups = []
    for b in slot_plan['key_groups']:
        chosen = dict(b)
        chosen['n_fields'] = len(which)
        chosen['members'] = [[(which.index(t[0]),) + tuple(t[1:]) for t in row if t[0] in which]
                             for row in b['members']]
        restricted_groups.append(chosen)
    dims = (n_slots, len(which), grid.N[0] * grid.N[1], len(slot_plan['all_keys']))
    mid = torch.zeros(dims, dtype=torch.complex128, device='cuda')
    rad = torch.zeros(dims, dtype=torch.float64, device='cuda')
    values = slot_values(grid, dict(slot_plan, key_groups=restricted_groups))
    for (slot, _), pieces in values.items():
        for first, ball in pieces:
            cols = slice(first, first + ball[0].shape[2])
            mid[slot, :, :, cols] = ball[0].permute(1, 0, 2)
            rad[slot, :, :, cols] = (ball[1].abs() + ball[2]).permute(1, 0, 2)
    return mid, rad * (1 + 8 * U)


def twiddle(N, a, b):

    a = torch.as_tensor(a, device='cuda')
    b = torch.as_tensor(b, device='cuda')
    return roots_of_unity(N)[0][(a[:, None] * b[None]) % N]


def synthesis(mid, rad, keys, N12):


    N1, N2 = N12
    fields, nodes, nkeys = mid.shape
    if nkeys == 0:
        zero = torch.zeros((fields, nodes), dtype=torch.float64, device='cuda')
        return torch.zeros((fields, N1, nodes, N2), dtype=torch.float64, device='cuda'), zero, zero
    low, high = keys.min(0), keys.max(0)
    span1, span2 = (int(s) for s in high - low + 1)
    mult = on_card(2. - (keys == 0).all(1))
    grid2 = torch.zeros((span1, fields * nodes, span2), dtype=torch.complex128, device='cuda')
    grid2[on_card(keys[:, 0] - low[0]), :, on_card(keys[:, 1] - low[1])] = \
        (mid * mult).reshape(fields * nodes, nkeys).t()
    half = (grid2.view(-1, span2) @ twiddle(N2, np.arange(low[1], high[1] + 1), np.arange(N2))).view(span1, -1)
    del grid2
    E = twiddle(N1, np.arange(N1), np.arange(low[0], high[0] + 1))
    samples = torch.cat([E.real, -E.imag], 1) @ torch.cat([half.real, half.imag], 0)
    A0 = (mid.abs() * mult).sum(-1) * UP

    e = ((rad * mult).sum(-1) + (((4 * span2 + 4 * span1 + 40) * 1.1) * U) * A0) * UP
    return samples.view(N1, fields, nodes, N2).permute(1, 0, 2, 3), A0 + e, e


def plan_cell(grid, D):


    mv = 'ball' if grid.chi_class[grid.i] else False
    p = {}
    p['base_state'] = plan_slots(grid, [D['base_state']], 'W', mv)
    p['tangents'] = plan_slots(grid, D['tangents'], 'W', mv)
    p['adjoints'] = plan_slots(grid, D['adjoints'], 'AL')
    p['pins'] = plan_slots(grid, D['pins'], 'X')
    p['potentials'] = plan_slots(grid, D['potentials'], 'U' + str(D['w0']))
    p['pressures'] = plan_slots(grid, D['potential_pressures'], 'AL')
    if grid.chi_class[grid.i]:
        used = [grid.keys[p[s]['all_keys']] for s in TEST_SIDE]
        require(all(((j[:, 0] - j[:, 1]) == 0).all() for j in used),
                'beyond R_m only keys with w = 0 occur')
    if not any(p[s]['slot_deg'] for s in TEST_SIDE):
        return None

    xs, qs = shaped_symbol('x'), shaped_symbol('q')
    rinv = shaped_symbol('r').inv()

    def V(side, i):
        return shaped_symbol(('V', side, i), (3, 5)) if i in p[side]['slot_deg'] else ZERO

    def leaf_degree(y):
        return p[y[1]]['slot_deg'][y[2]] if y[0] == 'V' else LEAF_DEGREE[y[0]]

    def degree_of(e):
        return None if is_zero(e) else count_degree(e, leaf_degree, {})

    def sq(v):
        return v * v

    z = [V('adjoints', i) for i in range(15)]
    u = [V('potentials', i) for i in range(21)]
    t = [V('tangents', i) for i in range(16)]
    base = [V('base_state', i) for i in range(16)]

    nonlinear = [rinv * (a + b) for a, b in zip(advection_pair(base, z, xs, qs),
                                                 advection_pair(t, z, xs, qs))]
    G = [nonlinear[i] + z[12 + i] + V('pins', 12 + i) + V('pressures', 12 + i) + z[3 * i]
         for i in range(3)]
    rs = shaped_symbol('r')
    integrands = {
        'remainder': rs * rs * (qs * sq(G[0] + xs * G[1] + G[2] + u[0] + u[1])
                                + sq(xs * G[0] - qs * G[1] + u[2])),
        'theta': qs * sq(u[3] + u[4]) + sq(u[5]),
        'phi': rinv * rinv * (qs * sq(u[6] + u[7]) + sq(u[9] + u[10] + u[12] + u[13])
                              + sq(u[8]) + qs * sq(u[11] + u[14])),
        'flux': qs * sq(u[15] + u[16]) + sq(qs * (u[18] + u[19])) + sq(u[17]) + qs * sq(u[20]),
        'value': square_norm(t, qs) * square_norm(z, qs),
        'gradient': gradient_square(t, xs, qs) * square_norm(z, qs),
    }
    if D.get('n_sharp'):
        h = gradient_transpose(t, [z[0], z[3], z[6]], xs, qs)
        integrands['sharp'] = qs * sq(h[0] + xs * h[1] + h[2]) + sq(xs * h[0] - qs * h[1])
    int_deg = {}
    for name, e in integrands.items():
        d = degree_of(e)
        if d is not None:
            int_deg[name] = d

    jmax = np.maximum(p['base_state']['vel_jmax'], p['tangents']['vel_jmax']) + p['adjoints']['vel_jmax']
    for s in TEST_SIDE:
        jmax = np.maximum(jmax, p[s]['all_jmax'])
    nodes = rounded_rule(grid, [max(grid.weight_rule(d)[2][n] for d in int_deg.values())
                                for n in (0, 1)])
    p['int_deg'] = int_deg
    p['jmax'] = jmax
    p['torus'] = tuple(int(2 * v + 1) for v in jmax)
    p['nodes'] = nodes
    p['cost'] = nodes[0] * nodes[1] * p['torus'][0] * p['torus'][1] + 3e7
    return p





def cell_bounds(grid, p, D, S, memory):

    wts = {name: grid.weights(degree)[0] for name, degree in p['int_deg'].items()}
    if grid.dry:
        for side in ALL_SIDES:
            slot_values(grid, p[side])
        return

    nn = grid.N[0] * grid.N[1]
    N1, N2 = p['torus']
    NS = N1 * N2
    J1, J2 = (int(v) for v in p['jmax'])
    sym = node_symbols(grid)
    xs, qs, rs = (sym[name,].args[0].reshape(-1) for name in ('x', 'q', 'r'))
    dev = xs.device
    for name, w in wts.items():

        wts[name] = (w.args[0] + w.args[1].abs() + w.args[2]).reshape(-1) * UP
    require(all(bool((w >= 0).all()) for w in wts.values()), 'the weights of the rule are non-negative')

    def at(v, a, e):
        return v[a:e].reshape(1, e - a, 1)

    def keys_of(side, which='all_keys'):
        return grid.keys[p[side][which]]

    def integers(lo, hi):
        return on_card(np.arange(lo, hi))

    n_adj, n_tan = len(D['adjoints']), len(D['tangents'])


    half = np.array([(h1, h2) for h1 in range(-J1, J1 + 1) for h2 in range(-J2, J2 + 1)
                     if h1 + h2 > 0 or (h1 + h2 == 0 and h1 >= 0)], dtype=np.int64).reshape(-1, 2)
    rows = len(half)
    row_of = np.full((2 * J1 + 1, 2 * J2 + 1), -1, dtype=np.int64)
    row_of[half[:, 0] + J1, half[:, 1] + J2] = np.arange(rows)

    def columns(side):
        ks = keys_of(side)
        v = row_of[ks[:, 0] + J1, ks[:, 1] + J2]
        require(bool((v >= 0).all()), 'every key of the cell lies on the half torus')
        return on_card(v, torch.int64)

    h1, h2 = half[:, 0], half[:, 1]
    negative = h2 < 0

    source = (on_card(np.where(negative, -h1 + J1, h1 + J1)), on_card(np.abs(h2)))
    negative_card = on_card(negative)
    order = (h1 + h2) * grid.m
    mult = 2.0 - (half == 0).all(1)
    hardy_w = on_card(np.stack((mult / 2 / (np.abs(order + 1) + 0.5) ** 2,
                                mult / 2 / (np.abs(order - 1) + 0.5) ** 2,
                                mult / (np.abs(order) + 0.5) ** 2)))

    back2 = torch.view_as_real(twiddle(N2, integers(0, N2), -integers(0, J2 + 1))).reshape(N2, -1) / N2
    back1 = twiddle(N1, -integers(-J1, J1 + 1), integers(0, N1)) / N1

    gA = ((N2 + 8) * N2 ** 0.5 + (2 * N1 + 8) * 2 * N1 ** 0.5 + 60) * 1.1 * U

    def analysis(F):

        Y = torch.view_as_complex((F.reshape(-1, N2) @ back2).view(N1, -1, 2))
        Y = (back1 @ Y).view(2 * J1 + 1, -1, J2 + 1)[source[0], :, source[1]].t()
        return torch.where(negative_card, Y.conj(), Y)

    def hardy(G, R, a, e, pot=None, hw=hardy_w, wt=None):

        xa, qa = xs[a:e, None], qs[a:e, None]
        head = G[0] + xa * G[1]
        cart = torch.stack((head + 1j * G[2], head - 1j * G[2], xa * G[0] - qa * G[1]))
        R = (R.sum(0) + (16 * U) * G.abs().sum(0)).repeat(3, 1, 1)
        if pot:
            cart[:, :, pot[2]] += pot[0]
            R[:, :, pot[2]] += pot[1] + (4 * U) * pot[0].abs()
        cart = (((cart.abs() * (1 + 8 * U) + R) ** 2) * hw[:, None]).sum(-1)
        weight = rs[a:e] ** 2 * wts['remainder'][a:e] if wt is None else wt[a:e]
        return ((qs[a:e] * (cart[0] + cart[1]) + cart[2]) * weight).sum()

    def chunks(per):
        step = max(16, int(memory / per))
        return [(a, min(nn, a + step)) for a in range(0, nn, step)]


    eV = None
    eE = torch.zeros((2, nn), dtype=torch.float64, device=dev)
    if 'value' in wts:
        eV = torch.zeros((2, N1, nn, N2), dtype=torch.float64, device=dev)
        n_sharp = D.get('n_sharp', 0) if 'sharp' in wts else 0
        if n_sharp > 0:
            mid, rad = amplitudes(grid, p['adjoints'], range(n_sharp), 15)
            nv = len(p['adjoints']['vel_keys'])
            zeta_samples = [synthesis(mid[0:7:3, j, :, :nv], rad[0:7:3, j, :, :nv],
                                      keys_of('adjoints', 'vel_keys'), (N1, N2)) for j in range(n_sharp)]
            del mid, rad
            diag = integers(0, min(J1, J2) + 1)
            diag2 = torch.view_as_real(twiddle(N2, integers(0, N2), diag)).reshape(N2, -1) / N2
            diag1 = twiddle(N1, integers(0, N1), -diag)[:, None] / N1
            mult0 = 2.0 - (np.arange(min(J1, J2) + 1) == 0)
            h0 = on_card(np.stack((mult0 / 4.5, mult0 / 4.5, mult0 * 4)) * UP)

            def analysis_diagonal(y):

                Y = torch.view_as_complex((y.reshape(-1, N2) @ diag2).view(N1, -1, len(diag), 2))
                return (Y * diag1).sum(0)

        for i in range(n_tan):
            mid, rad = amplitudes(grid, p['tangents'], [i], 16)
            mid, rad = mid[:, 0], rad[:, 0]
            rho_i = float(D['rho'][i]) * UP
            for a, e in chunks(NS * 8 * 52):
                smp, A, err = synthesis(mid[:, a:e], rad[:, a:e], keys_of('tangents'), (N1, N2))
                xa, qa = at(xs, a, e), at(qs, a, e)
                for j in range(n_sharp):
                    fz, Az, ez = zeta_samples[j]
                    G = torch.stack([analysis_diagonal(y)
                                     for y in gradient_transpose(smp, fz[:, :, a:e], xa, qa)])
                    S[j, SHARP] += rho_i * hardy(G, torch.zeros_like(G.real), a, e, None, h0, wts['sharp'])
                    Az_a, ez_a, A_a = Az[:, a:e].sum(0), ez[:, a:e].sum(0), A.sum(0)
                    S[j, SHARP_ROUNDING] += rho_i * (12 * (Az_a * err.sum(0) + ez_a * A_a
                                                           + (2 * gA + 40 * U) * Az_a * A_a) ** 2
                                                     * wts['sharp'][a:e]).sum()
                y = torch.stack((square_norm(smp, qa), gradient_square(smp, xa, qa))) * rho_i
                err = (4 * (err + (30 * U) * A).sum(0)) ** 2 * rho_i
                eV[:, :, a:e] += y
                eE[:, a:e] += err
        if n_sharp > 0:
            del zeta_samples


    Wm, Wr = amplitudes(grid, p['base_state'], [0], 16)
    Wm, Wr = Wm[:, 0], Wr[:, 0]
    col_adj, col_pin, col_pot, col_pre = (columns(side) for side in TEST_SIDE)
    nv = len(p['adjoints']['vel_keys'])
    ka = keys_of('adjoints')
    weight_w = on_card(1.0 * (ka[:, 0] - ka[:, 1]))

    Xm = Xr = None
    if len(col_pin) > 0:
        mid, rad = amplitudes(grid, p['pins'], range(len(D['pins'])), 15)
        c = D['couplings']
        n_pins = len(D['pins'])
        Xm = torch.einsum('jl,slnk->jsnk', c + 0j, mid[12:])
        Xr = torch.einsum('jl,slnk->jsnk', c.abs(), rad[12:] + ((2 * n_pins + 12) * U) * mid[12:].abs()) * UP
        del mid, rad

    kp = keys_of('potentials')
    pair_p = on_card(2.0 - (kp == 0).all(1))
    group = max(1, int(memory / (nn * 24 * 3 * (15 * len(col_adj) + 21 * len(col_pot) + 15 * len(col_pre) + 1))))

    for g0 in range(0, n_adj, group):
        js = list(range(g0, min(n_adj, g0 + group)))
        adj_mid, adj_rad = amplitudes(grid, p['adjoints'], js, 15)
        pot = {}
        for b0 in range(0, len(js), group):
            ns = js[b0:b0 + group]
            mid, rad = amplitudes(grid, p['potentials'], ns, 21)
            mp, rp = amplitudes(grid, p['pressures'], ns, 15)
            for c, n in enumerate(ns):
                pot[n] = (mid[:3, c].clone(), rad[:3, c].clone(), mp[12:, c].clone(), rp[12:, c].clone())
            sq = (((mid.abs() * (1 + 4 * U) + rad) ** 2) * pair_p).sum(-1)
            del mid, rad, mp, rp

            theta2 = qs * (sq[3] + sq[4]) / 2 + sq[5]
            phi2 = ((qs * (sq[6] + sq[7]) + sq[9] + sq[10] + sq[12] + sq[13]) / 2 + sq[8]
                    + qs * (sq[11] + sq[14])) / rs ** 2
            flux2 = (qs * (sq[15] + sq[16]) + qs * qs * (sq[18] + sq[19])) / 2 + sq[17] + qs * sq[20]
            for column, name, v in ((THETA, 'theta', theta2), (PHI, 'phi', phi2), (FLUX, 'flux', flux2)):
                if name in wts:
                    S[ns, column] += (v * wts[name]).sum(-1)

        for a, e in chunks(NS * 8 * 60):
            xa, qa, ra = at(xs, a, e), at(qs, a, e), at(rs, a, e)
            fw, Aw, ew = synthesis(Wm[:15, a:e], Wr[:15, a:e], keys_of('base_state'), (N1, N2))
            for j in js:
                zm, zr = adj_mid[:, j - g0, a:e], adj_rad[:, j - g0, a:e]
                smp, A, err = synthesis(zm[:12, :, :nv], zr[:12, :, :nv], keys_of('adjoints', 'vel_keys'), (N1, N2))


                G = torch.zeros((3, e - a, rows), dtype=torch.complex128, device=dev)
                R = torch.zeros((3, e - a, rows), dtype=torch.float64, device=dev)
                G[:, :, col_adj] = zm[VALUES] * weight_w
                R[:, :, col_adj] = (zr[VALUES] + (2 * U) * zm[VALUES].abs()) * weight_w.abs()
                S[j, GROWTH] += hardy(G, R, a, e)

                if eV is not None:
                    y = (square_norm(smp, qa) * (1 + 1e-6)
                         + 1.1e6 * ((2 * (err + (10 * U) * A)[VALUES].sum(0)) ** 2)[None, :, None])
                    for c, column, name in ((0, VALUE, 'value'), (1, GRADIENT, 'gradient')):
                        pair = (eV[c, :, a:e] * (1 + 1e-6) + 1.1e6 * eE[c, a:e][None, :, None]) * y
                        S[j, column] += (pair.sum((0, 2)) / NS * wts[name][a:e]).sum()


                G = torch.stack([analysis(y / ra) for y in advection_pair(fw, smp, xa, qa)])
                R = torch.zeros(G.shape, dtype=torch.float64, device=dev)
                Av, Aa, ev, ea = A[VALUES].sum(0), A.sum(0), err[VALUES].sum(0), err.sum(0)
                Bv, Ba, dv, da = Aw[VALUES].sum(0), Aw.sum(0), ew[VALUES].sum(0), ew.sum(0)
                AN = Av * Ba + Bv * Aa
                S[j, ROUNDING] += (12 * (Av * da + ev * Ba + Bv * ea + dv * Aa + (gA + 40 * U) * AN) ** 2
                                   * wts['remainder'][a:e]).sum()

                def add(cols, m, rr):
                    G.index_add_(2, cols, m)
                    R.index_add_(2, cols, rr + (8 * U) * m.abs())

                add(col_adj, zm[12:], zr[12:])
                if Xm is not None:
                    add(col_pin, -Xm[j, :, a:e], Xr[j, :, a:e])
                add(col_pre, pot[j][2][:, a:e], pot[j][3][:, a:e])
                S[j, REMAINDER] += hardy(G, R, a, e, (pot[j][0][:, a:e], pot[j][1][:, a:e], col_pot))
        del adj_mid, adj_rad, pot

    raise_if_fault()


def cover(parts):

    first = parts[0]
    seen = [tuple(c) for P in parts for c in P['cells']]
    all_cells = {(i, j) for i in range(len(first['t_breaks']) - 1) for j in range(len(first['x_breaks']) - 1)}
    require(all(list(P['t_breaks']) == list(first['t_breaks']) and list(P['x_breaks']) == list(first['x_breaks'])
                for P in parts)
            and len(set(seen)) == len(seen) and set(seen) == all_cells,
            'every cell of the grid in exactly one part')


def with_memory_retry(f, S, memory):

    for _ in range(60):
        try:
            fresh = {k: torch.zeros_like(v) for k, v in S.items()} if isinstance(S, dict) else torch.zeros_like(S)
            f(fresh, memory)
            return fresh
        except torch.OutOfMemoryError:
            torch.cuda.empty_cache()
            time.sleep(2)
            memory = max(memory / 2, 3e8)
    raise MemoryError('a cell does not fit on the card')


def _longer(cell_plan):
    return tuple(n + 3 for n in cell_plan['nodes'])


def prepare(D, part=(0, 1), nodes_per_worker=8, extra=0, recheck=0):

    with working_precision(PRECISION):
        require(4 <= nodes_per_worker <= 64 and extra >= 0 and recheck >= 0, 'options of the adjoint stage')
        known_answer_fp64()
        fields = ([D['base_state']] + D['tangents'] + D['adjoints'] + D['pins'] + D['potentials']
                  + D['potential_pressures'])
        grid = CellGrid(D['base_state']['par'], fields, D['chi'], 1.5, nodes_per_worker, 4)
        number_keys(grid, fields)
        D.setdefault('rho', D.get('radius'))
        if 'kappa_bound' in D:
            bound = D['kappa_bound']
        else:
            bound = sum(abs(b) * r for b, r in zip(D['dbeta'], D['radius']))
        grid.kappa_bound = float(bound) * UP
        require(D['chi'] or grid.kappa_bound == 0, 'a growth of beta needs the cut-off chi_m')
        D['couplings'] = on_card(np.asarray(D['couplings'], dtype=np.float64).reshape(len(D['adjoints']), -1))

        plans = {(i, j): plan_cell(grid.at_cell(i, j), D)
                 for i in range(len(grid.t_cells)) for j in range(len(grid.x_cells))}
        cost = {}
        for (i, j), p in plans.items():
            cost[(i, j % 4)] = cost.get((i, j % 4), 0) + (0 if p is None else p['cost'])
        owner = deal_cells(cost, part[1])
        own = [c for c in plans if owner[(c[0], c[1] % 4)] == part[0]]
        busy = [c for c in own if plans[c] is not None]
        for c in busy:
            plans[c]['nodes'] = tuple(n + extra for n in plans[c]['nodes'])
            cell_bounds(grid.at_cell(*c, plans[c]['nodes']), plans[c], D, None, None)


        last_t, last_x = len(grid.t_cells) - 1, len(grid.x_cells) - 1
        corners = [c for c in busy if c[0] in (0, last_t) and c[1] in (0, last_x)]
        longer = set(busy[::recheck] + corners) if recheck else set()
        for c in sorted(longer):
            cell_bounds(grid.at_cell(*c, _longer(plans[c])), plans[c], D, None, None)
        grid.fill()
        return dict(grid=grid, plans=plans, cells=own, busy=busy, rechecked=longer)


def evaluate(prepared, D, memory=3e9):

    with working_precision(PRECISION):
        require(D.get('n_sharp', 0) <= len(D['adjoints']), 'the sharper bound only for adjoints that exist')
        grid, plans, longer = prepared['grid'], prepared['plans'], prepared['rechecked']
        S = torch.zeros((len(D['potentials']), N_COLUMNS), dtype=torch.float64, device='cuda')
        last = None
        for c in prepared['busy']:
            if c[0] != last:
                last = c[0]
                grid.cache = {k: v for k, v in grid.cache.items()
                              if not (isinstance(k[0], tuple) and k[0][0] == 't')}

            def on_rule(S_, m_, c=c):
                cell_bounds(grid.at_cell(*c, plans[c]['nodes']), plans[c], D, S_, m_)

            S1 = with_memory_retry(on_rule, S, memory)
            S += S1
            if c in longer:
                p3 = dict(plans[c], torus=tuple(v + 2 for v in plans[c]['torus']))

                def on_longer_rule(S_, m_, c=c, p3=p3):
                    cell_bounds(grid.at_cell(*c, _longer(plans[c])), p3, D, S_, m_)

                S2 = with_memory_retry(on_longer_rule, S, memory)
                cols = [THETA, PHI, FLUX, REMAINDER, GROWTH, VALUE, GRADIENT, SHARP]
                one, two = torch.sqrt(S1[:, cols]), torch.sqrt(S2[:, cols])
                allowance = torch.sqrt(S1[:, ROUNDING:ROUNDING + 1] + S2[:, ROUNDING:ROUNDING + 1]
                                       + S1[:, SHARP_ROUNDING:] + S2[:, SHARP_ROUNDING:])
                require(bool(((one - two).abs() <= 1e-6 * (one + two) + 10 * allowance + 1e-14).all()),
                        'the counted degrees: a longer rule gives the same sums on cell ' + str(c))
        return dict(S=S.cpu().numpy(), n_rechecked=len(longer), cells=prepared['cells'], n_cells=len(plans),
                    t_breaks=grid.t_breaks, x_breaks=grid.x_breaks)


def run(D, *, part=(0, 1), memory=3e9, nodes_per_worker=8, extra=0, recheck=0):
    return evaluate(prepare(D, part=part, nodes_per_worker=nodes_per_worker, extra=extra, recheck=recheck),
                    D, memory)


def dual_norm_bounds(parts, D):

    cover(parts)
    n_adj = len(D['adjoints'])
    require(all(np.shape(P['S']) == (n_adj, N_COLUMNS) and bool(np.isfinite(P['S']).all())
                and bool((np.asarray(P['S']) >= 0).all()) for P in parts),
            'the sums of every part are finite and non-negative')
    S = sum(P['S'] for P in parts)

    N = np.sqrt(4 * math.pi * S * (1 + 1e-6))
    w0 = float(D['w0'])
    rho = D.get('rho', D['radius'])
    lin = w0 * N[:, PHI] + N[:, FLUX] + N[:, REMAINDER] + N[:, ROUNDING]
    base = np.sqrt(N[:, THETA] ** 2 + lin ** 2 / w0) * UP
    spread = math.sqrt(sum(float(D['radius'][i] ** 2 / rho[i]) for i in range(len(D['radius']))))
    shift = sum(abs(float(b * r)) for b, r in zip(D['dbeta'], D['radius'])) / 2
    out = []
    for j in range(n_adj):
        grad = 2 * N[j, GRADIENT]
        if j < D.get('n_sharp', 0):
            grad = min(grad, math.hypot(N[j, SHARP] + N[j, SHARP_ROUNDING], N[j, GRADIENT] / (D['m'] - 0.5)))
        box = (spread * (N[j, VALUE] + grad) + shift * N[j, GROWTH]) / math.sqrt(w0)
        out.append(dict(delta=(base[j] + box) * UP, base_state=base[j], box=box))
    return out, N, base
