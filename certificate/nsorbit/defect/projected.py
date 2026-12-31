









from fractions import Fraction
from math import acos, asin, atan2, cos, hypot, log, pi, sin, sqrt, tan

import numpy as np
import torch
from flint import arb, arb_mat

from ..arith.balls import Ball, IntegerOperand, ball_product
from ..arith.checks import require
from ..arith.precision import working_precision
from ..arith.residue_product import moduli_plan
from ..orbit import cell_grid, defect_program, torus
from ..orbit.cell_grid import on_card
from ..orbit.tables import PRECISION, gauss_legendre_01

U = 2.0 ** -53
UP = 1 + 1e-9
RHO_RULE = (1.3, 1.6, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48)
TOL = 1e-12
PHASE_TURN = 50.0
RING_SPLIT = 30.0
BATCH = 1500
SQUARED_SUMS = ('fit_residual2', 'other_rows2', 'unfitted2', 'torus_error2')


def twice_off_mean(j, l):

    return 1 if (j, l) == (0, 0) else 2


def legendre(z, n):

    p = [torch.ones_like(z), z]
    for k in range(1, n):
        p.append(((2 * k + 1) * z * p[k] - k * p[k - 1]) / (k + 1))
    return torch.stack(p[:n + 1], -1)


_GAUSS_RULES = {}


def gauss_on_card(N):

    if N not in _GAUSS_RULES:
        y, c = gauss_legendre_01(N)
        with working_precision(PRECISION):
            nodes = [float(((2 * v) - 1).mid()) for v in y]
            weights = [float((2 * v).mid()) for v in c]
        _GAUSS_RULES[N] = (on_card(nodes), on_card(weights))
    return _GAUSS_RULES[N]




def edge(kind, value, theta):

    if kind == 0:
        return value
    if kind == 1:
        sn = sin(theta)
        return value / sn if sn > 0 else np.inf
    cs = cos(theta)
    return value / cs if cs > 1e-15 else np.inf


def ring_pieces(ring, box, inner, outer, angles, found, touch, drop):


    rho0, rho1, z0, z1 = box[:, 0], box[:, 1], box[:, 2], box[:, 3]
    near = np.hypot(rho0, z0)
    far = np.hypot(rho1, z1)
    first_angle = np.arctan2(rho0, z1)
    last_angle = np.arctan2(rho1, z0)
    for j in range(len(angles) - 1):
        lo_c, hi_c = angles[j + 1], angles[j]
        hits = np.where((near <= outer * (1 + 1e-12)) & (far >= inner * (1 - 1e-12))
                        & (first_angle <= hi_c + 1e-12) & (last_angle >= lo_c - 1e-12))[0]
        touch[(ring, j)] = np.union1d(touch.get((ring, j), hits), hits)
        for K in hits:

            marks = {lo_c, hi_c, first_angle[K], last_angle[K], atan2(rho0[K], z0[K]), atan2(rho1[K], z1[K])}
            for radius in (inner, outer):
                for v in (rho0[K], rho1[K]):
                    if 0 < v < radius < np.inf:
                        marks.add(asin(v / radius))
            for radius in (inner, outer):
                for v in (z0[K], z1[K]):
                    if 0 < v < radius < np.inf:
                        marks.add(acos(v / radius))
            start = max(lo_c, first_angle[K])
            stop = min(hi_c, last_angle[K])
            marks = sorted(v for v in marks if start <= v <= stop)
            below = [(0, inner)] + ([(1, rho0[K])] if rho0[K] > 0 else []) + ([(2, z0[K])] if z0[K] > 0 else [])
            above = ([(0, outer)] if outer < np.inf else []) + [(1, rho1[K]), (2, z1[K])]
            margin = TOL * far[K]
            for th0, th1 in zip(marks, marks[1:]):
                if th1 - th0 < 1e-14:
                    continue
                centre = (th0 + th1) / 2
                lower = max(below, key=lambda side: edge(*side, centre))
                upper = min(above, key=lambda side: edge(*side, centre))
                ends = (th0, th1)
                kinds = (lower[0], upper[0])
                if edge(*upper, centre) <= edge(*lower, centre):

                    if not all(edge(*upper, e) <= edge(*lower, e) + margin for e in ends):
                        raise ArithmeticError('a piece empty at its middle is wide at an end')
                    gap = max(max(edge(*upper, e) - edge(*lower, e) for e in ends), 0.0)
                    tilt = 1 + (abs(tan(th1)) if 2 in kinds else 0)
                    tilt = tilt + (1 / abs(tan(th0)) if 1 in kinds else 0)
                    span = min(outer - inner, 2 * max(rho1[K] - rho0[K], z1[K] - z0[K]))
                    drop = max(drop, (gap + 64 * U * far[K] * tilt) * (th1 - th0) / span)
                    continue

                extremal = (all(edge(*lower, e) >= edge(*side, e) - margin for side in below for e in ends)
                            and all(edge(*upper, e) <= edge(*side, e) + margin for side in above for e in ends)
                            and all(edge(*upper, e) >= edge(*lower, e) - margin for e in ends))
                if not extremal:
                    raise ArithmeticError('the sides chosen for a piece are not the extremal ones')
                found.append((ring, j, K, th0, th1, lower[0], lower[1], upper[0], upper[1]))
    return drop


