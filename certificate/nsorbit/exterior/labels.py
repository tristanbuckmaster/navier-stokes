









from fractions import Fraction

import numpy as np

from ..arith.checks import require

UPWARD = 1 + 1e-11
SQRT_7_2 = 3.5 ** .5 * (1 + 1e-15)
NO_PASS = 10 ** 6


def spelled(x):

    return Fraction(repr(float(x)))


def lowered(*terms):

    return sum(terms) - 1e-11 * sum(abs(t) for t in terms)


def pointwise_test(e, e_om, a_om, a_s, a_v, lam, g0, gp, ell, charge, g_D, x1, x2, kappa):






    A_om = lowered(a_om, -lam, -charge[0], e_om * x1)
    A = lowered(a_s, -.5 * kappa * gp * ell * UPWARD, -charge[1], -g_D, 2 * np.minimum(A_om, 0), e * x2)
    B = lowered(a_v, -.5 * kappa * gp / ell * UPWARD, -charge[2])
    C = kappa * g0 * UPWARD
    return (e >= 0) & (e_om >= 0) & (((lowered(A * x1, -B) >= 0) & (lowered(A * x1, B, -C * np.sqrt(x1) * UPWARD ** 2) >= 0))
                                     | ((A >= 0) & (B >= 0) & (4 * A * B >= C * C * UPWARD ** 2)))


def _values_on_cells(data, names, cell_keys, cell_boxes):

    row_of_cell = {tuple(int(t) for t in cell): row for row, cell in enumerate(np.asarray(data["cell"]))}
    require(set(row_of_cell) == set(cell_keys), "one row for every cell")
    rows = np.array([row_of_cell[key] for key in cell_keys], dtype=int)
    row_boxes = np.asarray(data["box"], dtype=float)[rows]
    require(row_boxes.shape == cell_boxes.shape and bool((row_boxes == cell_boxes).all()), "the rows carry the boxes of the cells")
    values = [np.asarray(data[name], dtype=float)[rows] for name in names]
    require(all(np.isfinite(v).all() and (v >= 0).all() for v in values), "finite non-negative data on the cells")
    return rows, values


