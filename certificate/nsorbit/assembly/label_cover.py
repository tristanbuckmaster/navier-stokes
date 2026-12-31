







from fractions import Fraction

import numpy as np

from nsorbit.data import require


UNBOUNDED = 10**6
POINTWISE, EXTERIOR = "pt", "ext"
EXTERIOR_REGION = "ext"


def _rectangle(entry):

    n_lo, n_hi, l_lo, l_hi = entry[:4]
    return (-UNBOUNDED if n_lo is None else n_lo,
            UNBOUNDED if n_hi is None else n_hi,
            l_lo,
            UNBOUNDED if l_hi is None else l_hi)


def _well_formed(cells, labels, rows):


    if set(labels) - set(rows):
        return False
    for region, entries in rows.items():
        for e in entries:
            n_lo, n_hi, l_lo, l_hi, label, h = e
            if not all(type(v) is int for v in (n_lo, n_hi, l_lo, l_hi)):
                return False
            if not (n_lo <= n_hi and 0 <= l_lo <= l_hi):
                return False
            if (label, h is None) not in ((POINTWISE, True), (EXTERIOR, False)):
                return False
    for entries in labels.values():
        for e in entries:
            if any(v is not None and abs(v) >= UNBOUNDED for v in e[:4]):
                return False
    return all(region == EXTERIOR_REGION and e[0] == e[1] == 0 and Fraction(e[5]) == 2
               for region, entries in rows.items() for e in entries if e[4] == EXTERIOR)


def _cuts(values, first, last):


    finite = lambda v: abs(v) < UNBOUNDED
    return sorted(set(range(first, last + 1)) | {v for v in values if finite(v - 1) and finite(v)})


def _exterior_shape(corners, outside):



    rest = corners[outside]
    breaks = np.unique(corners[:, :2])
    heights, staircase = [], True
    for r0, r1 in zip(breaks[:-1], breaks[1:]):
        strip = rest[(rest[:, 0] <= r0) & (rest[:, 1] >= r1)]
        top = int(strip[:, 3].max()) if len(strip) else 0
        heights.append(top)
        staircase &= int((strip[:, 3] - strip[:, 2]).sum()) == top
    staircase &= all(a >= b for a, b in zip(heights, heights[1:])) and heights[0] > 0
    width = int(rest[:, 1].max()) if len(rest) else 0
    square = staircase and all(h in (0, heights[0]) for h in heights) and width == heights[0]
    return staircase, square


def uncovered(cells, harmonics, l_max, m, labels):





    rows = {z: [_rectangle(e) + (e[4], e[5]) for e in labels.get(z, [])]
            for z in list(cells) + [EXTERIOR_REGION]}
    if not _well_formed(cells, labels, rows):
        return ["format"]
    n_reach = max(J + max(abs(a) for a, b in harmonics[K]) for K, (_, J) in cells.items()) + 1
    l_reach = max(l_max.values()) + 1
    n_starts = np.array([-UNBOUNDED] + _cuts([v for es in rows.values() for e in es for v in (e[0], e[1] + 1)], -n_reach, n_reach + 1))
    n_ends = np.r_[n_starts[1:] - 1, UNBOUNDED]
    l_starts = np.array(_cuts([v for es in rows.values() for e in es for v in (e[2], e[3] + 1)], 0, l_reach + 1))
    l_ends = np.r_[l_starts[1:] - 1, UNBOUNDED]

    def inside(e):

        return (((n_starts >= e[0]) & (n_ends <= e[1]))[:, None]
                & ((l_starts >= e[2]) & (l_ends <= e[3]))[None])

    zero = int(np.searchsorted(n_starts, 0))
    near_zero = slice(zero - n_reach, zero + n_reach + 1)
    require(n_starts[zero] == 0 and (n_starts[near_zero] == np.arange(-n_reach, n_reach + 1)).all()
            and (n_ends[near_zero] == n_starts[near_zero]).all(), "the classes near n = 0 are not single integers")
    symmetric = (n_starts[1:] == -n_ends[-2::-1]).all()

    failures = []
    shape = (len(n_starts), len(l_starts))
    not_pointwise = np.zeros(shape, bool)
    exterior_of, resolved_on, h_zero = {}, {}, {}
    for z, entries in rows.items():
        pointwise, exterior = np.zeros(shape, bool), np.zeros(shape, bool)
        for e in entries:
            x = inside(e)
            if e[4] == POINTWISE:
                pointwise |= x
            else:
                exterior |= x
                h_zero.setdefault(Fraction(e[5]), np.zeros(shape, bool)).__ior__(x)
        if z != EXTERIOR_REGION:
            J, l = cells[z][1], l_max[z]
            resolved = np.zeros(shape, bool)
            resolved[zero - J:zero + J + 1, :l + 1] = True
            resolved_on[z] = resolved
            pointwise |= resolved

            for p, q in harmonics[z]:
                lo, hi = max(0, q - l), min(l, l + q)
                pointwise[zero - J + p:zero + J + p + 1, lo:hi + 1] |= hi >= lo
        pointwise[:, 0] |= pointwise[::-1, 0] if symmetric else False
        if not (pointwise | exterior).all():
            failures.append(("uncovered", z, [(int(n_starts[i]), int(l_starts[j]))
                                             for i, j in np.argwhere(~(pointwise | exterior))[:3]]))
        not_pointwise |= ~pointwise
        exterior_of[z] = exterior

    order = sorted(cells)
    unit = min(Fraction(cells[K][0][1]) - Fraction(cells[K][0][0]) for K in order)
    corners = np.array([[int(Fraction(v) / unit) for v in cells[K][0]] for K in order])
    in_O = np.array([exterior_of[K] for K in order])
    resolved_all = np.array([resolved_on[K] for K in order])
    shapes = {}
    for i, j in np.argwhere(not_pointwise):
        O = in_O[:, i, j]
        mode_class = (int(n_starts[i]), int(l_starts[j]))
        if not exterior_of[EXTERIOR_REGION][i, j] or (O & resolved_all[:, i, j]).any():
            failures.append(("exterior set", mode_class))
            continue
        key = O.tobytes()
        if key not in shapes:
            shapes[key] = _exterior_shape(corners, ~O)
        staircase, square = shapes[key]
        k_min = 0 if n_starts[i] <= 0 <= n_ends[i] else m * int(min(abs(n_starts[i]), abs(n_ends[i])))
        H = max(h for h, where in h_zero.items() if where[i, j])
        if not staircase:
            failures.append(("exterior shape", mode_class))

        if k_min:
            admissible = H <= Fraction(1, 4) + (k_min - 1) ** 2
        else:
            admissible = H <= Fraction(1, 4) or (H == 2 and square and n_starts[i] == n_ends[i] == 0)
        if not admissible:
            failures.append(("exterior constant", mode_class))
    return failures