def cell_pieces(box, t_breaks, x_breaks, L0, splits):

    radii = [L0 * t / (1 - t) if t < 1 else np.inf for t in t_breaks]
    angles = np.arccos(np.array(x_breaks))
    reach = box.max() * 1.5
    found, touch, drop = [], {}, 0.0
    for i, count in enumerate(splits):
        r_in, r_out = radii[i], radii[i + 1]
        cuts = [r_in] + [r_in * (min(r_out, reach) / r_in) ** (k / count) for k in range(1, count)] + [r_out]
        if not all(a < b for a, b in zip(cuts, cuts[1:])):
            raise ArithmeticError('sub-rings out of order')
        for a, b in zip(cuts, cuts[1:]):
            drop = ring_pieces(i, box, a, b, angles, found, touch, drop)
    return np.array(found), touch, drop




def centre_half(lo, hi):
    return (lo + hi) / 2, (hi - lo) / 2


def reciprocal(z, r):

    room = z.abs() - r
    return 1 / z, r / (z.abs() * room), room <= 0


def bernstein_log(z, e):

    axis = ((z - 1).abs() + (z + 1).abs()) / 2 + e
    axis = axis.clamp(min=1)
    return torch.log(axis + torch.sqrt(axis * axis - 1))


def disc_product(x, ex, y, ey):

    return x * y, x.abs() * ey + y.abs() * ex + ex * ey


def log_majorant(P, geo, angle, lam, phase_cap, q, constants):


    a, ar = angle
    l, lr = lam
    L0, rc, beta = constants
    spread = ar * torch.cosh(a.imag.abs() + ar)
    sn = torch.sin(a)
    cs = torch.cos(a)

    def side(kind, value):
        inv, inv_err, pole = reciprocal(torch.where(kind == 1, sn, cs), spread)
        radius = torch.where(kind == 0, value + 0j, value * inv)
        radius_err = torch.where(kind == 0, 0 * inv_err, value * inv_err)
        return radius, radius_err, (kind != 0) & pole

    low, low_err, low_pole = side(P[:, 5:6], P[:, 6:7])
    high, high_err, high_pole = side(P[:, 7:8], P[:, 8:9])
    width = high - low
    width_err = low_err + high_err
    r = low + width * l
    r_err = low_err + width_err * (l.abs() + lr) + width.abs() * lr


    left_half = ~(r.real - r_err > -L0 / 2)
    off_strip = ((~(r.imag.abs() + r_err < rc * 0.9)).any(1, keepdim=True)
                 & (~(r.real - r_err > 0)).any(1, keepdim=True))
    at_pole = ~(((r - 1j * rc).abs() > r_err) & ((r + 1j * rc).abs() > r_err))
    bad = low_pole | high_pole | left_half | off_strip | at_pole

    inv_shift, inv_shift_err, shift_pole = reciprocal(r + L0, r_err)
    t = 1 - L0 * inv_shift
    t_err = L0 * inv_shift_err

    t_mid, t_half, x_mid, x_half, rho_mid, rho_half, z_mid, z_half, deg_t, deg_x = (
        geo[:, k:k + 1] for k in range(10))
    rho, rho_err = disc_product(r, r_err, sn, spread)
    z, z_err = disc_product(r, r_err, cs, spread)


    turn = (torch.angle(1 + 1j * r / rc) + torch.angle(1 - 1j * r / rc)).abs() * beta / 2
    turn = turn + r_err * beta * (r.abs() + r_err) / (((r - 1j * rc).abs() - r_err) * ((r + 1j * rc).abs() - r_err))
    trig = torch.maximum(sn.abs() + spread, cs.abs() + spread).clamp(min=1)

    total = deg_t * bernstein_log((t - t_mid) / t_half, t_err / t_half)
    total = total + deg_x * bernstein_log((cs - x_mid) / x_half, spread / x_half)
    total = total + q * (bernstein_log((rho - rho_mid) / rho_half, rho_err / rho_half)
                         + bernstein_log((z - z_mid) / z_half, z_err / z_half))
    total = total + phase_cap * turn
    size = (t.abs() + t_err) * 2 * trig * trig * (sn.abs() + spread) * (width.abs() + width_err) / 2
    total = total + torch.log(size) + 1e-6
    return torch.where(bad | shift_pole | ~torch.isfinite(total), np.inf, total).max(1).values


def piece_rules(P, geo, phase_cap, q, constants, log_target, n_arc=24, n_line=8):

    device = P.device
    n = P.shape[0]
    arc = (torch.arange(n_arc, dtype=torch.float64, device=device) + 0.5) * pi / n_arc
    line = (2 * torch.arange(n_line, dtype=torch.float64, device=device) + 1) / n_line - 1
    mid, half = centre_half(P[:, 3:4], P[:, 4:5])
    over_rho = (P[:, 5] == 1) | (P[:, 7] == 1)
    over_z = (P[:, 5] == 2) | (P[:, 7] == 2)
    counts, errors = [], []
    for variable in (0, 1):
        nodes = torch.full((n,), 1e9, dtype=torch.float64, device=device)
        error = torch.zeros(n, dtype=torch.float64, device=device)
        for rho in RHO_RULE:

            semi = (rho + 1 / rho) / 2
            ring = ((rho * torch.exp(1j * arc) + torch.exp(-1j * arc) / rho) / 2).repeat_interleave(n_line)[None]
            ring_r = semi * pi / (2 * n_arc) * UP
            real = (line.repeat(n_arc) + 0j)[None]
            real_r = UP / n_line
            if variable == 0:
                M = log_majorant(P, geo, (mid + half * real, half * real_r),
                                 ((1 + ring) / 2 + 0 * mid, ring_r / 2 + 0 * half), phase_cap, q, constants)
            else:
                M = log_majorant(P, geo, (mid + half * ring, half * ring_r),
                                 ((1 + real) / 2 + 0 * mid, real_r / 2 + 0 * half), phase_cap, q, constants)

                reach_lo = (mid - half * semi * UP)[:, 0]
                reach_hi = (mid + half * semi * UP)[:, 0]
                sin_pole = over_rho & ((reach_lo <= 0) | (reach_hi >= 3))
                cos_pole = over_z & ((reach_hi >= pi / 2 * (1 - 1e-12)) | (reach_lo <= -1.5))
                M = torch.where(sin_pole | cos_pole, np.inf, M)

            M = M + log(2 * 64 / 15 / (rho * rho - 1))
            need = ((M - log_target) / (2 * log(rho)) + 1).clamp(min=4, max=1e8)
            count = torch.ceil(need / 8) * 8
            smaller = count < nodes
            error = torch.where(smaller, M - 2 * (count - 1) * log(rho), error)
            nodes = torch.where(smaller, count, nodes)
        if nodes.max() > 200:
            raise ArithmeticError('no admissible ellipse for a piece')
        counts.append(nodes.long())
        errors.append(torch.exp(error) * UP)
    return counts[0], counts[1], (errors[0] + errors[1]) * half[:, 0]




