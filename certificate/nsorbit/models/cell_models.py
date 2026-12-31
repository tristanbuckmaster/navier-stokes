

























import math

import numpy as np
import torch
from numpy.polynomial import legendre

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require
from ..holds.covers import Disc, ELLIPSES, grids, param_map, pieces
from ..holds.fields import C128, DEVICE, F64, legendre_values, to_card

FLOOR = 1e-140
QUANTITIES = 'WOSG'

PARTS = {'W': slice(0, 3), 'O': slice(3, 6), 'D': slice(6, 15), 'G': slice(15, 24)}
PRIMITIVES = ('ell_t', 'ell_x', 'ell_rho', 'ell_z', 't_up', 's_up', 'q_up',
              'tinv_up', 'sinv_up', 'dinv_up', 'arg')
WORKSPACE = 2e9
NODES_TO_LISTS = 'phq,hl->plq'
HARMONICS_TO_LISTS = 'hq,hl->lq'
REL_TOL = .02
ABS_TOL = 1e-9
OVERSAMPLING = 3.
N_MAX = 48
BATCH = 24000
MAX_SPLITS = 14
GAUSS_EXTRA = 10


def chebyshev_values(x, n):

    T = torch.empty(x.shape + (n,), dtype=x.dtype, device=x.device)
    T[..., 0] = 1
    if n > 1:
        T[..., 1] = x
    for k in range(1, n - 1):

        T[..., k + 1] = 2 * x * T[..., k] - T[..., k - 1]
    return T


