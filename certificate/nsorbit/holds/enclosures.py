












import math

import numpy as np
import torch
from flint import arb
from numpy.polynomial import legendre

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require
from ..arith.precision import working_precision
from ..data.read import basis_size, flip_map
from . import covers
from .covers import ELLIPSES, Disc, boundary_value, grids, param_map
from .fields import C128, DEVICE, F64, derivative_matrix, hermite_legendre_table, legendre_values, to_card

FLOOR = 1e-100


JETS = {"X": [(0, 0), (1, 0), (0, 1)]}
JETS["b"] = JETS["X"] + [(2, 0), (1, 1), (0, 2)]


WAVE_SCALARS = (("u_r", 1, 3, 2, 2, 2), ("u_theta", -1, 2, 3, 2, 2))
MEAN_SCALARS = (("psi", -1, 3, 3, 1, 0), ("swirl", -1, 2, 2, 1, 0))

PARAMETER_NAMES = ("ell_t", "ell_x", "ell_r", "ell_z", "t", "s", "x", "Q", "inv_r", "one_minus_w", "inv_w", "phase")


def raised_moduli(v, floor):

    with monitor.free():
        if v.is_complex():
            nonzero = (torch.view_as_real(v) != 0).any(-1)
        else:
            nonzero = v != 0
        return torch.where(nonzero, v.abs().clamp(min=floor), 0.)


def matrix_power(A, e):

    if e == 0:
        return torch.eye(len(A), dtype=F64, device=DEVICE)
    if e == 1:
        return A
    return A @ A


def gauss_rule(N):

    require(N <= 24, "N <= 24")
    m = N + 2
    nodes, weights = legendre.leggauss(m)
    with working_precision(100):
        for a in range(m):
            x, w = arb.legendre_p_root(m, m - 1 - a, weight=True)
            require(abs(x - nodes[a]) < 2e-15 and abs(w - weights[a]) < 2e-15,
                    "the rounded Gauss nodes and weights")
    return m, nodes, weights


def reflection(l, nl, stride, cells):


    local = l % stride
    node = l // stride
    vertex = local < nl
    image = np.where(vertex, (cells - node) * stride + local, (cells - 1 - node) * stride + local)
    sign = np.where(np.where(vertex, local, local - nl) % 2, -1., 1.)
    return image, sign


class Mesh:


    def __init__(self, L0, r_c, beta, t_knots, x_knots):
        self.L0, self.r_c, self.beta = L0, r_c, beta
        self.t_knots, self.x_knots = t_knots, x_knots
        self.n_t = len(t_knots) - 1
        self.n_x = len(x_knots) - 1
        self.s_knots = 1 - t_knots
        half_t = np.diff(t_knots) / 2
        self.half_x = np.diff(x_knots) / 2

        self.half_t = np.where(t_knots[:-1] >= .5, (self.s_knots[:-1] - self.s_knots[1:]) / 2, half_t)
        self.r_knots = L0 * t_knots / np.where(self.s_knots > 0, self.s_knots, 1e-300)


