













import numpy as np

from ..arith.checks import require
from ..exterior.labels import SQRT_7_2, UPWARD, spelled

SHARES = (0., .125, .25, .5, .75, .9)


def _cells_near_plane(box, z0, height_fraction):

    return [p for p in range(len(box))
            if box[p, 0] > 0 and box[p, 2] < max(float(z0), float(height_fraction) * box[p, 1])]


def _rectangles(box, cells, number_of_layers):

    whole = [(p, box[p, 2], box[p, 3]) for p in cells]
    layered = []
    for p in cells:
        z_1, z_2 = box[p, 2], box[p, 3]
        for i in range(number_of_layers):
            layered.append((p, z_1 + (z_2 - z_1) * i / number_of_layers,
                            z_1 + (z_2 - z_1) * (i + 1) / number_of_layers))
    return whole + layered


def admissible_charges(enc, cc, tail_passed, *, n_max, layers, fraction, z0, height_fraction):











    require(tail_passed, "the tail tests of the weights passed")
    levels = enc.levels
    require(len(levels) == 1 and bool(np.all(np.asarray(cc.zone) == 1))
            and bool(np.all(np.asarray(cc.table.top_block) == levels[0])),
            "one level: every cell resolves exactly the blocks |l| <= l_*")
    l_star = levels[0]
    number_of_layers = int(layers)
    share_taken = float(fraction)
    require(1 <= n_max <= l_star and number_of_layers >= 1 and 0 < share_taken < 1,
            "need 1 <= n_max <= l_*, layers >= 1, 0 < fraction < 1")

    box = cc.box
    cells = _cells_near_plane(box, z0, height_fraction)
    rectangles = _rectangles(box, cells, number_of_layers)


    blocks = []
    for p, z_a, z_b in rectangles:
        meets = ((cc.rho_low <= box[p, 1]) & (cc.rho_high >= box[p, 0])
                 & (cc.z_low <= z_b) & (cc.z_high >= z_a))
        blocks.append(np.nonzero(meets.ravel())[0])
    require(all(len(block) > 0 for block in blocks), "every rectangle meets the mesh")
    block_lengths = np.array([len(block) for block in blocks])
    mesh_cells = np.concatenate(blocks)
    rectangle_of_cell = np.repeat(np.arange(len(rectangles)), block_lengths)
    block_starts = np.concatenate(([0], np.cumsum(block_lengths)[:-1]))

    lam = enc.lam

    def on_mesh_cells(x):

        return (x + 0 * lam).ravel()[mesh_cells]

    L0, L0sq = enc.L0, enc.L0sq
    s_up, s_lo, t_up, inv_t, Q_up = enc.s_up, enc.s_lo, enc.t_up, enc.inv_t, enc.Q_up
    first = enc.first
    gradomega_first = enc.gradomega_first
    grad_omega_sup = enc.potentials['gradomega_nonmean_sup']
    g0 = enc.potentials['g0']


    s_floor = np.maximum(s_lo, L0 / (1.5 * cc.H + L0))
    velocity_scale = on_mesh_cells(L0sq / s_floor ** 2) * UPWARD
    s_lo_or_one = np.where(first, s_lo, 1)
    gradient_bound = np.where(first, gradomega_first / s_lo_or_one,
                              s_up ** 2 * grad_omega_sup * inv_t / L0sq)
    cross_term_squared = on_mesh_cells(SQRT_7_2 ** 2 * np.where(
        first, gradomega_first ** 2 * L0sq / s_lo_or_one ** 2,
        (s_up ** 2 * g0 * inv_t / L0) ** 2)) * UPWARD
    charges = cc.charges
    far_charge = np.where(charges[2] > 0, charges[2] * L0sq / s_floor ** 2, 0.)
    scaled_gradient_bound = enc.scaled_gradient(grad_omega_sup)
    omega_1 = enc.Omega1
    m = enc.m


    gradient_term_A = .5 * SQRT_7_2 * gradient_bound * cc.ell_hi
    gradient_term_B = .5 * SQRT_7_2 * s_up * scaled_gradient_bound / cc.ell_lo
    s_lo_sq = s_lo ** 2

    def largest_admissible_charge(A, B):

        return np.where(A > 1e-9,
                        (B - cross_term_squared / (4 * np.maximum(A, 1e-9))) / velocity_scale, -1.)

    rows, layer_rows = [], []
    smallest_charge = 9e99
    for v_q in range(l_star + 1 - n_max, l_star + 1):
        e_c, e_omega, a_omega, a_s, B_q, _ = cc.coefficient_bounds(l_star + 1, v_q)
        require(bool(np.all(e_omega >= 0)) and bool(np.all(enc.class_functions[(1, 0)][1] >= enc.c)),
                "e^omega >= 0 and theta >= c")
        for n in range(l_star + 1 - v_q, n_max + 1):
            k = n * m
            k_minus_one_sq = (k - 1) ** 2 / (t_up * Q_up) ** 2
            k_minus_two_sq = (k - 2) ** 2 / (t_up * Q_up) ** 2
            omega_term = e_omega * k_minus_one_sq * s_lo_sq / L0sq
            e_c_term = np.maximum(e_c, 0) * k_minus_two_sq * s_lo_sq / L0sq
            A_omega = a_omega - lam + omega_term - charges[0]
            room_A = a_s - gradient_term_A - charges[1] + 2 * np.minimum(A_omega, 0) + e_c_term
            room_B = B_q - gradient_term_B - far_charge

            coefficients = []
            for share in SHARES:
                trial_charge = share * np.maximum(room_A, 0)
                magnitude_A = (np.abs(a_s) + gradient_term_A + charges[1]
                               + 2 * (np.abs(a_omega) + lam + omega_term + charges[0])
                               + e_c_term + trial_charge)
                magnitude_B = np.abs(B_q) + gradient_term_B + far_charge + trial_charge * k_minus_one_sq
                A = on_mesh_cells(room_A - trial_charge - 1e-11 * (np.abs(a_s) + np.abs(a_omega) + 1)
                                  - 1e-13 * magnitude_A)
                B = on_mesh_cells((room_B + trial_charge * k_minus_one_sq)
                                  - 1e-11 * (np.abs(B_q) + L0sq * (l_star + 1) * omega_1)
                                  - 1e-13 * magnitude_B)
                coefficients.append((A, B))

            best = np.max([largest_admissible_charge(A, B) for A, B in coefficients], axis=0)
            b = np.maximum(np.minimum.reduceat(best, block_starts) * share_taken, 0)
            require(bool(np.all(np.isfinite(b))), "finite charges")


            charge = b[rectangle_of_cell] * velocity_scale * UPWARD
            holds = np.zeros(len(mesh_cells), dtype=bool)
            for A, B in coefficients:
                B_charged = B - charge - 1e-13 * (np.abs(B) + charge)
                holds |= (A >= 0) & (B_charged >= 0) & (4 * A * B_charged >= cross_term_squared * UPWARD)
            require(bool(np.all(holds)),
                    f"n = {n}, v_q = {v_q}: the pointwise inequality with the charge b fails on a mesh cell")
            smallest_charge = min(smallest_charge, float(b.min()))

            for i, (p, z_a, z_b) in enumerate(rectangles):
                key = [int(x) for x in cc.cell_keys[cc.column[p]]]
                if i < len(cells):
                    rows.append([key, -n, v_q, float(b[i])])
                else:
                    layer_rows.append([key, -n, v_q, float(z_a), float(z_b), float(b[i])])

    summary = dict(c_test=spelled(enc.c), c_mu=spelled(enc.c_mu), w0=spelled(enc.weights['w0']),
                   l_star=int(l_star), Omega1_low=spelled(omega_1 * UPWARD),
                   Omega1_high=spelled(m * enc.a_hi), layers=number_of_layers,
                   smallest_charge=smallest_charge, passed=True)
    return rows, layer_rows, summary