class StatePolynomials:



    def __init__(self, meta, modes, w, row, cache=12e9):
        self.meta = meta
        self.L0 = float(meta['L0'])
        self.rc = float(meta['r_c'])
        self.m = int(meta['m'])
        self.beta = float(meta['beta_c'])
        tk = self.t_knots = np.asarray(meta['t_mesh'], float)
        xk = self.x_knots = np.asarray(meta['x_mesh'], float)
        sk = self.s_knots = 1 - tk
        self.n_t = len(tk) - 1
        self.n_x = len(xk) - 1
        self.half_t = np.diff(tk) / 2
        self.half_x = np.diff(xk) / 2

        self.half_t = np.where(tk[:-1] >= .5, (sk[:-1] - sk[1:]) / 2, self.half_t)
        require(tk[0] == 0 and tk[-1] == 1 and xk[0] == 0 and xk[-1] == 1
                and (self.half_t > 0).all() and (self.half_x > 0).all(),
                'mesh of [0, 1]^2 with positive widths')
        with np.errstate(divide='ignore'):

            self.r_knots = self.L0 * tk / sk
        self.modes = np.asarray(modes, int)
        self.w = np.asarray(w, int)
        self.H = len(modes)
        self.key = {tuple(beta): a for a, beta in enumerate(self.modes)}
        require(len(self.key) == self.H
                and all(beta == (0, 0) or (-beta[0], -beta[1]) not in self.key for beta in self.key),
                'one member of each conjugate pair')

        self.ck = to_card(np.where((self.modes == 0).all(1), 1., 2.))
        self.wt = to_card(self.w.astype(float))
        self.row = row
        self.rows = {}
        self.prepared = {}
        self.bytes = 0
        self.cache = cache

    def raw(self, i, j):
        require(0 <= i < self.n_t and 0 <= j < self.n_x, 'a cell of the mesh')
        if i not in self.rows:
            if len(self.rows) > 5:
                del self.rows[next(iter(self.rows))]
            with monitor.free():
                self.rows[i] = self.row(i)
        return self.rows[i].get(j)

    def cell(self, i, j):
        if (i, j) in self.prepared:
            return self.prepared[(i, j)]
        with monitor.state(True):
            return self._prepare(i, j)

    def _prepare(self, i, j):
        rec = self.raw(i, j)
        model = None
        if rec is not None and len(rec['idx']) > 0:
            coef = to_card(np.asarray(rec['C']), C128)
            h, _, nt, nx = coef.shape
            powers = to_card(np.asarray(rec['ex'], float))
            err = to_card(np.asarray(rec['e'], float))
            conditions = (
                lambda: coef.shape[1] == 24,
                lambda: powers.shape == (h, 24, 4),
                lambda: err.shape == (h, 24),
                lambda: torch.isfinite(torch.view_as_real(coef)).all(),
                lambda: torch.isfinite(err).all(),
                lambda: (err >= 0).all(),
                lambda: (powers[..., 2:] >= 0).all(),
                lambda: (powers * 2 == (powers * 2).round()).all(),
                lambda: (powers[..., :3] == powers[..., :3].round()).all(),
            )
            require(all(bool(holds()) for holds in conditions),
                    'cell polynomial: finite, e >= 0, pd, pq >= 0, pq half-integer, pt, ps, pd integers')
            require(i > 0 or bool((powers[..., 0] >= 0).all()),
                    'exponent of t >= 0 on the cell that touches t = 0')
            require(bool((powers.abs() <= 2000).all()), 'exponents <= 2000')
            with monitor.free():
                modulus = coef.abs()
                require(bool((powers[..., :2].abs().sum(-1) + powers[..., 2] + 2 * powers[..., 3] <= 147).all()), 'exponent sum <= 147')
            nonzero = torch.view_as_real(coef).ne(0).any(-1)
            upper = torch.where(nonzero, modulus.clamp_min(1e-200), 0.) * (1 + 1e-15)
            err = torch.where(err > 0, err.clamp_min(1e-200), err)
            err1 = to_card(np.asarray(rec['de'], float))
            deg = to_card(np.asarray(rec['deg'], float))
            err1 = torch.where(err1 > 0, err1.clamp_min(1e-220), err1)

            k_in = torch.arange(nt, device=DEVICE)[:, None] <= deg[..., 0, None, None]
            l_in = torch.arange(nx, device=DEVICE)[None] <= deg[..., 1, None, None]
            counted = k_in & l_in
            require(bool((coef[~counted] == 0).all())
                    and bool((err1 * (deg[..., 0] + 1) * (deg[..., 1] + 1) <= err * (1 + 1e-12)).all()),
                    'coefficients vanish beyond the counted degrees; (deg_t + 1)(deg_x + 1) de <= e')
            upper_de = upper + err1[..., None, None] * counted
            tb, sb = self.t_knots, self.s_knots
            if tb[i + 1] <= .5:
                far = max(tb[i], tb[i + 1])
            else:
                far = max(sb[i], sb[i + 1])
            rt = float(far / self.half_t[i])
            rx = float(self.x_knots[j + 1] / self.half_x[j])
            k2 = torch.arange(nt, device=DEVICE, dtype=F64) ** 2
            l2 = torch.arange(nx, device=DEVICE, dtype=F64) ** 2

            growth = 1e-12 + 1e-14 * (rt + 2) * k2[:, None] + 1e-14 * (rx + 2) * l2[None]
            allowance = err + (upper * growth).sum((2, 3))
            flat = nt * nx
            model = {}
            model['idx'] = torch.as_tensor(np.asarray(rec['idx'], int), device=DEVICE)
            model['ex'] = powers
            model['e'] = torch.zeros_like(err)
            model['al'] = allowance.clamp_min(1e-100) * (1 + 1e-12)
            model['NT'] = nt
            model['NX'] = nx
            model['h'] = h
            by_node = coef.permute(2, 3, 0, 1).reshape(flat, h * 24).contiguous()
            model['Cr'] = torch.view_as_real(by_node).reshape(flat, h * 48)
            model['A'] = upper_de.permute(2, 3, 0, 1).reshape(flat, h * 24).contiguous()
            model['bytes'] = model['Cr'].numel() * 12
            while self.prepared and self.bytes + model['bytes'] > self.cache:
                evicted = self.prepared.pop(next(iter(self.prepared)))
                if evicted:
                    self.bytes -= evicted['bytes']
            self.bytes += model['bytes']
        self.prepared[(i, j)] = model
        return model


def local_coordinates(poly, i, j, r, x):

    if poly.t_knots[i + 1] <= .5:
        xi = (r / (r + poly.L0) - poly.t_knots[i]) / poly.half_t[i] - 1
    else:
        xi = 1 - (poly.L0 / (r + poly.L0) - poly.s_knots[i + 1]) / poly.half_t[i]
    eta = (x - poly.x_knots[j]) / poly.half_x[j] - 1
    return xi, eta