def read_true_fields(data, names, modes, m, radius_of_support):




    K, k = len(modes), len(names)
    declared = data.field_constants()
    mesh = G = t_scales = x_scales = gamma = last = p = stride = None

    def same(a, b):
        a = np.asarray(a)
        return a.shape == b.shape and bool((a == b).all())

    def single(group, name):
        found = group[name]
        require(len(found) == 1, "one scalar of each name in a key")
        return found[0]

    for h, name in enumerate(names):
        constants = data.field_index(name)
        keys = data.full_domain(name)
        stored_rows, stored_cols, stored_values = data.field_entries(name)

        def stored_left_half(key, scalar_name):

            for sc in constants["scalars"]:
                if sc["key"] == key and sc["name"] == scalar_name:
                    start, count = sc["start"], sc["count"]
                    positions = np.asarray(stored_cols[start:start + count]).astype(np.int64)
                    vals = np.asarray(stored_values[start:start + count])
                    space = constants["spaces"][sc["x_space"]]
                    image = flip_map(space, basis_size(space))[0]
                    if ((vals != 0) & (image[positions] > positions)).any():
                        return True
            return False

        def stored_nonzero(key):

            for sc in constants["scalars"]:
                if sc["key"] == key and (np.asarray(stored_values[sc["start"]:sc["start"] + sc["count"]]) != 0).any():
                    return True
            return False

        if h == 0:
            first = single(keys[1, 0], "u_r")
            t_space, x_space = first["t_space"], first["x_space"]
            x_full = np.array(x_space[1])
            n_x = (len(x_full) - 1) // 2
            mesh = Mesh(constants["L0"], constants["rc"], constants["beta_c"], np.array(t_space[1]), x_full[n_x:])
            require(bool((x_full == -x_full[::-1]).all()) and mesh.x_knots[0] == 0 and mesh.x_knots[-1] == 1,
                    "the x mesh is symmetric with ends 0 and 1")
            p = t_space[3]
            stride = p - 1
            t_scales = np.array(t_space[4])
            x_scales_full = np.array(x_space[4])
            require((x_scales_full == x_scales_full[::-1]).all(), "the x scales are symmetric")
            x_scales = x_scales_full[n_x:]
            gamma = first["e"][1]
            last = int(np.searchsorted(mesh.r_knots, float(radius_of_support) - 1e-6))
            G = [torch.zeros((K, k, last * stride + 3, mesh.n_x * stride + 3), dtype=torch.complex128)
                 for _ in range(2)]

        require((constants["L0"], constants["rc"], constants["beta_c"]) == (mesh.L0, mesh.r_c, mesh.beta)
                and constants["m"] == m and mesh.beta > 0,
                "one mesh and one set of constants for all holds")
        require(name not in declared["fields_without"] and declared["Rm"] > mesh.r_knots[last],
                "the declared radius of the field lies beyond the last radius used")
        used = set()

        for a, (n, l) in enumerate(modes):
            key = (n - l, l)

            conjugate = not (n > 0 or (n == 0 and key[0] >= 0))
            if conjugate:
                key = (-key[0], -key[1])
            partner = key[0] < key[1]
            stored = key[::-1] if partner else key
            if stored not in keys:
                continue
            used.add((stored, partner))
            require(set(keys[stored]) == ({"u_r", "u_theta"} if n else {"psi", "swirl"}), "the scalars of a key")
            for f, (scalar, sign, nt, nx, e0, kq) in enumerate(WAVE_SCALARS if n else MEAN_SCALARS):
                S = single(keys[stored], scalar)
                ts, xs = S["t_space"], S["x_space"]
                require(S["e"] == (e0, gamma) and S["kq"] == kq and S["kx"] == 0
                        and S["w"] == stored[0] - stored[1]
                        and ts[0] == "hs" and xs[0] == "hs"
                        and ts[2:4] == (nt, p) and xs[2:4] == (nx, p)
                        and same(ts[1], mesh.t_knots) and same(xs[1], x_full)
                        and same(ts[4], t_scales) and same(xs[4], x_scales_full),
                        "a scalar of a hold on the common mesh with the expected exponents")
                F = np.zeros(S["shape"], complex)
                F[S["rows"], S["cols"]] = S["values"]
                require(not F[last * stride:].any() and not F[:3 * stride + nt].any(),
                        "the true field vanishes outside 2 <= r <= radius_of_support")
                if partner:

                    image, flip = reflection(np.arange(mesh.n_x * stride + nx), nx, stride, mesh.n_x)
                    F = (sign * flip * F[:, image]).conj()
                else:
                    require(not ((stored[0] == stored[1] or n == 0) and stored_left_half(stored, scalar)),
                            "a key that is its own partner stores x >= 0 only")
                    F = F[:, mesh.n_x * stride:]
                F = (F.conj() if conjugate else F)[:last * stride + nt]
                G[f][a, h, :last * stride + nt, :F.shape[1]] = torch.from_numpy(np.ascontiguousarray(F))

        for key, scalars in keys.items():
            if key[0] < key[1] and key[0] + key[1] != 0:
                continue
            for group in scalars.values():
                for S in group:
                    ts, xs = S["t_space"], S["x_space"]
                    require(len(ts) == 5 and len(xs) == 5 and ts[0] == "hs" and xs[0] == "hs"
                            and same(ts[1], mesh.t_knots) and same(xs[1], x_full) and ts[3] == p and xs[3] == p
                            and same(ts[4], t_scales) and same(xs[4], x_scales_full),
                            "every scalar of every key of a hold on the common mesh")
            self_paired = key[0] == key[1] or key[0] + key[1] == 0
            if (key, False) not in used and (self_paired or (key, True) not in used):
                require(not stored_nonzero(key), "a key outside the modes has no non-zero stored value in any column")
            for partner in (False, True):
                if (key, partner) in used or (partner and (key[0] == key[1] or sum(key) == 0)):
                    continue
                for group in scalars.values():
                    for S in group:
                        J = np.asarray(S["cols"])
                        if partner:
                            half = J < mesh.n_x * stride + S["x_space"][2]
                        else:
                            half = J >= mesh.n_x * stride
                        require(not (np.asarray(S["values"])[half] != 0).any(),
                                "halves of keys outside the modes vanish")

    return mesh, G, t_scales, x_scales, gamma, last, p