def exterior_labels(enc, cells, table, suprema, global_charges, *, a_lo, a_hi, kappa):







    cell_keys = sorted(cells["cells"])
    n_cells = len(cell_keys)
    m = int(cells["m"])
    levels = [int(v) for v in table["levels"]]
    top_level = levels[-1]
    depths = np.asarray(table["depths"])
    require(set(table["cell_column"]) == set(cell_keys), "the tables have a column for every cell")
    column = np.array([table["cell_column"][key] for key in cell_keys], dtype=int)
    l_K = np.minimum(np.asarray(table["top_block"])[column], top_level)
    require((l_K == np.asarray(levels)[np.asarray(table["zone"])[column] - 1]).all(), "lmax(K) is the level of its zone")
    base = np.asarray(table["base"], dtype=float)[..., column]
    grade_l = np.asarray(table["grade_l"], dtype=float)[..., column]
    grade_shift = np.asarray(table["grade_shift"], dtype=float)[..., column]
    cell_boxes = np.array([cells["cells"][key]["box"] for key in cell_keys], dtype=float)

    _, (ell, a_D, a_D_low, g_D, N_low) = _values_on_cells(
        global_charges, ("ell", "charges", "charges_low", "gD", "n_low"), cell_keys, cell_boxes)
    l_b = int(global_charges["lb"])
    supremum_rows, (ell_suprema, g0, gp) = _values_on_cells(suprema, ("ell", "g0", "gp"), cell_keys, cell_boxes)
    lam = np.maximum(np.asarray(suprema["lam"], dtype=float)[supremum_rows], 0)
    require((ell == ell_suprema).all() and (ell > 0).all() and np.isfinite(lam).all() and (a_D_low <= a_D).all(),
            "one length per cell, lengths > 0, finite lam, aDlow <= aD")
    kappa_7 = float(kappa) * UPWARD
    require(kappa_7 >= 3.5 ** .5 * UPWARD, "kappa >= 7/2^(1/2)")
    J_K = np.array([cells["cells"][key]["J"] for key in cell_keys], dtype=int)
    r_2 = cell_boxes[:, 1]
    require((grade_l[:, 1] <= 0).all() and (grade_shift[:, 1] <= 0).all(), "the graded corrections of e^omega are <= 0")

    def table_bounds(l_mode, l_partner):

        a, b = enc.level(l_mode), enc.level(l_partner)
        bounds = base[:, a, b].copy()
        for grade, level_index, l in ((grade_l, a, l_mode), (grade_shift, b, l_partner)):
            if level_index < len(levels):
                g = grade[np.searchsorted(depths, levels[level_index] - l, "right") - 1, :, level_index]
                bounds[1] += g[0]
                bounds[3] += g[2] + 2 * g[1]
                bounds[4] += g[3]
        return bounds


    pointwise_pass = {}
    for l in range(top_level + 1):
        bounds_by_partner = np.stack([table_bounds(l, l_partner) for l_partner in range(top_level + 2)])
        require(np.isfinite(bounds_by_partner[:, :, l_K >= l]).all(), "finite table entries for the resolved blocks")
        n_values = np.arange(1, max(l + top_level + 1, J_K.max() + 1) + 1)
        require(((N_low < n_values[-1]) | (a_D_low == a_D).all(axis=1)).all(),
                "the last n, which stands for all larger |n|, pays the larger charge")
        for side, sign in ((0, 1), (1, -1)):
            partner = np.minimum(np.abs(l - sign * n_values), top_level + 1)
            e, e_om, a_om, a_s, a_v = np.moveaxis(bounds_by_partner[partner], 1, 0)
            k = (n_values * m)[:, None]
            x1 = (k - 1.) ** 2 / r_2 ** 2 / UPWARD
            x2 = (k - 2.) ** 2 / r_2 ** 2 / UPWARD
            low = n_values[:, None] <= N_low
            charge = [np.where(low, a_D_low[:, q], a_D[:, q]) * UPWARD for q in range(3)]
            pointwise_pass[side, l] = pointwise_test(e, e_om, a_om, a_s, a_v, lam, g0, gp, ell, charge,
                                                     g_D * UPWARD * (l <= l_b), x1, x2, kappa_7)

    w0 = float(enc.weights["w0"])
    c = enc.c
    require(list(enc.levels) == levels and (float(table["c"]), float(table["w0"])) == (enc.c, w0),
            "the enclosures, the tables and the weights belong together")
    square_side = float(cells["H0"])
    require(r_2.max() == cell_boxes[:, 3].max() == square_side, "the cells fill [0, H0]^2")

    BT, BX, L0, L0sq = enc.BT, enc.BX, enc.L0, enc.L0sq
    n_t, n_x = len(BT) - 1, len(BX) - 1
    r_upper = np.concatenate((L0 * BT[1:-1] / (1 - BT[1:-1]), [np.inf]))
    x_lower, x_upper = BX[:-1], BX[1:]
    rho_max = np.nan_to_num(np.outer(r_upper, np.sqrt(1 - x_lower * x_lower)), nan=np.inf, posinf=np.inf) * (1 + 1e-12)
    z_max = np.nan_to_num(np.outer(r_upper, x_upper), nan=0, posinf=np.inf) * (1 + 1e-12)
    beyond_square = (rho_max >= square_side) | (z_max >= square_side)
    require(not beyond_square[0].any(), "the first radial ring of the mesh lies inside [0, H0]^2")
    c_ex = float(enc.weights["cex"])
    require(0 < c_ex < 1e6 and int(enc.potentials["m"]) == m and l_b <= levels[0], "0 < cex, one m, lb <= l_1")
    l_1 = levels[0]
    P_gp = enc.potentials["gradomega_nonmean_sup"]
    P_g0 = enc.potentials["g0"]
    s_up, inv_t, t_up = enc.s_up, enc.inv_t, enc.t_up
    gradient_potential = s_up ** 2 * P_gp * inv_t / L0sq
    c_0 = float((SQRT_7_2 * s_up ** 2 * P_g0 * inv_t / L0 * t_up)[beyond_square].max()) * UPWARD ** 2

    def flat(values):
        return np.broadcast_to(values, (n_t, n_x)).ravel()


    r_lower = L0 * BT[:-1] / (1 - BT[:-1])
    rho_min = np.outer(r_lower, np.sqrt(1 - x_upper * x_upper)) * (1 - 1e-12)
    z_min = np.outer(r_lower, x_lower) * (1 - 1e-12)
    r_1, z_1, z_2 = cell_boxes[:, 0], cell_boxes[:, 2], cell_boxes[:, 3]
    mesh_parts, cell_parts = [], []
    for ring in range(n_t):
        meets = ((r_1 <= rho_max[ring][:, None]) & (r_2 >= rho_min[ring][:, None])
                 & (z_1 <= z_max[ring][:, None]) & (z_2 >= z_min[ring][:, None]))
        q, p = np.nonzero(meets)
        mesh_parts.append(ring * n_x + q)
        cell_parts.append(p)
    pair_mesh = np.concatenate(mesh_parts)
    pair_cell = np.concatenate(cell_parts)
    require(len(np.unique(pair_cell)) == n_cells, "every cell meets the potential mesh")
    r_pair = np.minimum(r_2[pair_cell], flat(rho_max)[pair_mesh])
    s_upper_pair = flat(s_up)[pair_mesh]
    s_lower_pair = np.maximum(flat(enc.s_lo)[pair_mesh],
                              L0 / (np.hypot(r_2[pair_cell], z_2[pair_cell]) * UPWARD + L0))
    lam_pair = np.minimum(lam[pair_cell], flat(enc.lam)[pair_mesh] * UPWARD)
    g0_pair = np.minimum(g0[pair_cell], flat(enc.g0)[pair_mesh] * UPWARD)
    gp_pair = np.minimum(gp[pair_cell], flat(enc.gp)[pair_mesh] * UPWARD)
    n_tried = n_rescued = 0
    for (side, l), passes in pointwise_pass.items():
        n_column = np.arange(1, len(passes) + 1)[:, None]
        retry = np.nonzero((~passes & (n_column > J_K) & (l_K >= l)).any(axis=1))[0] + 1
        for n in retry:
            failing = ~passes[n - 1] & (n > J_K) & (l_K >= l)
            selected = failing[pair_cell]
            mesh_cell, cell = pair_mesh[selected], pair_cell[selected]
            l_partner = min(abs(l - (1, -1)[side] * n), top_level + 1)
            theta_low, theta_up, d2_theta, varpi_low, varpi_up, d2_varpi = (
                flat(f)[mesh_cell] for f in enc.class_functions[(enc.level(l), enc.level(l_partner))])
            U = enc.contributions[+1][l].reshape(4, -1)[:, mesh_cell]
            M = enc.contributions[-1][l_partner].reshape(4, -1)[:, mesh_cell]
            B_partner = lowered(U[3], M[3], -d2_varpi)
            k = n * m
            low = n <= N_low[cell]
            holds = pointwise_test(
                np.maximum(lowered(theta_low, -c), 0),
                lowered(1., -(U[0] + M[0]) * UPWARD, -theta_up),
                lowered(.25, U[1], M[1], -varpi_up),
                lowered(varpi_low, -d2_theta, -c * w0 * UPWARD, U[2], M[2]),
                np.where(B_partner < 0, B_partner * s_upper_pair[selected] ** 2 * UPWARD,
                         B_partner * s_lower_pair[selected] ** 2 / UPWARD) / L0sq,
                lam_pair[selected], g0_pair[selected], gp_pair[selected], ell[cell],
                [np.where(low, a_D_low[cell, q], a_D[cell, q]) * UPWARD for q in range(3)],
                g_D[cell] * UPWARD * (l <= l_b),
                (k - 1.) ** 2 / r_pair[selected] ** 2 / UPWARD,
                (k - 2.) ** 2 / r_pair[selected] ** 2 / UPWARD,
                kappa_7)
            rescued = failing & (np.bincount(cell[~holds], minlength=n_cells) == 0)
            passes[n - 1] |= rescued
            n_tried += int(failing.sum())
            n_rescued += int(rescued.sum())


    first_passing_n = {}
    for (side, l), passes in pointwise_pass.items():
        last_failure = np.where(passes.all(axis=0), 0, len(passes) - (~passes[::-1]).argmax(axis=0))
        first_passing_n[side, l] = np.where(passes[-1], np.maximum(last_failure + 1, J_K + 1), NO_PASS)
    entries = {}
    for index, key in enumerate(cell_keys):
        labels = []
        for side in (0, 1):
            start = 0
            for l in range(1, l_K[index] + 2):
                if l > l_K[index] or first_passing_n[side, l][index] != first_passing_n[side, start][index]:
                    if first_passing_n[side, start][index] < NO_PASS:
                        n_first = int(first_passing_n[side, start][index])
                        if side == 0:
                            labels.append([n_first, None, start, l - 1, "pt", None])
                        else:
                            labels.append([None, -n_first, start, l - 1, "pt", None])
                    start = l
        entries[",".join(str(int(t)) for t in key)] = labels


    outside = beyond_square.ravel().nonzero()[0]
    lam_ext = flat(enc.lam)[outside] * UPWARD
    gp_ext = .5 * SQRT_7_2 * flat(gradient_potential)[outside] * c_ex * UPWARD
    gp_ext_dual = .5 * SQRT_7_2 * flat(s_up * enc.scaled_gradient(P_gp))[outside] / c_ex * UPWARD

    def exterior_coefficients(l_mode, l_partner):

        theta_low, theta_up, d2_theta, varpi_low, varpi_up, d2_varpi = (
            flat(f)[outside] for f in enc.class_functions[(0, enc.level(l_partner))])
        U = enc.contributions[+1][l_mode].reshape(4, -1)[:, outside]
        M = enc.contributions[-1][l_partner].reshape(4, -1)[:, outside]
        e_om = lowered(1., -(U[0] + M[0]) * UPWARD, -theta_up)
        A_om = lowered(.25, U[1], M[1], -varpi_up, -lam_ext)
        A = lowered(varpi_low, -d2_theta, -c * w0 * UPWARD, U[2], M[2], -gp_ext, 2 * np.minimum(A_om, 0))
        B = lowered(U[3], M[3], -d2_varpi, -gp_ext_dual)
        require(np.isfinite(e_om).all() and np.isfinite(A).all() and np.isfinite(B).all(), "finite exterior bounds")
        return e_om, A, B


    diagonal = [exterior_coefficients(l, l) for l in range(l_1 + 1)]
    a_min = min(float(A.min()) for _, A, _ in diagonal)
    b_0 = max(float((np.maximum(-B, 0) * flat(t_up)[outside] ** 2).max()) for _, _, B in diagonal) * UPWARD
    e_min = min(float(e_om.min()) for e_om, _, _ in diagonal)
    need = (b_0 / 2 + c_0 / 2 ** .5) * UPWARD ** 2
    zero_n = dict(a=a_min, b0=b_0, c0=c_0, H=Fraction(2), need=need, e=e_min, ok=bool(e_min >= 0 and a_min >= need))


    C_ext = flat(SQRT_7_2 * s_up ** 2 * P_g0 * inv_t / L0)[outside] * UPWARD ** 2
    radius = flat(t_up * enc.Q_up)[outside] * UPWARD
    failures = []
    margin = 9
    for l in range(l_1 + 1):
        for l_partner in range(enc.n_classes):
            n = abs(l_partner - l) or 2 * l
            if n == 0:
                continue
            e_om, A, B = exterior_coefficients(l, l_partner)
            x = (n * m - 1.) ** 2 / radius ** 2 / UPWARD
            middle = lowered(A * x, B, -C_ext * np.sqrt(x) * UPWARD)
            holds = (e_om >= 0) & (((lowered(A * x, -B) >= 0) & (middle >= 0))
                                   | ((A >= 0) & (B >= 0) & (4 * A * B >= C_ext * C_ext * UPWARD)))
            ratio = middle / x
            margin = min(margin, float(ratio.min()))
            if not holds.all():
                worst_cell = outside[np.where(holds, 9, np.minimum(ratio, e_om)).argmin()]
                failures.append((l, l_partner, n, int((~holds).sum()), float(r_lower[worst_cell // n_x]),
                                 float(BX[worst_cell % n_x]), float(ratio.min()), float(e_om.min())))
    nonzero_n = dict(ok=not failures, n_fail=len(failures), first=failures[:12], margin=margin)

    entries["exterior"] = (([[0, 0, 0, l_1, "ext", "2"]] if zero_n["ok"] else [])
                           + ([[1, None, 0, l_1, "pt", None], [None, -1, 0, l_1, "pt", None]] if nonzero_n["ok"] else []))
    return dict(entries=entries, exterior={"zero_n": zero_n, "nonzero_n": nonzero_n},
                rescue=dict(tried=n_tried, passed=n_rescued),
                c_test=spelled(enc.c), c_mu=spelled(enc.weights["c_mu"]), w0=spelled(w0), kappa=spelled(kappa),
                cex=spelled(c_ex), Omega1_low=m * Fraction(a_lo), Omega1_high=m * Fraction(a_hi),
                passed=zero_n["ok"] and nonzero_n["ok"])