def amplitudes(poly, i, j, r, x, Q):

    model = poly.cell(i, j)
    if model is None:
        return None
    h = model['h']
    with monitor.free():
        powers = model['ex'].view(-1, 4)
        xi, eta = local_coordinates(poly, i, j, r, x)
        require(float(xi.abs().max()) < 1 + 1e-7 and float(eta.abs().max()) < 1 + 1e-7, 'points in the cell')
        P = len(r)
        Tk = chebyshev_values(xi, model['NT'])
        Tl = chebyshev_values(eta, model['NX'])
        basis = (Tk[:, :, None] * Tl[:, None]).reshape(P, -1)
        X = torch.view_as_complex((basis @ model['Cr']).view(P, h, 24, 2))
        t = r / (r + poly.L0)
        s = poly.L0 / (r + poly.L0)

        log_d = ((poly.L0 * t) ** 2 + (poly.rc * s) ** 2).log()
        logs = torch.stack([t.log(), s.log(), -log_d, 2 * Q.clamp_min(1e-300).log()], 1)
        expo = (logs @ powers.T).view(P, h, 24)
        tiny = expo < -230.
        spread = (logs.abs() @ powers.abs().T).view(P, h, 24)
        require(float(torch.where(tiny, 0., spread).max()) <= 2000. and float(expo.max()) <= 230.,
                'exponents of the prefactors in range')

    prefactor = torch.exp(expo.clamp(min=-230.))
    with monitor.free():
        X = X * prefactor
        modX = X.abs()
    modX = modX.clamp_min(FLOOR)
    scaled = (prefactor * model['al'][None]).clamp_min(FLOOR)
    bound = scaled * (1 + 1e-11) + 1e-11 * modX + torch.where(tiny, 2 * (modX + scaled), 0.)
    return model['idx'], X, bound