class HoldErrors:


    def __init__(self, splines, data, names, family, N, tol, radius_of_support, cache, chunk):
        prefix = names[0].rsplit("_", 1)[0] + "_"
        require(family in ("b", "X") and len(names) == splines.holds
                and sorted(f for f in data.field_names() if f.startswith(prefix)) == sorted(names),
                "one DATA field per hold, and no other")
        require(splines.check_traces() and splines.check_structure(), "the hold splines pass their exact tests")
        self.splines, self.family, self.N, self.tol, self.cache, self.chunk = splines, family, N, tol, cache, chunk
        self.modes = modes = splines.modes
        self.K, self.k = len(modes), splines.holds
        self.d = splines.tree.p + 1
        self.m, self.nodes, self.weights = gauss_rule(N)
        (self.mesh, self.G, self.t_scales, self.x_scales, self.gamma, self.last, p) = read_true_fields(
            data, names, modes, splines.m, radius_of_support)
        self.p, self.stride, self.nb = p, p - 1, p + 2
        self.mean = to_card([n == 0 for n, _ in modes], torch.bool)
        self.k_theta = to_card([splines.m * n for n, _ in modes])[:, None]
        self.w_phase = to_card([n - 2 * l for n, l in modes])[:, None]
        self.hermite = {nl: torch.nn.functional.pad(to_card(hermite_legendre_table(nl, p)), (0, 3 - nl, 0, 3 - nl))
                        for nl in (2, 3)}

        def nonzero_moduli(a):
            a = a.abs()
            return a[a != 0]

        coefficient_parts = [u for v in splines.coefficients.values() for u in (v[1].real, v[1].imag)]
        require(all((nonzero_moduli(table) > 1e-20).all() for table in self.hermite.values())
                and all(g.abs().max() < 1e20 for g in self.G)
                and all(abs(u).max() < 1e20 and abs(u[u != 0]).min(initial=1) > 1e-30 for u in coefficient_parts),
                "moduli of the tables, true fields and spline coefficients lie in [1e-30, 1e20]")
        self.derivative = to_card(derivative_matrix(self.nb))
        self.jets = JETS[family]
        self.cells = {}
        self.nq = 2 if family == "b" else 1
        self.t_degrees = torch.arange(self.nb, dtype=F64, device=DEVICE)
        self.s_degrees = torch.arange(self.d + 1, dtype=F64, device=DEVICE)
        self.legendre_norms = to_card(np.sqrt(2 * np.arange(self.d + 1) + 1))
        self.lebesgue = 4 + 4 / math.pi ** 2 * math.log(N + 1)
        self.ellipses = to_card(ELLIPSES)
        self.splines_columns = monitor.wrap(splines.columns, False)
        self.mode_weights = to_card([4 * math.pi * (1 + (mode != (0, 0))) for mode in modes])[:, None] * (1 + 1e-15)
        self.gram = torch.zeros((self.k, self.k), dtype=F64, device=DEVICE)

        self.gram_length = 0
        self.gram_additions = 0
        self.tail = torch.zeros(self.nq, dtype=F64, device=DEVICE)
        self.bounds = monitor.wrap(self._bounds, False)

    def cell(self, i, j):


        if (i, j) in self.cells:
            return self.cells[i, j]
        mesh, nb, p, stride = self.mesh, self.nb, self.p, self.stride
        half_t, half_x = mesh.half_t, mesh.half_x

        def scaled(nl, half, scales, u):

            c = np.zeros(nb)
            n = p + nl - 1
            c[:n] = 1
            c[:nl] = (half[u] / scales[u]) ** np.arange(nl)
            c[n - nl:n] = (half[u] / scales[u + 1]) ** np.arange(nl)
            return (self.hermite[nl] * to_card(c)).to(C128)

        def legendre_of(orders, g, part):
            return (part(scaled(orders[0], half_t, self.t_scales, i)) @ g
                    @ part(scaled(orders[1], half_x, self.x_scales, j)).T)

        def modulus(a):
            return a.real.abs()

        def identity(a):
            return a

        mean = self.mean[:, None, None, None]
        values, majorants = [], []
        for f, (wave_orders, mean_orders) in enumerate((((3, 2), (3, 3)), ((2, 3), (2, 2)))):
            g = self.G[f][:, :, i * stride:i * stride + nb, j * stride:j * stride + nb].to(DEVICE)
            raised = raised_moduli(g, 1e-80)
            majorants.append(torch.where(mean, legendre_of(mean_orders, raised, modulus),
                                         legendre_of(wave_orders, raised, modulus)))
            with monitor.free():
                values.append(torch.where(mean, legendre_of(mean_orders, g, identity),
                                          legendre_of(wave_orders, g, identity)))
        C = torch.stack(values)
        A = torch.stack(majorants)

        def power(e, h):
            return matrix_power(self.derivative / h, e)

        with monitor.free():
            V = torch.stack([power(a, half_t[i]).to(C128) @ C @ power(b, half_x[j]).to(C128).T
                             for a, b in self.jets])
        E = torch.stack([power(a, half_t[i]) @ A @ power(b, half_x[j]).T for a, b in self.jets]) * 1e-13
        active = torch.nonzero(A.amax(dim=(0, 2, 3, 4)) > 0).flatten()
        coefficients = torch.view_as_real(V[:, :, active].permute(4, 5, 0, 1, 2, 3).contiguous()).reshape(nb * nb, -1)

        bounds = (raised_moduli(raised_moduli(V, 1e-100) + 1e9 * E, 1e-100).pow(2).sum(3).sqrt() * (1 + 1e-12))
        bounds = bounds[:, :, active].permute(3, 4, 0, 1, 2).reshape(nb * nb, -1).contiguous()
        value = (active, coefficients, bounds)
        self.cells[i, j] = value
        if len(self.cells) > self.cache:
            del self.cells[next(iter(self.cells))]
        return value

    def form(self, J, t, s, x, Q, ri, chi, ch1, mean, k_theta, w, majorant):




        if majorant:
            unit = 1.
            sgn = lambda a: a
        else:
            unit = 1j
            sgn = lambda a: -a
        gamma = self.gamma
        beta = self.mesh.beta
        Q2 = Q * Q
        st = t * s
        eps0 = 1. if mean else 2.
        lam_ = eps0 * s + sgn(gamma * t) + unit * w * beta * chi
        pref = (t if mean else t * t) * s ** gamma
        jets_at = dict(zip(self.jets, J))
        if mean:
            c0, c1, c2 = pref, 0, 0
        else:
            c0 = pref * Q2 * Q2
            c1 = sgn(4 * x * Q2 * pref)
            c2 = pref * (8 * x * x + sgn(4 * Q2))

        cache_P = {}

        def Pd(a, b, f):

            abf = (a, b, f)
            if abf not in cache_P:
                if mean or b == 0:
                    cache_P[abf] = c0 * jets_at[a, b][f]
                elif b == 1:
                    cache_P[abf] = c0 * jets_at[a, 1][f] + c1 * jets_at[a, 0][f]
                else:
                    cache_P[abf] = c0 * jets_at[0, 2][f] + 2 * c1 * jets_at[0, 1][f] + c2 * jets_at[0, 0][f]
            return cache_P[abf]

        def lift0(b, f):
            return Pd(0, b, f)

        def lift1(b, f):
            return st * Pd(1, b, f) + lam_ * Pd(0, b, f)

        def lift2(f):
            return (st * st * Pd(2, 0, f)
                    + (st * (s + sgn(t) + 2 * lam_)) * Pd(1, 0, f)
                    + (lam_ * lam_ + sgn((eps0 + gamma) * st) + 2 * unit * w * beta * chi * ch1) * Pd(0, 0, f))

        A0 = lift0(0, 0)
        A1 = lift1(0, 0)
        if mean:
            uR = sgn(Q2 * lift0(1, 0)) + 2 * x * A0
            uT = sgn(A1 + 2 * A0)
            uP = lift0(0, 1)
        else:
            i_over_k = unit / k_theta
            uR = A0
            uT = lift0(0, 1)
            uP = i_over_k * (A1 + 2 * A0 + sgn(Q2 * lift0(1, 1)) + 2 * x * uT)
        U = [uR, Q * uT, Q * uP]
        if self.family != "b":
            return U, None

        A1x = lift1(1, 0)
        if mean:
            uR_R = sgn(Q2 * A1x) + 2 * x * A1
            uR_x = sgn(Q2 * lift0(2, 0)) + 4 * x * lift0(1, 0) + 2 * A0
            uT_R = sgn(lift2(0) + 2 * A1)
            uT_x = sgn(A1x + 2 * lift0(1, 0))
            uP_R = lift1(0, 1)
            uP_x = lift0(1, 1)
            phi_col = [sgn(Q * uP), sgn(x * uP), uR + x * uT]
        else:
            uR_R = A1
            uR_x = lift0(1, 0)
            uT_R = lift1(0, 1)
            uT_x = lift0(1, 1)
            uP_R = i_over_k * (lift2(0) + 2 * A1 + sgn(Q2 * lift1(1, 1)) + 2 * x * uT_R)
            uP_x = i_over_k * (A1x + 2 * uR_x + sgn(Q2 * lift0(2, 1)) + 4 * x * uT_x + 2 * uT)
            ik_ = unit * k_theta
            phi_col = [(ik_ * Q * pref * Q2) * jets_at[0, 0][0] + sgn(Q * uP),
                        ik_ * uT + sgn(x * uP),
                        ik_ * uP + uR + x * uT]
        D = [[uR_R * ri, sgn(Q * ri) * (uR_x + uT), phi_col[0] * ri],
             [(Q * ri) * uT_R, (x * uT + sgn(Q2 * uT_x) + uR) * ri, phi_col[1] * ri],
             [(Q * ri) * uP_R, (x * uP + sgn(Q2 * uP_x)) * ri, phi_col[2] * ri]]
        return U, D

    def _bounds(self, P, box):


        mesh = self.mesh
        n = len(P)
        P_card = to_card(P)
        i = P[:, 0].astype(int)
        j = P[:, 1].astype(int)

        def as_col(a):
            return to_card(a)[:, None]

        sup_tab = torch.empty((2, len(ELLIPSES), n, 12), dtype=F64, device=DEVICE)
        require(bool((P[:, 2] < 2).all()), "no polar pieces")
        for axis in (0, 1):
            for u, rho in enumerate(ELLIPSES):
                for probe in (1, 0):
                    (c1, r1), (c2, r2) = grids(axis, rho, False, probe)
                    rh, z, r, _ = param_map(P_card, Disc(c1.expand(n, -1), r1), Disc(c2.expand(n, -1), r2), 1)
                    inv_rL = (r + mesh.L0).inv()
                    s = inv_rL * mesh.L0
                    t = r * inv_rL
                    ri = r.inv()
                    x = z * ri
                    Q = rh * ri
                    w = r * r * (1 / mesh.r_c ** 2) + 1.
                    wi = w.inv()
                    xi = Disc.select(as_col(mesh.t_knots[i + 1]) <= .5,
                                     (t - as_col(mesh.t_knots[i])) * (1 / as_col(mesh.half_t[i])) - 1.,
                                     (s - as_col(mesh.s_knots[i + 1])) * (-1 / as_col(mesh.half_t[i])) + 1.)
                    eta = (x - as_col(mesh.x_knots[j])) * (1 / as_col(mesh.half_x[j])) - 1.
                    monitor.disc(w.centre.abs(), True)

                    half_angle = torch.asin((w.radius / w.centre.abs() * (1 + 1e-14)).clamp(max=1))
                    arg_w = .5 * (w.centre.angle().abs() + half_angle) * (1 + 1e-12)
                    arg_bound = torch.where(w.centre.real > w.radius, arg_w, math.inf)
                    sup_list = [xi.ellipse(), eta.ellipse(),
                            ((rh - box[0]) * (2 / (box[1] - box[0])) - 1.).ellipse(),
                            ((z - box[2]) * (2 / (box[3] - box[2])) - 1.).ellipse(),
                            t.upper(), s.upper(), x.upper(), Q.upper(), ri.upper(),
                            (wi * (-1.) + 1.).upper(), wi.upper(), arg_bound]
                    if probe:
                        all_finite = torch.isfinite(torch.stack(sup_list, 2)).all(2).all(1)
                    else:
                        sup_row = torch.stack([a.amax(1) for a in sup_list], 1)
                        sup_row[~all_finite] = math.inf
                        sup_row[~torch.isfinite(sup_row).all(1)] = math.inf
                        sup_tab[axis, u] = sup_row
        return sup_tab

    def _majorants(self, P, box, Sa):



        B = self.bounds(P, box)
        ok_ = torch.isfinite(B).all(3)
        B = torch.where(ok_[..., None], B, 1.)
        bnd = {name: B[..., u].permute(2, 0, 1).reshape(-1) for u, name in enumerate(PARAMETER_NAMES)}
        n_ell = 2 * len(ELLIPSES)
        deg_s, deg_t = self.s_degrees, self.t_degrees
        mono_rz = bnd["ell_r"][:, None, None] ** deg_s[:, None] * bnd["ell_z"][:, None, None] ** deg_s
        maj = (mono_rz.flatten(1) @ Sa).view(-1, self.K, self.nq)
        groups = {}
        for a, key in enumerate(zip(P[:, 0].astype(int).tolist(), P[:, 1].astype(int).tolist())):
            groups.setdefault(key, []).append(a)
        for (i, j), members in groups.items():
            if i >= self.last:
                continue
            active, _, A = self.cell(i, j)
            if len(active) == 0:
                continue
            idx = (torch.tensor(members, dtype=torch.long, device=DEVICE)[:, None] * n_ell
                   + torch.arange(n_ell, device=DEVICE)).flatten()
            mono_tx = bnd["ell_t"][idx][:, None, None] ** deg_t[:, None] * bnd["ell_x"][idx][:, None, None] ** deg_t
            jets_c = (mono_tx.flatten(1) @ A).view(len(idx), len(self.jets), 2, -1).permute(1, 2, 0, 3)

            def bnd_at(name):
                return bnd[name][idx][:, None]

            rad = (bnd_at("x") + bnd_at("Q")).clamp(min=1)
            for mean in (True, False):
                u = (self.mean[active] == mean).nonzero().flatten()
                if len(u) == 0:
                    continue
                ac = active[u]
                U, D = self.form(jets_c[..., u], bnd_at("t"), bnd_at("s"), bnd_at("x"), bnd_at("Q"), bnd_at("inv_r"),
                                 bnd_at("one_minus_w"), bnd_at("inv_w"), mean,
                                 self.k_theta[ac].abs().T, self.w_phase[ac].abs().T, 1)
                amp = torch.exp(self.w_phase[ac].abs().T * abs(self.mesh.beta) * bnd_at("phase"))
                maj[idx[:, None], ac[None], 0] += sum(a * a for a in U).sqrt() * rad * amp
                if D is not None:
                    maj[idx[:, None], ac[None], 1] += sum(a * a for row in D for a in row).sqrt() * rad * rad * amp
        maj_up = (maj * (1 + 1e-9)).view(len(P), 2, len(ELLIPSES), self.K, self.nq)
        return torch.where(ok_[..., None, None], maj_up.permute(1, 2, 0, 3, 4), math.inf)

    def weights_of_pieces(self, P):


        lines = []
        for q in P:
            a_lo, a_hi = q[3], q[4]
            mid = (a_lo + a_hi) / 2
            half_w = (a_hi - a_lo) / 2
            lo_a = boundary_value(int(q[5]), q[6], a_lo)
            lo_b = boundary_value(int(q[5]), q[6], a_hi)
            if int(q[7]) < 2:
                hi_a = boundary_value(int(q[7]), q[8], a_lo)
                hi_b = boundary_value(int(q[7]), q[8], a_hi)
            else:

                apex = boundary_value(2, q[8], mid)
                hi_a = apex + mid / apex * half_w
                hi_b = apex - mid / apex * half_w
            require(abs(lo_a) < 1e9 and abs(lo_b) < 1e9 and abs(hi_a) < 1e9 and abs(hi_b) < 1e9,
                    "boundary values of a piece below 1e9")
            gap_a = max(hi_a - lo_a, 0) + 1e-11
            gap_b = max(hi_b - lo_b, 0) + 1e-11
            lines.append(((gap_a + gap_b) / 2, (gap_b - gap_a) / 2,
                        max(hi_a, hi_b, lo_a, lo_b) * (1 + 1e-12) + 1e-11))
        return np.array(lines)

    def cell_errors(self, box, stored=None):


        mesh = self.mesh
        beyond = math.hypot(box[1], box[3]) > mesh.r_knots[3] * (1 - 1e-9)
        pieces = covers.pieces(mesh, box, cover_ends="slivers") if beyond else None
        if self.family == "b":
            c = stored
            if c is not None:
                for field in ("b", "Xb"):
                    for qm in c[field]:

                        conj_mode = (-qm[0], -qm[1])
                        require(qm in self.modes
                                or (conj_mode in self.modes and bool((c[field][qm] == c[field][conj_mode].conj()).all())),
                                "a stored column of a mode not listed is the conjugate of the listed mode's")
                require(set(c["b"]) == set(c["Xb"]), "b and Xb are stored for the same modes")
                c = dict(c, err2=0)
        else:
            c = self.splines_columns(box, generators=True) if max(box[0], box[2]) < self.splines.tree.radius else None
        n_comp = 12 if self.family == "b" else 3
        d = self.d
        C_st = torch.zeros((self.K, self.k, n_comp, d + 1, d + 1), dtype=C128, device=DEVICE)
        width = box[1] - box[0]
        if c:
            for a, mode in enumerate(self.modes):
                if self.family == "b":
                    if mode in c["b"]:
                        C_st[a, :, :3] = to_card(c["b"][mode], C128)
                        C_st[a, :, 3:] = to_card(c["Xb"][mode], C128)
                elif mode in c["Xi"]:
                    C_st[a] = to_card(c["Xi"][mode], C128)
        err2 = 0 if c is None else c["err2"]

        if not beyond:

            stored_sq = (raised_moduli(C_st, 1e-60) ** 2 * box[1] * (1 + 1e-12)).sum((1, 3, 4))
            stored_sq = torch.stack([stored_sq[:, :3].sum(1), stored_sq[:, 3:].sum(1)], 1)[:, :self.nq]
            self.tail.add_((stored_sq * self.mode_weights).sum(0))
            return stored_sq, stored_sq, 0, err2

        pieces = pieces[pieces[:, 0] < self.last + (c is not None) * 999]
        abs2 = raised_moduli(C_st, 1e-60) ** 2
        require(float(abs2.max()) < 1e40, "stored columns below 1e20")
        norms = self.legendre_norms
        kind_norms = [abs2[:, :, :3].sum((1, 2)).sqrt(), abs2[:, :, 3:].sum((1, 2)).sqrt()][:self.nq]
        col_bound = torch.stack(kind_norms, 1) * (norms[:, None] * norms) / width * (1 + 1e-12)
        col_bound = col_bound.permute(2, 3, 0, 1).reshape((d + 1) ** 2, -1)
        rho = self.ellipses
        rho_axis = (1, -1, 1, 1, 1)
        kept = []
        for _ in range(14):
            if len(pieces) == 0:
                break
            maj = self._majorants(pieces, box, col_bound)

            cheb = (2 * maj / (rho - 1).view(rho_axis) * (rho ** -self.N).view(rho_axis)).amin(1)
            eps_s = 1e-9 * maj.amin(1).amin(0)
            coarse = (cheb * to_card([1., self.lebesgue])[:, None, None, None]).amax((2, 3)) > self.tol / 2
            coarse = (coarse | ~torch.isfinite(cheb).all(3).all(2)).cpu()
            refined = []
            for a in range(len(pieces)):
                if not bool(coarse[:, a].any()):
                    require(float(eps_s[a].max()) < 1e51, "sample errors below 1e51")
                    err_a = ((cheb[0, a] + self.lebesgue * cheb[1, a]) * 2 + eps_s[a]
                             + FLOOR * (eps_s[a] > 0).to(F64))
                    kept.append((pieces[a], err_a))
                else:
                    subs = [pieces[a]]
                    for axis, (c_lo, c_hi) in enumerate(((3, 4), (9, 10))):
                        if bool(coarse[axis, a]):
                            next_subs = []
                            for row in subs:
                                lo, hi = row[c_lo], row[c_hi]
                                mid = (lo + hi) / 2
                                for ends in ((lo, mid), (mid, hi)):
                                    half = row.copy()
                                    half[c_lo], half[c_hi] = ends
                                    next_subs.append(half)
                            subs = next_subs
                    refined.extend(subs)
            pieces = np.array(refined)
        else:
            raise RuntimeError("the pieces of a cell do not converge")
        if not kept:
            return (torch.zeros((self.K, self.nq), dtype=F64, device=DEVICE),
                    torch.zeros((self.K, self.nq), dtype=F64, device=DEVICE), 0, 0)
        return self._quadrature(kept, box, C_st, width, err2)

    def _quadrature(self, kept, box, C_st, width, err2):


        mesh = self.mesh
        d, m, k, K, nq = self.d, self.m, self.k, self.K, self.nq
        kept = sorted(kept, key=lambda e: (e[0][0], e[0][1]))
        rows = np.array([row for row, _ in kept])
        rem = torch.stack([bound for _, bound in kept])
        lin_major = self.weights_of_pieces(rows)
        n = len(rows)
        grid1, grid2 = np.meshgrid(self.nodes, self.nodes, indexing="ij")
        s1 = to_card(grid1.ravel())[None]
        s2 = to_card(grid2.ravel())[None]
        rows_card = to_card(rows)
        rho, z, r, _ = param_map(rows_card, s1.expand(n, -1), s2.expand(n, -1), 0)

        def as_col(c):
            return rows_card[:, c:c + 1]

        v = s1 * ((as_col(4) - as_col(3)) / 2) + (as_col(4) + as_col(3)) / 2

        jac = ((to_card(lin_major[:, 0:1]) + to_card(lin_major[:, 1:2]) * s1)
                  * torch.where(as_col(2) == 1, v.clamp(min=0), to_card(lin_major[:, 2:3]))
                  * ((as_col(4) - as_col(3)) * (as_col(10) - as_col(9)) / 4)
                  * to_card(np.outer(self.weights, self.weights).ravel())
                  * (1 + 1e-10))
        n_comp = C_st.shape[2]

        C_nodes = C_st.permute(3, 4, 0, 1, 2).contiguous()
        C_mat = torch.view_as_real(C_nodes).reshape((d + 1) ** 2, -1)
        gauss_sq = torch.zeros((n, K, nq), dtype=F64, device=DEVICE)
        batch_cap = max(1, int(self.chunk) // m ** 2)
        with monitor.free():
            start = 0
            while start < n:
                stop = start + 1
                while stop < n and stop - start < batch_cap and bool((rows[stop, :2] == rows[start, :2]).all()):
                    stop += 1
                i, j = int(rows[start, 0]), int(rows[start, 1])
                rh_ = rho[start:stop].reshape(-1)
                z_ = z[start:stop].reshape(-1)
                r_ = r[start:stop].reshape(-1)
                n_nodes = len(r_)
                P_rho = legendre_values((rh_ - box[0]) * (2 / width) - 1, d + 1) * self.legendre_norms / width ** .5
                P_z = legendre_values((z_ - box[2]) * (2 / width) - 1, d + 1) * self.legendre_norms / width ** .5

                basis = (P_rho[:, :, None] * P_z[:, None]).view(n_nodes, -1)
                diff = -torch.view_as_complex((basis @ C_mat).view(n_nodes, K, k, n_comp, 2))
                if i < self.last:
                    active, V, _ = self.cell(i, j)
                else:
                    active = ()
                if len(active):
                    t = r_ / (r_ + mesh.L0)
                    s = mesh.L0 / (r_ + mesh.L0)
                    x = z_ / r_
                    Q = rh_ / r_
                    if mesh.t_knots[i + 1] <= .5:
                        xi = (t - mesh.t_knots[i]) / mesh.half_t[i] - 1
                    else:
                        xi = 1 - (s - mesh.s_knots[i + 1]) / mesh.half_t[i]
                    eta = (x - mesh.x_knots[j]) / mesh.half_x[j] - 1
                    require(float(xi.abs().max()) < 1 + 1e-6 and float(eta.abs().max()) < 1 + 1e-6,
                            "nodes lie in their state cell")
                    J = torch.view_as_complex(
                        ((legendre_values(xi, self.nb)[:, :, None] * legendre_values(eta, self.nb)[:, None])
                         .view(n_nodes, -1) @ V).view(n_nodes, len(self.jets), 2, len(active), k, 2)).permute(1, 2, 0, 3, 4)

                    def lift(y):
                        return y[:, None, None]

                    y = (r_ / mesh.r_c) ** 2
                    x, Q = lift(x), lift(Q)

                    def to_cyl(A):

                        return [Q * A[0] + x * A[1], A[2], x * A[0] - Q * A[1]]

                    for mean in (True, False):
                        u = (self.mean[active] == mean).nonzero().flatten()
                        if len(u) == 0:
                            continue
                        ac = active[u]
                        U, D = self.form(J[:, :, :, u], lift(t), lift(s), x, Q, lift(1 / r_),
                                         lift(y / (1 + y)), lift(1 / (1 + y)), mean,
                                         self.k_theta[ac][None], self.w_phase[ac][None], 0)
                        F = to_cyl(U)
                        if D is not None:
                            D = [to_cyl(row) for row in D]
                            D = [to_cyl([D[0][c], D[1][c], D[2][c]]) for c in range(3)]
                            F = F + [D[c][e] for e in range(3) for c in range(3)]
                        diff[:, ac] += (torch.stack(F, 3)
                                     * torch.exp(.5j * mesh.beta * self.w_phase[ac][None] * lift(torch.log1p(y)))[..., None])
                if self.family == "X":
                    root_w = (jac[start:stop].reshape(-1, 1) * self.mode_weights.T).sqrt()
                    Y = torch.view_as_real(diff * root_w[:, :, None, None]).permute(2, 0, 1, 3, 4).reshape(k, -1)
                    self.gram.add_(Y @ Y.T)
                    self.gram_length = max(self.gram_length, Y.shape[1])
                    self.gram_additions += 1
                abs2 = (diff.real ** 2 + diff.imag ** 2).sum(2)
                by_field = [abs2[..., :3].sum(2), abs2[..., 3:].sum(2)][:nq]
                diff = torch.stack(by_field, 2)
                gauss_sq[start:stop] = (diff.view(stop - start, m * m, K, nq) * jac[start:stop, :, None, None]).sum(1)
                start = stop
            gauss_sq = torch.where(rem > 0, gauss_sq.clamp(min=FLOOR ** 2), gauss_sq)
            require(bool(((rem > 0) | (gauss_sq == 0)).all()),
                    "quadrature sums vanish where the rem bound does")
        self.tail.add_(((rem ** 2 * jac.sum(1)[:, None, None]) * self.mode_weights).sum((0, 1)))
        return (((gauss_sq.sqrt() + rem * jac.sum(1).sqrt()[:, None, None]) ** 2).sum(0) * (1 + 5e-4),
                gauss_sq.sum(0), len(rows), err2)


def family_part(errors, cells, part, parts, stored_columns=None):


    radius = max(errors.mesh.r_knots[errors.last], errors.splines.tree.radius)
    keys = sorted(q for q in cells if math.hypot(cells[q][0], cells[q][2]) < radius)[part::parts]
    e2, quadrature = [], []
    rounding = 0
    totals = [0, 0]
    monitor.start()
    for q in keys:
        a, b, _, e = errors.cell_errors(cells[q], stored_columns(q) if errors.family == "b" else None)
        ops, events, _ = monitor.report()
        totals[0] += ops
        totals[1] += events
        e2.append(a)
        quadrature.append(b)
        if e:
            rounding += np.array([e["Xi"], e["Xc"]] if errors.family == "X" else [e["b"], e["Xb"]])
        else:
            rounding += np.zeros(2)
    ops, events, _ = monitor.report()
    totals[0] += ops
    totals[1] += events
    monitor.stop()
    return dict(keys=np.array(keys), modes=np.array(errors.modes),
                e2=torch.stack(e2).cpu().numpy(), quadrature=torch.stack(quadrature).cpu().numpy(),
                rounding2=np.asarray(rounding, float), range_ops=totals[0], range_events=totals[1],
                gram=errors.gram.cpu().numpy(), gram_length=errors.gram_length,
                gram_additions=errors.gram_additions, tail=errors.tail.cpu().numpy(),
                radius=radius, boxes=np.array([cells[q] for q in keys]))