def centre_harmonics(g, pc, rows, bits, memory):

    residues = moduli_plan(2 * bits, False)
    ordered = sorted(zip(pc['key_groups'], pc['programs']), key=lambda bp: not bp[0]['velocity'])
    slot_pieces = {}
    column = 0
    weights = g.weights(pc['int_deg'][()])[0]
    values = None
    for batch, program in ordered:
        values = defect_program.evaluate_batch(g, batch, program)
        if values:
            for (slot, power, _), parts in zip(program[1], values):
                slot_pieces.setdefault((slot, power), []).append((column, [p[:, 0] for p in parts]))
        column += len(batch['key_cols'])
    if g.dry:
        return None

    all_keys = [batch['key_cols'] for batch, _ in ordered]
    velocity_keys = [batch['key_cols'] for batch, _ in ordered if batch['velocity']]
    low_slots = [y for y in slot_pieces if y[0] < 12]
    high_slots = [y for y in slot_pieces if y[0] >= 12]
    samplers = []
    for names, keys in ((low_slots, velocity_keys), (high_slots, all_keys)):
        if names:
            samplers.append(torus.torus_samples(g, names, slot_pieces, np.concatenate(keys), pc['torus'], bits,
                                                residues))
    slot_pieces = values = None

    nt, nx = g.N
    n_nodes = nt * nx
    n_samples = pc['torus'][0] * pc['torus'][1]
    node_symbols = {(k,): g.node_ball(k).view(lambda a: a.expand(nt, nx, 1).reshape(-1, 1).contiguous())
                    for k in ('x', 'q', 'r')}
    per_node = (len(low_slots) + len(high_slots)) * (n_samples * 48 + column * (80 + 2 * residues.n_chan))
    chunk = max(128, int(memory / (per_node + 3 * n_samples * (24 + residues.n_chan))) // 128 * 128)


    N1, N2 = pc['torus'][:2]
    fourier = torus.torus_matrix(rows, N1, N2, mu=1.)

    def as_columns(a):
        return torch.view_as_real(a).reshape(n_samples, -1).t().contiguous()

    radii = fourier.args[2].repeat_interleave(2, 1).t().contiguous()
    analysis = IntegerOperand(Ball.leaf(as_columns(fourier.args[0]), as_columns(fourier.args[1]), radii),
                              bits, residues)

    mids = torch.zeros((3, n_nodes, len(rows)), dtype=torch.complex128, device='cuda')
    rads = torch.zeros((3, n_nodes, len(rows)), dtype=torch.float64, device='cuda')
    _, kernel, slot_of_component = pc['integrands'][()]
    sums = []
    for first in range(0, n_nodes, chunk):
        last = min(n_nodes, first + chunk)
        bind = {k: v[first:last] for k, v in node_symbols.items()}
        for sampler in samplers:
            bind.update({('V',) + y: v for y, v in sampler(first, last).items()})
        bind[('wt',)] = weights[first:last]
        components, partial = kernel.run((last - first, n_samples), {y: bind[y] for y in kernel.symbols})
        sums.append((('N', ()), partial[0], n_samples))
        for i, comp in zip(slot_of_component, components):
            hi, lo, rad = ball_product(IntegerOperand(Ball.leaf(*comp), bits, residues), analysis).evaluate().args
            mids[i, first:last] = torch.view_as_complex(hi.reshape(last - first, -1, 2).contiguous()) / n_samples
            rads[i, first:last] = (lo.abs() + rad).reshape(last - first, -1, 2).sum(2) / n_samples

    def upper(ball):

        hi, lo, rad = ball.args
        return (hi + lo.abs() + (rad if rad is not None else 0)).reshape(-1) * (1 + 8 * U)

    w = upper(weights)
    if not (w >= 0).all():
        raise ArithmeticError('a majorant weight is negative')
    wq = w * upper(node_symbols[('q',)])
    return mids, rads + 4 * U * mids.abs(), torch.stack([w, wq, wq]), sums, 0.0






def polar_geometry(P, t_breaks, x_breaks, box, rules):


    i, j, K = P[:, :3].T.astype(int)
    t_mesh = np.array(t_breaks)
    x_mesh = np.array(x_breaks)
    spans = ((t_mesh[i], t_mesh[i + 1]), (x_mesh[j], x_mesh[j + 1]),
             (box[K, 0], box[K, 1]), (box[K, 2], box[K, 3]))
    halves = []
    for lo, hi in spans:
        halves.extend(centre_half(lo, hi))
    degrees = [rules[c] for c in zip(i, j)]
    geo = np.c_[tuple(halves) + (degrees,)]
    return i, j, K, geo






def rounding_per_bound(P, geo, Rb, i, L0, rc, beta, q, wK, Nu, Nv):


    t_half, x_half, rho_mid, rho_half, z_mid, z_half, D_t, D_x = (
        geo[:, c] for c in (1, 3, 4, 5, 6, 7, 8, 9))
    r_far = torch.hypot(rho_mid + rho_half, z_mid + z_half)
    kind_low, kind_high = P[:, 5], P[:, 7]
    side_z = torch.logical_or(kind_low == 2, kind_high == 2)
    side_rho = torch.logical_or(kind_low == 1, kind_high == 1)

    theta_0, theta_1 = P[:, 3], P[:, 4]
    tilt = 1 + torch.where(side_z, torch.abs(theta_1.tan()), 0.) / 4
    cot_0 = 1 / torch.clamp(torch.abs(theta_0.tan()), min=1e-300)
    tilt = tilt + torch.where(side_rho, cot_0, 0.) / 4
    r_inner = torch.hypot(rho_mid - rho_half, z_mid - z_half)
    r_near = torch.maximum(on_card(Rb[i]), r_inner) * (1 - 1e-9)
    mu_t = r_far * L0 / (r_near + L0) ** 2
    nu = torch.minimum(r_far / torch.clamp(r_near, min=1e-30), r_far / (2 * rc))
    if q > 10:
        raise ArithmeticError('Legendre degree q > 10 on the cells K')
    radial_map = tilt * D_t * (D_t + 1) * 64 * U * (mu_t + 0.1) / t_half
    angular_map = D_x ** 2 * 16 * U / x_half
    box_map = tilt * q * (q + 1) * 66 * U * r_far / torch.minimum(rho_half, z_half)
    phases = tilt * wK * abs(beta) * 64 * U * (nu + 1 + torch.log1p(r_far / rc))
    sums = (Nu * Nv + 4 * (D_t ** 2 + D_x ** 2) + 400) * 4 * U
    kappa = radial_map + angular_map
    kappa = kappa + box_map
    kappa = kappa + phases
    kappa = kappa + sums
    return kappa, r_far, tilt


def require_allowance_conditions(c):

    require(c['kappa'] <= 5e-3, 'rounding allowance: kappa <= 5e-3')
    require(c['kappa'] <= 4e-8, 'rounding allowance: kappa <= 4e-8')
    require(c['tilt'] <= 1e3, 'rounding allowance: tilt <= 1e3')
    require(c['degree'] <= 1e3, 'rounding allowance: D_t, D_x <= 1e3')
    require(c['pieces_per_cell'] <= 4500, 'rounding allowance: at most 4500 pieces on a cell K')
    require(c['pieces_per_cell'] <= 2300, 'rounding allowance: at most 2300 pieces on a cell K')
    require(c['q'] <= 10, 'rounding allowance: q <= 10')


def require_underflow_conditions(c):

    require(c['L0'] <= 100, 'underflow: L0 <= 100')
    require(c['y_max'] <= 6e4, 'underflow: the cells K lie in |y| <= 6e4')
    require(c['h_min'] >= 0.625, 'underflow: h_rho, h_z >= 0.625')
    require(c['degree'] <= 60, 'underflow: D_t, D_x <= 60')
    require(1e-12 <= c['numbers_min'] and c['numbers_max'] <= 1e12,
            'underflow: the non-zero numbers of the meshes and the angles of the pieces lie in [1e-12, 1e12]')


def require_few_nodes(nodes_per_cell):
    require(float(np.max(nodes_per_cell, initial=0)) <= 1e9,
            'underflow: at most 1e9 nodes on the pieces of a cell K')






def fit_residual(V, refit, Rd, prefactor, sum_c, shift, D_t, D_x, shape):

    n_t, n_x, nP = shape

    ops = 8 * (D_t * D_t + D_x * D_x) + 100
    per_node = prefactor * sum_c.view(3, 1, 1, nP) * (shift + ops * U)
    gap = torch.abs(V - refit.reshape(3, n_t * n_x, nP)) * (1 + 8 * U) + Rd
    return gap + per_node.expand(3, n_t, n_x, nP).reshape(3, n_t * n_x, nP)






def projected_defect(F0, cells, l_proj, D_max, rot=True, bits=64, memory=4e9, part=(0, 1)):





    with working_precision(PRECISION):
        par = F0['par']
        L0 = float(par['L0'])
        rc = float(par['rc'])
        beta = abs(float(par['beta']))
        n_fields = 1
        g = cell_grid.CellGrid(par, [F0], None, 1.5, 8, 4)
        defect_program.number_keys(g, [F0])
        box, J, fac, q = cells['box'], cells['n_max'], cells['weight'], cells['q']
        card = on_card(np.zeros(1)).device


        Rb = np.array([L0 * t / (1 - t) if t < 1 else np.inf for t in g.t_breaks])
        clipped = np.minimum(Rb, box.max() * 1.5) / rc
        turn = np.maximum(np.diff(np.log1p(clipped ** 2) / 2), 1e-9)
        splits = np.where(Rb[:-1] > rc,
                          np.clip(np.ceil(RING_SPLIT * beta * turn / PHASE_TURN), 1, 16), 1).astype(int)
        P, touch, drop = cell_pieces(box, g.t_breaks, g.x_breaks, L0, splits)

        plans = {}
        for polar, ks in touch.items():
            if len(ks) and polar[0] % part[1] == part[0]:
                plans[polar] = torus.plan_centre_cell(g.at_cell(*polar), F0, rot, False)
        active = [polar for polar in plans if plans[polar]]
        for polar in active:
            centre_harmonics(g.at_cell(*polar, plans[polar]['nodes']), plans[polar], None, bits, memory)
        g.fill()


        row_list = [(n - l, l) for n in range(int(J.max()) + 1)
                    for l in range(-l_proj, l_proj + 1) if n > 0 or l <= 0]
        row_at = {row: a for a, row in enumerate(row_list)}
        nq = q + 1
        m = torch.zeros((len(box), n_fields * len(row_list), 3, nq * nq), dtype=torch.complex128, device=card)
        em = torch.zeros((len(box), n_fields * len(row_list)), dtype=torch.float64, device=card)
        acc = {}
        fit_residual2 = np.zeros(n_fields)
        other_rows2 = np.zeros(n_fields)
        unfitted2 = np.zeros(n_fields)
        torus_error2 = np.zeros(n_fields)


        fit_degree = {}
        for polar in active:
            n_t, n_x = plans[polar]['nodes']
            mt, mx, _ = g.at_cell(*polar, plans[polar]['nodes']).weight_rule(plans[polar]['int_deg'][()])
            spare_t = g.nw if any(mt[:3]) else 0
            spare_x = g.nw if any(mx) else 0
            fit_degree[polar] = (int(min(D_max, (2 * n_t - 1 - mt[0] - mt[1] - 2 * mt[2] - spare_t) // 2)),
                                 int(min(D_max, (2 * n_x - 3 - mx[0] - mx[1] - spare_x) // 2)))
            if min(fit_degree[polar]) < 1:
                raise ArithmeticError('the rule of a polar cell is too short for a fit')


        P_all = P
        P = P[np.array([(int(p[0]), int(p[1])) in fit_degree for p in P], dtype=bool)]
        i, j, K, geo = polar_geometry(P, g.t_breaks, g.x_breaks, box, fit_degree)
        Pg = on_card(P)
        geo = on_card(geo)
        cf = L0 * L0 * (2 * q + 1) / 2 / torch.sqrt(geo[:, 5] * geo[:, 7])
        w_cap = np.floor(PHASE_TURN * splits / (beta * turn))
        wK = on_card(np.minimum(J[K] + 2. * l_proj, w_cap[i]))
        t_mid, t_half, x_half, rho_mid = geo[:, 0], geo[:, 1], geo[:, 3], geo[:, 4]
        area = torch.sqrt(t_half * x_half * rho_mid)
        arc = (Pg[:, 4] - Pg[:, 3]) / 2
        log_target = torch.log(1e-9 * L0 ** 1.5 * area / cf / arc)

        Nu, Nv, Eq = [], [], []
        for a in range(0, len(P), BATCH):
            sl = slice(a, a + BATCH)
            n_u, n_v, E = piece_rules(Pg[sl], geo[sl], wK[sl, None], q, (L0, rc, beta), log_target[sl])
            Nu.append(n_u)
            Nv.append(n_v)
            Eq.append(E)
        if Nu:
            Nu, Nv, Eq = torch.cat(Nu), torch.cat(Nv), torch.cat(Eq)
        else:
            Nu = torch.zeros(0, dtype=torch.long, device=card)
            Nv = torch.zeros(0, dtype=torch.long, device=card)
            Eq = torch.zeros(0, dtype=torch.float64, device=card)
        kappa, r_far, tilt = rounding_per_bound(Pg, geo, Rb, i, L0, rc, beta, q, wK, Nu, Nv)

        per_cell = np.bincount(P_all[:, 2].astype(int), minlength=len(box)) if len(P_all) else np.zeros(1, int)
        conditions = dict(kappa=float(kappa.max()) if len(P) else 0.0,
                          tilt=float(tilt.max()) if len(P) else 0.0,
                          degree=int(max((d for pair in fit_degree.values() for d in pair), default=0)),
                          pieces_per_cell=int(per_cell.max()),
                          q=int(q))
        require_allowance_conditions(conditions)
        require(len(P_all) == 0 or float((P_all[:, 4].astype(float) - P_all[:, 3].astype(float)).min()) >= 4e-13,
                'rounding allowance: theta_1 - theta_0 >= 4e-13 on every piece')
        numbers = np.concatenate([np.asarray(g.t_breaks, float), np.asarray(g.x_breaks, float), box.ravel(),
                                  P[:, 3].astype(float), pi / 2 - P[:, 4].astype(float)])
        numbers = numbers[numbers != 0]
        underflow = dict(L0=L0,
                         y_max=float(np.abs(box).max()),
                         h_min=float(min(((box[:, 1] - box[:, 0]) / 2).min(), ((box[:, 3] - box[:, 2]) / 2).min())),
                         degree=conditions['degree'],
                         numbers_min=float(numbers.min()),
                         numbers_max=float(numbers.max()))
        require_underflow_conditions(underflow)
        nodes_per_cell = (np.bincount(K, weights=(Nu * Nv).cpu().numpy(), minlength=len(box)) if len(P)
                          else np.zeros(len(box)))

        ring_width = np.diff(Rb)
        diagonal = np.hypot(box[:, 1] - box[:, 0], box[:, 3] - box[:, 2])

        def radial_length(ring, k):
            return np.minimum(ring_width[ring], diagonal[k]) * UP


        strip = on_card(radial_length(i, K)) * kappa + (4 * TOL + 64 * U * tilt) * r_far
        Eq = cf * (Eq + 2 * (t_mid + t_half) * (Pg[:, 4] - Pg[:, 3]) * strip) * UP

        of_polar = {}
        for a, polar in enumerate(zip(i, j)):
            of_polar.setdefault(polar, []).append(a)
        Nu_host = Nu.cpu().numpy()
        Nv_host = Nv.cpu().numpy()
        norm = torch.sqrt(2 * torch.arange(nq, dtype=torch.float64, device=card) + 1)
        table = cells['table']
        l_max = cells['l_max']

        def normalised(d):
            return (2 * torch.arange(d + 1, device=card) + 1) / 2

        last_ring = -1
        for polar in active:
            if polar[0] != last_ring:

                g.cache = {k: v for k, v in g.cache.items() if not (isinstance(k[0], tuple) and k[0][0] == 't')}
            last_ring = polar[0]
            pc = plans[polar]
            g.at_cell(*polar, pc['nodes'])
            ks = touch[polar]
            N1, N2 = pc['torus'][:2]
            n_top = int(J[ks].max())
            H = [(n - l, l) for n in range(n_top + 1) for l in range(-l_max, l_max + 1)
                 if (n > 0 or l <= 0) and 2 * abs(n - l) < N1 and 2 * abs(l) < N2]
            H.sort(key=lambda h: h not in row_at)
            n_fit = sum(h in row_at for h in H)
            V, Rd, w, S, E2 = centre_harmonics(g, pc, np.array(H), bits, memory)
            n_H = len(H)
            weights = w.unsqueeze(2)
            full = torch.sum((torch.abs(V) + Rd) ** 2 * weights, dim=(0, 1)).view(n_fields, n_H)
            fitted = on_card(np.concatenate([f * n_H + np.arange(n_fit) for f in range(n_fields)]), torch.long)
            V, Rd = V.index_select(2, fitted), Rd.index_select(2, fitted)
            nP = n_fields * n_fit

            unit_sums = {}
            torus.add_sums(S, unit_sums)
            for key, pair in unit_sums.items():
                acc[key] = [x + y for x, y in zip(acc.get(key, [Fraction(0)] * 2), pair)]


            fac_by_n = np.array([fac[ks][J[ks] >= n].max() for n in range(n_top + 1)])
            th = on_card(np.array([table(abs(l)) * fac_by_n[jj + l] * twice_off_mean(jj, l) for jj, l in H]))


            n_t, n_x = pc['nodes']
            D_t, D_x = fit_degree[polar]
            xt, wt = gauss_on_card(n_t)
            xx, wx = gauss_on_card(n_x)
            t0, t1 = g.t_breaks[polar[0]], g.t_breaks[polar[0] + 1]
            t = (t0 + t1) / 2 + (t1 - t0) / 2 * xt
            prefactor = ((1 - t) ** 2 / t)[:, None, None]
            Pt = legendre(xt, D_t)
            Px = legendre(xx, D_x)
            samples = V[:, :, :nP].reshape(3, n_t, n_x, nP) / prefactor
            fitted_rows = H[:n_fit]
            slow = on_card(np.array([float(abs(jj - l) <= w_cap[polar[0]]) for jj, l in fitted_rows] * n_fields))
            left = Pt * wt.unsqueeze(1) * normalised(D_t) + 0j
            right = Px * wx.unsqueeze(1) * normalised(D_x) + 0j

            C = torch.einsum('ua,kuvr,vb->kabr', left, samples, right) * slow
            sum_c = torch.sum(torch.abs(C), dim=(1, 2)) * UP
            refit = torch.einsum('ua,kabr,vb->kuvr', Pt + 0j, C, Px + 0j) * prefactor
            shift = 32 * U / torch.min((1 - t) * t)
            residual = fit_residual(V[:, :, :nP], refit, Rd[:, :, :nP], prefactor, sum_c, shift, D_t, D_x,
                                    (n_t, n_x, nP))
            squares = torch.sum(residual * residual * weights, dim=(0, 1)).view(n_fields, n_fit)
            weighted = full * th
            fit_residual2 = fit_residual2 + torch.sum(squares * th[:n_fit], dim=1).numpy(force=True)
            other_rows2 = other_rows2 + torch.sum(weighted[:, n_fit:], dim=1).numpy(force=True)
            unfitted2 = unfitted2 + torch.sum(weighted[:, :n_fit], dim=1).numpy(force=True)
            torus_error2 = torus_error2 + E2 * float(torch.max(th))
            del V, Rd, residual, refit, samples

            n_rows = len(row_list)
            cols = on_card(np.array([f * n_rows + row_at[h] for f in range(n_fields) for h in fitted_rows]),
                           torch.long)
            w_rows = on_card(np.array([float(jj - l) for jj, l in fitted_rows] * n_fields))
            sS = torch.max(sum_c, dim=0).values
            by_degree = C.permute(1, 2, 0, 3).contiguous()
            C_real = torch.view_as_real(by_degree).reshape(D_t + 1, D_x + 1, 3 * nP * 2)


            rho_0, rho_1, z_0, z_1 = box[ks].T
            density = L0 * L0 * (2 * q + 1) / on_card(np.sqrt((rho_1 - rho_0) * (z_1 - z_0)))
            sliver = density * on_card(radial_length(polar[0], ks)) * (5e-13 + 17 * drop) * splits[polar[0]]
            owners = on_card(ks, torch.long).unsqueeze(1)
            em[owners, cols.unsqueeze(0)] += sliver.unsqueeze(1) * sS.unsqueeze(0)

            groups = {}
            for a in of_polar.get(polar, []):
                groups.setdefault((Nu_host[a], Nv_host[a]), []).append(a)
            for (nu_, nv_), members in groups.items():
                rule_u = gauss_on_card(int(nu_))
                rule_v = gauss_on_card(int(nv_))
                step = max(1, int(1.5e9 / (nu_ * nv_ * nP * 3 * 16 * 4)))
                for a in range(0, len(members), step):
                    chosen = on_card(np.array(members[a:a + step]), torch.long)
                    piece_moments(m, em, Pg[chosen], geo[chosen], Eq, chosen, rule_u, rule_v, C_real, w_rows,
                                  cols, sS, (D_t, D_x, q, nP), norm, L0, rc, float(par['beta']))

        return dict(conditions=conditions, underflow=underflow, nodes_per_cell=nodes_per_cell,
                    m_order=int(par['m']), m=m.cpu().numpy(), em=em.cpu().numpy(), rows=row_list,
                    fit_residual2=fit_residual2 * UP, other_rows2=other_rows2 * UP,
                    unfitted2=unfitted2 * UP, torus_error2=torus_error2 * UP, acc=acc,
                    cells=sorted(plans),
                    all=sorted(polar for polar, ks in touch.items() if len(ks)))






def piece_moments(m, em, p, G, Eq, chosen, rule_u, rule_v, C_real, w_rows, cols, sS, sizes, norm, L0, rc, beta):


    (xu, wu), (xv, wv) = rule_u, rule_v
    D_t, D_x, q, nP = sizes
    nq = q + 1
    n_u, n_v, n_p = len(xu), len(xv), len(chosen)


    theta_0, theta_1 = p[:, 3].unsqueeze(1), p[:, 4].unsqueeze(1)
    half_angle = (theta_1 - theta_0) / 2
    theta = (theta_0 + theta_1) / 2 + half_angle * xv
    sn, cs = theta.sin(), theta.cos()

    def side(kind, value):

        on_line = value / torch.where(kind == 1, sn, cs)
        return torch.where(kind == 0, value + 0 * sn, on_line)

    low = side(p[:, 5].unsqueeze(1), p[:, 6].unsqueeze(1))
    high = side(p[:, 7].unsqueeze(1), p[:, 8].unsqueeze(1))
    width = (high - low).unsqueeze(2)
    r = low.unsqueeze(2) + width * (1 + xu) / 2
    t = r / (r + L0)

    t_mid, t_half = G[:, 0, None, None], G[:, 1, None, None]
    x_mid, x_half = G[:, 2:3], G[:, 3:4]
    rho_mid, rho_half = G[:, 4, None, None], G[:, 5]
    z_mid, z_half = G[:, 6, None, None], G[:, 7]


    in_x = torch.einsum('kgb,abr->kgar', legendre((cs - x_mid) / x_half, D_x), C_real)
    in_t = legendre((t - t_mid) / t_half, D_t)
    p_nodes = in_t @ in_x
    del in_x
    fit = torch.view_as_complex(p_nodes.view(n_p, n_v, n_u, 3, nP, 2))


    Phi = beta / 2 * torch.log1p((r / rc) ** 2)
    phase = torch.exp(1j * Phi.unsqueeze(-1) * w_rows)
    s4, c4 = sn.view(n_p, n_v, 1, 1), cs.view(n_p, n_v, 1, 1)
    a_0, a_1, a_2 = fit.unbind(3)
    f_rho = s4 * (a_0 + c4 * a_1)
    f_phi = s4 * a_2
    f_z = c4 * a_0 - s4 * s4 * a_1
    fit = torch.stack((f_rho, f_phi, f_z), dim=3) * phase.unsqueeze(3)


    angular = (sn * (high - low) / 2 * half_angle * wv).unsqueeze(2)
    scale = (2 * torch.sqrt(rho_half * z_half)).view(n_p, 1, 1)
    jac = L0 * L0 * t * angular * wu / scale

    rho = r * sn.unsqueeze(2)
    z = r * cs.unsqueeze(2)
    p_rho = legendre((rho - rho_mid) / rho_half.reshape(n_p, 1, 1), q) * norm
    p_z = legendre((z - z_mid) / z_half.reshape(n_p, 1, 1), q) * norm
    tests = p_rho.unsqueeze(-1) * p_z.unsqueeze(-2) * jac.reshape(n_p, n_v, n_u, 1, 1)
    tests = tests.reshape(n_p, n_u * n_v, nq * nq).transpose(1, 2)
    products = tests @ torch.view_as_real(fit).reshape(n_p, n_u * n_v, 3 * nP * 2)
    moments = torch.view_as_complex(products.view(n_p, nq * nq, 3, nP, 2)).permute(0, 3, 2, 1)
    rule_bounds = Eq[chosen]
    for a, k in enumerate(p[:, 2].long()):
        m[k, cols] += moments[a]
        em[k, cols] += rule_bounds[a] * sS






def norm_bound_holds(L, size):

    n = len(L)
    s = Fraction(size) ** 2
    rows = [[Fraction(x) for x in row] for row in L.tolist()]
    M = [[(s if i == j else 0) - sum(rows[i][k] * rows[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


    for k in range(n):
        p = M[k][k]
        if p < 0:
            return False
        if p == 0:
            if any(M[k][j] != 0 for j in range(k + 1, n)):
                return False
            continue
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = M[i][j] - M[i][k] * M[k][j] / p
    return True


def defect_bound_holds(L, r0, r1, defect):

    n = len(L)
    with working_precision(PRECISION):
        G = arb_mat(n, n)
        for i in range(n):
            G[i, i] = (arb(r0) + arb(r1)) / 2

        for i in range(n - 1):
            G[i, i + 1] = G[i + 1, i] = (arb(r1) - arb(r0)) / 2 * arb(i + 1) / arb(4 * (i + 1) ** 2 - 1).sqrt()
        B = arb_mat(L.tolist())
        Bt = arb_mat(L.T.tolist())
        I = arb_mat([[1 if i == j else 0 for j in range(n)] for i in range(n)])
        E = I - B * G * Bt
        F = arb(0)
        for i in range(n):
            for j in range(n):
                F = F + E[i, j] ** 2

        return bool(F <= arb(defect) ** 2)


def gram_factors(r0, r1, q, shapes, jacobi):


    gram = (r0 + r1) / 2 * np.eye(q + 2) + (r1 - r0) / 2 * jacobi
    inverses = [np.linalg.inv(np.linalg.cholesky(gram[:a, :a])) for a, _ in shapes]
    size = max(np.linalg.norm(L, 2) for L in inverses) * UP
    for L in inverses:
        require(norm_bound_holds(L, size), 'size bounds the spectral norm of every inverse Cholesky factor')
    defect = max(np.linalg.norm(np.eye(len(L)) - L @ gram[:len(L), :len(L)] @ L.T) for L in inverses) \
        + 1e-12 * size * size * r1
    if not defect < 1e-6:
        raise ArithmeticError('the inverse Cholesky factors of the Gram matrix are not accurate enough')
    for L in inverses:
        require(defect_bound_holds(L, r0, r1, defect),
                'defect bounds the distance of L G L^T from the identity for every inverse Cholesky factor')
    return gram, inverses, size, defect


def projected_bound(parts, cells):

    with working_precision(PRECISION):
        m_order = parts[0]['m_order']
        parts = [dict(r, **{key: float(r[key][0]) for key in SQUARED_SUMS}) for r in parts]
        if not sorted(c for r in parts for c in r['cells']) == parts[0]['all']:
            raise ArithmeticError('a polar cell is missing or counted twice')
        m = sum(r['m'] for r in parts)
        em = sum(r['em'] for r in parts)
        row_list = parts[0]['rows']
        box, q = cells['box'], cells['q']
        m = m.reshape(m.shape[:3] + (q + 1, q + 1))
        em = em + 1e-12 * abs(m).max((2, 3, 4))
        kept = np.zeros((len(box), len(row_list)))
        plain = np.zeros_like(kept)


        k = np.arange(1, q + 2)
        jacobi = np.diag(k / np.sqrt(4. * k * k - 1), 1)
        jacobi = jacobi + jacobi.T
        idx = np.arange(q + 2)
        upper_odd = (idx[None] > idx[:, None]) & ((idx[None] - idx[:, None]) % 2 == 1)
        deriv = np.sqrt(np.outer(2 * idx + 1, 2 * idx + 1)) * upper_odd
        shapes = ((q + 1, q), (q + 1, q + 1), (q, q + 1))
        by_n = {}
        for a, row in enumerate(row_list):
            by_n.setdefault(row[0] + row[1], []).append(a)




        for K in range(len(box)):
            if not em[K].any():
                continue
            r0, r1, z0, z1 = box[K]
            gram, inverses, size, defect = gram_factors(r0, r1, q, shapes, jacobi)
            half_z = (z1 - z0) / 2
            blocks = [np.kron(L, np.eye(b)) for L, (a, b) in zip(inverses, shapes)]
            c_rho = np.kron((deriv @ gram)[:q + 1, :q + 1] / ((r1 - r0) / 2), np.eye(q + 1)[:, :q])
            c_z = np.kron(gram[:q + 1, :q], deriv[:q + 1, :q + 1] / half_z)
            for n, ix in by_n.items():
                if n > cells['n_max'][K]:
                    continue
                v = np.concatenate([L @ m[K, ix, comp, :a, :b].reshape(len(ix), -1).T
                                    for comp, (L, (a, b)) in enumerate(zip(blocks, shapes))])
                constraint = [c_rho.T, -1j * n * m_order * np.eye((q + 1) ** 2), c_z.T]
                A = np.concatenate([L @ c for L, c in zip(blocks, constraint)])
                y = np.linalg.lstsq(A, v, rcond=1e-10)[0]
                e0 = size * em[K, ix] * sqrt(len(v))
                plain[K, ix] = (np.linalg.norm(v, axis=0) * UP + e0) ** 2 / (1 - defect)
                c_norm = sqrt(sum(np.linalg.norm(c) ** 2 for c in constraint))
                reduced = (np.linalg.norm(v - A @ y, axis=0) * UP + e0
                           + 1e-12 * size * c_norm * np.linalg.norm(y, axis=0))
                kept[K, ix] = np.minimum(plain[K, ix], reduced ** 2 / (1 - defect))

        table = cells['table']
        weight = np.array([[table(abs(l)) * wk * twice_off_mean(j, l) * (j + l <= nk) for j, l in row_list]
                           for nk, wk in zip(cells['n_max'], cells['weight'])])
        four_pi = 4 * pi * UP
        fitted = sqrt(four_pi * (kept * weight).sum())
        residual, other, unfitted, torus_error = [sqrt(four_pi * sum(r[key] for r in parts))
                                                  for key in SQUARED_SUMS]
        bound = hypot(min(fitted + residual + torus_error, unfitted + torus_error), other + torus_error) * UP

        mesh_sum = Fraction(0)
        for r in parts:
            if r['acc']:
                mid, rad = r['acc'][('N', ())]
                mesh_sum = mesh_sum + (mid + rad)

        return dict(xN=bound, fitted_rows=fitted, fit_residual=residual, other_rows=other,
                    rows_unfitted=unfitted, torus_error=torus_error,
                    mesh_norm=torus.up_double(torus.norm_from_square(mesh_sum)),
                    without_divergence=sqrt(four_pi * (plain * weight).sum()),
                    rule_allowance=sqrt(four_pi * (em ** 2 * weight * 133 / box[:, 1:2]).sum()))