def cells_of_points(poly, r, x):

    ci = torch.searchsorted(to_card(poly.r_knots), r, right=True) - 1
    cj = torch.searchsorted(to_card(poly.x_knots), x, right=True) - 1
    label = ci.clamp(0, poly.n_t - 1) * poly.n_x + cj.clamp(0, poly.n_x - 1)
    order = torch.argsort(label, stable=True)
    cells, sizes = torch.unique_consecutive(label[order], return_counts=True)
    bounds = np.r_[0, np.cumsum(sizes.cpu().numpy())]
    runs = []
    for a, v in enumerate(cells.cpu().numpy()):
        runs.append((int(v) // poly.n_x, int(v) % poly.n_x, int(bounds[a]), int(bounds[a + 1])))
    return order, runs


def orthonormal_legendre(box, d, rho, z):

    nrm = to_card(np.sqrt(2 * np.arange(d + 1) + 1))

    def on(u, a, b):

        return legendre_values((u - a) * (2 / (b - a)) - 1, d + 1) * nrm / (b - a) ** .5

    return on(rho, box[0], box[1]), on(z, box[2], box[3])


def symmetric_part(D):

    M = D.reshape(D.shape[:-1] + (3, 3))
    return ((M + M.transpose(-1, -2)) * .5).reshape(D.shape)


def quantities(v):

    return {'W': v[..., PARTS['W']], 'O': v[..., PARTS['O']],
            'S': symmetric_part(v[..., PARTS['D']]), 'G': v[..., PARTS['G']]}


def radial_phase(poly, r):

    return poly.beta * .5 * torch.log1p((r / poly.rc) ** 2)


def _frobenius_along(v, dim):

    return v.pow(2).sum(dim).sqrt()


def _card_range(n):
    return torch.arange(n, device=DEVICE)


def models_as_tensors(poly, model):





    shapes = {tuple(model[beta][q].shape[-2:]) for beta in model if beta in poly.key for q in QUANTITIES}
    require(len(shapes) <= 1 and all(a == b <= 101 for a, b in shapes), 'one model size <= 101 for all harmonics and quantities')
    require(all(beta in poly.key or (-beta[0], -beta[1]) in poly.key for beta in model),
            'a model only for harmonics of the state')
    kept = np.array(sorted(poly.key[beta] for beta in model if beta in poly.key), int)
    stacks = {q: [] for q in QUANTITIES}
    for h in kept:
        beta = tuple(int(v) for v in poly.modes[h])
        c_beta = model[beta]
        size = c_beta['W'].shape[-1]
        if beta == (0, 0):
            require(all(not c_beta[q].imag.any() for q in QUANTITIES), 'the model of (0,0) is real')
        else:
            mirror = model[-beta[0], -beta[1]]
            require(all((mirror[q] == c_beta[q].conj()).all() for q in QUANTITIES),
                    'the models of -beta are the conjugates of those of beta')
        S_beta, G_beta = c_beta['S'], c_beta['G']
        require((S_beta == S_beta.swapaxes(0, 1)).all() and not (G_beta[0, 0] + G_beta[1, 1] + G_beta[2, 2]).any(),
                'S symmetric, trace G = 0')
        for q in QUANTITIES:
            stacks[q].append(to_card(c_beta[q].reshape(-1, size, size), C128))
    return {q: torch.stack(stacks[q]) for q in QUANTITIES}, kept


def _sampled_deviation(poly, box, models, kept):


    rho1, rho2, z1, z2 = box[0], box[1], box[2], box[3]
    d = models['W'].shape[-1] - 1
    nodes, _ = legendre.leggauss(d + GAUSS_EXTRA)
    half = (nodes + 1) / 2
    rho_nodes = to_card(rho1 + half * (rho2 - rho1))
    z_nodes = to_card(z1 + half * (z2 - z1))
    m = len(nodes)
    rho = rho_nodes[:, None].expand(m, m).reshape(-1)
    z = z_nodes[None].expand(m, m).reshape(-1)
    r = torch.hypot(rho, z)
    cos_th = z / r
    sin_th = rho / r
    order, runs = cells_of_points(poly, r, cos_th)
    X = torch.zeros((m * m, poly.H, 24), dtype=C128, device=DEVICE)
    for i, j, first, last in runs:
        at = order[first:last]
        got = amplitudes(poly, i, j, r[at], cos_th[at], sin_th[at])
        if got is None:
            continue
        harmonics, values = got[0], got[1]
        X[at[:, None], harmonics[None]] = values
    in_L = torch.as_tensor(kept, device=DEVICE)
    out_L = torch.ones(poly.H, dtype=torch.bool, device=DEVICE)
    out_L[in_L] = False
    P_rho, P_z = orthonormal_legendre(box, d, rho_nodes, z_nodes)

    phase = torch.exp(1j * poly.wt[in_L][None] * radial_phase(poly, r)[:, None])
    X_in = quantities(X[:, in_L] * phase[:, :, None])
    X_out = quantities(X[:, out_L])
    c_in, c_out = poly.ck[in_L], poly.ck[out_L]
    some_in, some_out = len(kept) > 0, bool(out_L.any())
    sizes = {}
    for q in QUANTITIES:
        model_q = torch.einsum('ia,kcab,jb->ijkc', P_rho.to(C128), models[q], P_z.to(C128))
        gap = _frobenius_along((X_in[q].reshape(m, m, len(kept), -1) - model_q).abs(), 3)
        sizes['k' + q] = float((gap * c_in).sum(-1).max()) if some_in else 0.
        sizes['d' + q] = float((_frobenius_along(X_out[q].abs(), 2) * c_out).sum(-1).max()) if some_out else 0.
    return sizes


sampled_deviation = monitor.wrap(_sampled_deviation, False, False)


def _primitive_bounds(poly, P, box):



    L0 = poly.L0
    inv_rc2 = 1 / poly.rc ** 2
    to_rho = 2 / (box[1] - box[0])
    to_z = 2 / (box[3] - box[2])
    cell_t = P[:, 0].astype(int)
    cell_x = P[:, 1].astype(int)
    starts_at_origin = (P[:, 2] == 2) & (P[:, 9] == 0)
    pieces_card = to_card(P)
    bounds = torch.empty((2, len(ELLIPSES), len(P), len(PRIMITIVES)), dtype=F64, device=DEVICE)
    for polar in (False, True):
        chosen = to_card(starts_at_origin == polar, torch.bool)
        if not chosen.any():
            continue
        Pc = pieces_card[chosen]
        count = Pc.shape[0]

        def column(a):
            return to_card(a)[:, None][chosen]

        t_lo = column(poly.t_knots[cell_t])
        t_hi = column(poly.t_knots[cell_t + 1])
        s_hi = column(poly.s_knots[cell_t + 1])
        h_t = column(poly.half_t[cell_t])
        x_lo = column(poly.x_knots[cell_x])
        h_x = column(poly.half_x[cell_x])
        for axis in (0, 1):
            for e, R in enumerate(ELLIPSES):
                for check in (1, 0):
                    (m1, w1), (m2, w2) = grids(axis, R, polar, check)
                    first = Disc(m1.expand(count, -1), w1)
                    second = Disc(m2.expand(count, -1), w2)
                    rho, z, r, (cos_th, sin_th, on_axis) = param_map(Pc, first, second, 1)

                    q = (r + L0).inv()
                    s = q * L0
                    t = r * q
                    r_inv = r.inv()
                    x = Disc.select(on_axis, sin_th, z * r_inv)
                    Q = Disc.select(on_axis, cos_th, rho * r_inv)

                    w = r * r * inv_rc2 + 1.
                    w_inv = w.inv()

                    s_inv = (r + L0) * (1 / L0)
                    t_inv = r_inv * L0 + 1.
                    d_inv = w_inv * s_inv * s_inv * inv_rc2
                    xi = Disc.select(t_hi <= .5, (t - t_lo) * (1 / h_t) - 1., (s - s_hi) * (-1 / h_t) + 1.)
                    eta = (x - x_lo) * (1 / h_x) - 1.
                    monitor.disc(w.centre.abs(), True)
                    right_half = w.centre.real > w.radius
                    angle = w.centre.angle().abs()
                    spread = ((w.radius / w.centre.abs()) * (1 + 1e-14)).clamp(max=1)

                    half_arg = .5 * (angle + torch.asin(spread)) * (1 + 1e-12)
                    u_rho = (rho - box[0]) * to_rho - 1.
                    u_z = (z - box[2]) * to_z - 1.
                    values = [xi.ellipse(), eta.ellipse(), u_rho.ellipse(), u_z.ellipse(),
                              t.upper(), s.upper(), Q.upper(), t_inv.upper(), s_inv.upper(), d_inv.upper(),
                              torch.where(right_half, half_arg, math.inf)]
                    if polar:
                        values[7] = torch.zeros_like(values[0])
                    if check:
                        analytic = torch.isfinite(torch.stack(values, 2)).all(2).all(1)
                        continue
                    sup = torch.stack([v.amax(1) for v in values], 1)
                    sup[~analytic] = math.inf
                    sup[~torch.isfinite(sup).all(1)] = math.inf
                    bounds[axis, e, chosen] = sup
    return bounds


primitive_bounds = monitor.wrap(_primitive_bounds, False)


def _log_power_bound(p, log_up, log_down):

    return torch.where(p >= 0, p * log_up, -p * log_down)


def majorants(poly, P, box, models, kept):


    B = primitive_bounds(poly, P, box)
    n_axes, n_ell, n_pieces = B.shape[:3]
    finite = torch.isfinite(B).all(3)
    B = torch.where(finite[..., None], B, 1.)

    flat = {name: B[..., a].permute(2, 0, 1).reshape(-1) for a, name in enumerate(PRIMITIVES)}
    per = n_axes * n_ell
    M = torch.zeros((len(P) * per, poly.H, 4), dtype=F64, device=DEVICE)
    logs = {name: flat[name].log() for name in ('t_up', 's_up', 'q_up', 'sinv_up', 'dinv_up')}
    logs['tinv_up'] = flat['tinv_up'].clamp_min(1e-300).log()
    by_cell = {}
    for a, p in enumerate(P):
        by_cell.setdefault((int(p[0]), int(p[1])), []).append(a)
    work = []
    for (i, j), members in by_cell.items():
        if poly.cell(i, j) is None:
            continue
        chunk = max(int(WORKSPACE // (poly.cell(i, j)['h'] * 24 * 8 * 6 * per)), 2)
        work += [(i, j, members[a:a + chunk]) for a in range(0, len(members), chunk)]
    for i, j, members in work:
        c = poly.cell(i, j)
        idx, exps, err, coeffs = c['idx'], c['ex'], c['e'], c['A']
        h, deg_t, deg_x = c['h'], c['NT'], c['NX']
        rows = (torch.as_tensor(members, device=DEVICE)[:, None] * per + _card_range(per)[None]).reshape(-1)
        n_rows = len(rows)
        Rt = flat['ell_t'][rows]
        Rx = flat['ell_x'][rows]

        mono = (Rt[:, None, None] ** _card_range(deg_t)[:, None] * Rx[:, None, None] ** _card_range(deg_x)).reshape(n_rows, -1)
        corner = (Rt ** (deg_t - 1) * Rx ** (deg_x - 1))[:, None, None]
        sup_R = (mono @ coeffs).view(n_rows, h, 24) + err[None] * corner
        e4 = exps[None]
        p_t, p_s, p_d, p_q = e4[..., 0], e4[..., 1], e4[..., 2], e4[..., 3]
        lg = {name: v[rows][:, None, None] for name, v in logs.items()}

        exponent = (_log_power_bound(p_t, lg['t_up'], lg['tinv_up']) + _log_power_bound(p_s, lg['s_up'], lg['sinv_up'])
                    + p_d * lg['dinv_up'] + 2 * p_q * lg['q_up'])
        sup_X = (sup_R.clamp_min(1e-150) * torch.exp(exponent.clamp(min=-230.))).clamp_min(FLOOR) * (1 + 1e-10)

        M[rows[:, None], idx[None]] = torch.stack([_frobenius_along(sup_X[..., PARTS[part]], 2) for part in 'WODG'], 2)
    if len(kept) > 0:
        in_L = torch.as_tensor(kept, device=DEVICE)
        require(models['W'].shape[-1] - 1 <= 100, 'model degree <= 100')
        growth = poly.wt[in_L].abs()[None] * abs(poly.beta) * flat['arg'][:, None] * (1 + 1e-14)
        factor = torch.where(growth <= 600, torch.exp(growth.clamp(max=600)) * (1 + 1e-14), math.inf)
        M_in = M[:, in_L]
        M[:, in_L] = torch.where(M_in == 0, 0., M_in * factor[:, :, None])
        d = models['W'].shape[-1] - 1
        sqrt_2a1 = to_card(np.sqrt(2 * np.arange(d + 1) + 1))
        weights = sqrt_2a1[:, None] * sqrt_2a1[None]
        root_area = ((box[1] - box[0]) * (box[3] - box[2])) ** .5
        a = _card_range(d + 1)

        ell = (flat['ell_rho'][:, None, None] ** a[:, None] * flat['ell_z'][:, None, None] ** a[None]).flatten(1)
        for u, q in enumerate(QUANTITIES):
            amp = models[q].abs().sum(1) * weights / root_area
            M[:, in_L, u] += ell @ amp.flatten(1).T
    M = (M * (1 + 1e-10)).view(n_pieces, n_axes, n_ell, poly.H, 4).permute(1, 2, 0, 3, 4)
    return torch.where(finite[..., None, None], M, math.inf)


def _chebyshev_zeros(m):

    return np.cos(np.pi * (np.arange(m) + .5) / m)


def _grid(n1, n2):

    return math.ceil(OVERSAMPLING * n1 + 2), math.ceil(OVERSAMPLING * n2 + 3)


def _half_angle_cos(n, m):
    return math.cos(math.pi * n / (2 * m))


def _halves(piece, columns):

    parts = [piece]
    for left, right in columns:
        cut = []
        for q in parts:
            mid = (q[left] + q[right]) / 2
            for ends in ((q[left], mid), (mid, q[right])):
                cut.append(np.concatenate([q[:left], ends, q[right + 1:]]))
        parts = cut
    return parts


def _truncation(maj, w_kept, w_drop, tol, rho_e, log_rho, H):


    ok = torch.isfinite(maj).all(4).all(3)[..., None, None]
    maj = torch.where(ok, maj, 0.)
    grouped = torch.where(ok, torch.stack([(maj * w_kept).sum(3), (maj * w_drop).sum(3)], 3), math.inf)
    target = tol / to_card([2., 12.])[:, None, None, None, None]
    ratio = (2 * grouped / (rho_e - 1) / target).clamp(min=1)
    deg = (ratio.log().flatten(3).amax(3) / log_rho[:, None]).ceil().clamp(min=2)
    least_degrees, at = deg.min(1)
    decay = torch.exp(-(deg[..., None, None] * log_rho[:, None, None, None]).clamp(max=300.))
    every = 2 * maj / (rho_e - 1) * decay * (1 + 1e-12)
    return least_degrees, torch.take_along_dim(every, at[:, None, :, None, None], 1)[:, 0]


def _by_group(v, w_kept, w_drop, w_all, dim):

    return torch.stack([(v * w_kept).sum(dim), (v * w_drop).sum(dim), (v * w_all).sum(dim)], dim)


def _model_values(box, d, rho, z, models, n_kept):

    Lr, Lz = orthonormal_legendre(box, d, rho, z)
    basis = (Lr[:, :, None] * Lz[:, None]).view(len(rho), -1)
    values = {}
    for q in QUANTITIES:
        coef = models[q].permute(2, 3, 0, 1).reshape(basis.shape[1], -1).contiguous()
        prod = basis @ torch.view_as_real(coef).reshape(basis.shape[1], -1)
        values[q] = -torch.view_as_complex(prod.view(len(rho), n_kept, -1, 2))
    return values


def _model_rounding(models, box, d):

    norms = to_card(np.sqrt(2 * np.arange(d + 1) + 1))
    sq = torch.arange(d + 1, device=DEVICE, dtype=F64) ** 2
    short = min(box[1] - box[0], box[3] - box[2])
    slope = 1e-14 * (1 + (box[1] + box[3]) / short)
    area = ((box[1] - box[0]) * (box[3] - box[2])) ** .5
    grow = 1e-12 + slope * (sq[:, None] + sq[None])
    outer = norms[:, None] * norms[None]
    return {q: (models[q].abs().sum(1) * outer * grow).sum((1, 2)) / area for q in QUANTITIES}


def enclose(poly, box, models, kept, size, lists, groups, workspace=2e9):


    H = poly.H
    on_list = torch.as_tensor(kept, device=DEVICE)
    is_kept = torch.zeros(H, dtype=torch.bool, device=DEVICE)
    is_kept[on_list] = True
    c_beta = poly.ck
    w_kept = (c_beta * is_kept)[:, None]
    w_drop = (c_beta * ~is_kept)[:, None]
    w_all = w_kept + w_drop
    tol = to_card([[REL_TOL * size[part + q] + ABS_TOL for q in QUANTITIES] for part in 'kd'])
    log_rho = torch.log(to_card(ELLIPSES))
    rho_e = to_card(ELLIPSES)[None, :, None, None, None]
    per_call = max(int(3e8 // (384 * H)), 8)



    cover = pieces(poly, box, cover_ends='slivers')
    work = []
    for _ in range(MAX_SPLITS):
        refined = []
        for first in range(0, len(cover), per_call):
            group = cover[first:first + per_call]
            truncation_degrees, err = _truncation(majorants(poly, group, box, models, kept), w_kept, w_drop, tol, rho_e, log_rho, H)
            truncation_degrees = truncation_degrees.cpu().numpy()
            high = (truncation_degrees > N_MAX) | (truncation_degrees > 300).any(0)[None]
            for k in np.nonzero(~high.any(0))[0]:
                lam = 4 + 4 / math.pi ** 2 * math.log(truncation_degrees[0, k] + 1)
                work.append((group[k], int(truncation_degrees[0, k]), int(truncation_degrees[1, k]), (err[0, k] + lam * err[1, k]) * (1 + 1e-12)))
            for k in np.nonzero(high.any(0))[0]:
                refined += _halves(group[k], [interval_columns for ax, interval_columns in enumerate(((3, 4), (9, 10))) if high[ax, k]])
        if not refined:
            break
        cover = np.array(refined)
    else:
        require(False, 'the subdivision of the pieces converges')
    work.sort(key=lambda job: tuple(job[0][:2]))

    per_harm = torch.zeros((H, 4), dtype=F64, device=DEVICE)
    per_harm_free = per_harm.clone()
    in_list = torch.stack([torch.as_tensor(np.asarray(m, bool), device=DEVICE) for m in lists])
    require(bool((in_list <= is_kept[None]).all()), 'every list is a subset of the kept harmonics')
    in_group = torch.stack([torch.as_tensor(np.asarray(m, bool), device=DEVICE) for m in groups])
    require(in_group.shape == in_list.shape, 'one group per list')
    w_list = (in_list * in_group * c_beta[None]).T.contiguous()
    w_rest = ((~in_list) * in_group * c_beta[None]).T.contiguous()
    per_list = torch.zeros((in_list.shape[0], 3, 4), dtype=F64, device=DEVICE)
    total = torch.zeros((3, 4), dtype=F64, device=DEVICE)
    size_max = total.clone()
    err_max = total.clone()
    n_points = 0
    d = models['W'].shape[-1] - 1
    cell_of = lambda job: poly.cell(int(job[0][0]), int(job[0][1]))
    h_max = max([cell_of(job)['h'] for job in work if cell_of(job)] + [1])
    chunk = max(min(BATCH, int(workspace // (h_max * 1152)), int(workspace // (H * 256))), 1500)
    rounding = _model_rounding(models, box, d) if len(kept) else None

    start = 0
    while start < len(work):
        stop, load = start, 0
        while stop < len(work) and (load < chunk or stop == start):
            m1, m2 = _grid(work[stop][1], work[stop][2])
            load += m1 * m2
            stop += 1


        nodes, runs, frames, count = [], [], [], 0
        for piece, n1, n2, trunc in work[start:stop]:
            m1, m2 = _grid(n1, n2)
            s1, s2 = np.meshgrid(_chebyshev_zeros(m1), _chebyshev_zeros(m2), indexing='ij')
            nodes.append(np.c_[np.tile(piece, (m1 * m2, 1)), s1.ravel(), s2.ravel()])
            require(m1 > n1 and m2 > n2, 'm_i > n_i Chebyshev zeros')

            factor = (1 + 1e-10) / (_half_angle_cos(n1, m1) * _half_angle_cos(n2, m2))
            frames.append((count, count + m1 * m2, factor, trunc))
            ij = (int(piece[0]), int(piece[1]))
            if runs and tuple(runs[-1][:2]) == ij:
                runs[-1][3] = count + m1 * m2
            else:
                runs.append([ij[0], ij[1], count, count + m1 * m2])
            count += m1 * m2
        nodes = to_card(np.concatenate(nodes))
        rho, z, r, (cos_t, sin_t, polar) = param_map(nodes[:, :11], nodes[:, 11:12], nodes[:, 12:13], 0)
        x = torch.where(polar, sin_t, z / r)[:, 0]
        Q = torch.where(polar, cos_t, rho / r)[:, 0]
        rho, z, r = rho[:, 0], z[:, 0], r[:, 0]
        n_points += count


        size_at = torch.zeros((count, H, 4), dtype=F64, device=DEVICE)
        err_at = torch.zeros((count, H, 4), dtype=F64, device=DEVICE)
        with monitor.free():
            if len(kept):
                dev = _model_values(box, d, rho, z, models, len(kept))
                slot = torch.full((H,), -1, device=DEVICE)
                slot[on_list] = torch.arange(len(kept), device=DEVICE)
                phi = radial_phase(poly, r)

        slices = []
        for i, j, lo, hi in runs:
            if poly.cell(i, j) is not None:
                step = max(int(workspace // (poly.cell(i, j)['h'] * 3072)), 256)
                slices += [(i, j, a, min(a + step, hi)) for a in range(lo, hi, step)]
        for i, j, lo, hi in slices:
            harm, amp, allow = amplitudes(poly, i, j, r[lo:hi], x[lo:hi], Q[lo:hi])
            with monitor.free():
                X = quantities(amp)
                mod = {q: X[q].abs().pow(2).sum(2).sqrt() for q in QUANTITIES}
            bound = {q: allow[..., PARTS['D' if q == 'S' else q]].pow(2).sum(2).sqrt() for q in QUANTITIES}
            sel = is_kept[harm]
            for u, q in enumerate(QUANTITIES):
                size_at[lo:hi, harm, u] = mod[q].clamp_min(FLOOR)
                err_at[lo:hi, harm, u] = bound[q] * (1 + 1e-12)
                if bool(sel.any()):
                    hk = harm[sel]
                    with monitor.free():
                        dev[q][lo:hi, slot[hk]] += X[q][:, sel] * torch.exp(1j * poly.wt[hk][None] * phi[lo:hi, None])[:, :, None]
                    err_at[lo:hi, hk, u] += 1e-10 * size_at[lo:hi, hk, u]
        free = size_at * (1 + 1e-12) + 2 * err_at
        if len(kept):
            for u, q in enumerate(QUANTITIES):
                with monitor.free():
                    mod_k = dev[q].abs().pow(2).sum(2).sqrt()
                size_at[:, on_list, u] = mod_k.clamp_min(FLOOR)
                err_at[:, on_list, u] += rounding[q][None] + FLOOR
        upper = size_at * (1 + 1e-12) + 2 * err_at

        up_kept = (upper * w_kept).sum(1)
        up_drop = (upper * w_drop).sum(1)
        grouped = torch.stack([up_kept, up_drop, up_kept + up_drop], 1) * (1 + 1e-12)
        size_g = _by_group(size_at, w_kept, w_drop, w_all, 1)
        err_g = _by_group(err_at, w_kept, w_drop, w_all, 1)
        on_l = torch.einsum(NODES_TO_LISTS, upper, w_list)
        off_l = torch.einsum(NODES_TO_LISTS, free, w_rest)
        listed = torch.stack([on_l, off_l, on_l + off_l], 2) * (1 + 1e-12)


        for lo, hi, factor, trunc in frames:
            tr_l = torch.stack([torch.einsum(HARMONICS_TO_LISTS, trunc, w_list), torch.einsum(HARMONICS_TO_LISTS, trunc, w_rest)], 1)
            tr_l = torch.cat([tr_l, tr_l.sum(1, keepdim=True)], 1) * (1 + 1e-12)
            per_list = torch.maximum(per_list, (factor * (listed[lo:hi].amax(0) + tr_l) + tr_l) * (1 + 1e-12))
            per_harm = torch.maximum(per_harm, (factor * (upper[lo:hi].amax(0) + trunc) + trunc) * (1 + 1e-12))
            per_harm_free = torch.maximum(per_harm_free, (factor * (free[lo:hi].amax(0) + trunc) + trunc) * (1 + 1e-12))
            tr_g = _by_group(trunc, w_kept, w_drop, w_all, 0) * (1 + 1e-12)
            total = torch.maximum(total, (factor * (grouped[lo:hi].amax(0) + tr_g) + tr_g) * (1 + 1e-12))
            size_max = torch.maximum(size_max, size_g[lo:hi].amax(0))
            err_max = torch.maximum(err_max, err_g[lo:hi].amax(0))
        start = stop
    require(bool(torch.isfinite(total).all()) and bool(torch.isfinite(per_harm).all()), 'finite bounds')
    out = {'eps': total[2], 'kept': total[0], 'drop': total[1], 'harm': per_harm, 'sup': per_harm_free,
           'tot': per_list, 'raw': size_max, 'era': err_max}
    out = {k: v.cpu().numpy() for k, v in out.items()}
    out['tasks'] = len(work)
    out['npt'] = n_points
    return out


def cell_deviation(poly, box, model, workspace=2e9):


    models, kept = models_as_tensors(poly, model)
    size = sampled_deviation(poly, box, models, kept)
    on = np.zeros(poly.H, bool)
    on[kept] = True
    mean = poly.modes[:, 0] == 0
    result = enclose(poly, box, models, kept, size, lists=[on, on, on],
                     groups=[np.ones(poly.H, bool), mean, ~mean], workspace=workspace)
    return result, kept
