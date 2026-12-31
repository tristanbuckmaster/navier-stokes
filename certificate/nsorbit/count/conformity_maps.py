









import numpy as np
from flint import arb

from nsorbit.arith.precision import working_precision


TINY = 2.0 ** -400
HUGE = 2.0 ** 60

RAD_NEGLIGIBLE = 1e-319


def side_sizes(q):

    return 6 * q + 5, 6 * q + 8


def local_slots(units, q):

    r0, r1, z0, z1 = units
    n_r, n_z = side_sizes(q)
    sides = [(('R', r0, z0, z1), n_r), (('R', r1, z0, z1), n_r),
             (('Z', z0, r0, r1), n_z), (('Z', z1, r0, r1), n_z)]
    out = [(key, s) for key, n in sides for s in range(n)]
    for corner in ((r0, z0), (r1, z0), (r0, z1), (r1, z1)):
        out.extend((corner, s) for s in range(4))
    return out


def unused(key, slot, t, q):



    if len(key) == 4:
        if key[0] == 'R' and key[1] == 0:
            return True
        lowest = 0 if key[0] == 'R' else 2 * (q + 2)
        return t == 0 and slot == lowest
    return key[0] == 0 or (t != 0 and slot == 3)


def zero_on_plane(key, slot, t, q):

    if t != 0:
        return False
    if len(key) == 4:
        return key[0] == 'Z' and key[1] == 0 and q + 2 <= slot < 3 * (q + 2) + q + 1
    return key[1] == 0 and slot >= 1


def selection_holds(T, slots, columns, t, q):


    pick = np.argmax(T, axis=1)
    for i in range(T.shape[0]):
        y = slots[i]
        row = T[i]
        if row.any():
            good = columns[pick[i]] == y and row.sum() == 1
        else:
            good = unused(*y, t, q) or zero_on_plane(*y, t, q)
        if not good:
            return False
    return set(np.unique(T).tolist()) <= {0.0, 1.0}


def ball_map_holds(T, B, slots, columns, t, q, fields):



    mag = np.abs(B)
    ok = bool(np.all(B[0] == T)
              and np.all((B[:2] == 0) | (mag[:2] >= TINY))
              and np.all((B[2] <= RAD_NEGLIGIBLE) | (B[2] >= TINY))
              and mag.max() < HUGE)
    column_data = [fields.data(key, t)[slot] for key, slot in columns]
    w = 0.0
    for i in range(B.shape[1]):
        key, slot = slots[i]
        if unused(key, slot, t, q):
            continue
        support = np.nonzero((B[0, i] != 0) | (B[1, i] != 0) | (B[2, i] != 0))[0]
        image = arb(0)
        for a in support:
            entry = (arb(float(B[0, i, a])) + arb(float(B[1, i, a]))) + arb(0, float(B[2, i, a]))
            image = image + entry * column_data[a]
        diff = image - fields.data(key, t)[slot]
        ok = ok and diff.contains(0)
        scale = sum(mag[0, i, a] * abs(float(column_data[a].mid())) for a in support)
        if scale != 0:
            w = max(w, float(diff.rad()) / scale)
    return ok, w


def check_cells(cells, mesh, cell_table, selections, ball_maps, ids, slot_of, fields, q):






    n_sel = n_ball = 0
    worst = 0.0
    failed = []
    with working_precision(400):
        for K in cells:
            slots = local_slots(mesh.box_units(K), q)
            seen = set()
            for j in range(cell_table[K]['J'] + 1):
                T = selections[K][j]
                B = ball_maps[K][j]
                t = min(j, 1)
                columns = [slot_of[int(g)][0:2] for g in ids[K][j]]
                mirror = [slot_of[int(g)] for g in ids[K][-j]]
                same_mode = all(slot_of[int(g)][2] == j for g in ids[K][j])
                if not (same_mode and mirror == [(key, slot, -j) for key, slot in columns]):
                    failed.append((K, j, 'ids'))
                signature = (t, tuple(columns), id(T), id(B))
                if signature in seen:
                    continue
                seen.add(signature)
                if B is None:
                    n_sel += 1
                    ok = selection_holds(np.asarray(T), slots, columns, t, q)
                else:
                    n_ball += 1
                    ok, w = ball_map_holds(T, B, slots, columns, t, q, fields)
                    worst = max(worst, w)
                if not ok:
                    failed.append((K, j))
    return n_sel, n_ball, worst, failed
