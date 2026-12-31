









from fractions import Fraction

import numpy as np

from ..data import CheckFailed, require

COUPLED = 2 ** 30

VELOCITY, PRESSURE, STREAM = 0, 1, 2
R_SEGMENT, Z_SEGMENT, VERTEX = 0, 1, 2
LEFT, RIGHT, TOP, BOTTOM = "L", "R", "T", "B"
POINTWISE, EXTERIOR, BAND = "pt", "ext", "band"


class InputMissing:


    def __init__(self, what):
        self.what = what


def run_check(test):

    try:
        outcome = test()
    except CheckFailed as failure:
        return "failed", str(failure)[:300]
    except Exception as error:
        return "failed", "exception: " + repr(error)[:200]
    if isinstance(outcome, InputMissing):
        return "not run", outcome.what
    return "passed", None


def flip_sign(q, slot, on_segment):




    if not on_segment:
        return (1, -1, -1)[slot]
    w = q + 2
    if slot < 3 * w:
        return (1, -1, -1)[slot // w]
    return -1 if slot < 3 * w + q + 1 else 1


def _bits(lo, hi):

    return ((1 << hi) - 1) ^ ((1 << lo) - 1)


def _corners(r0, r1, z0, z1):

    return ((r0, z0), (r1, z0), (r0, z1), (r1, z1))


def _leaf_containing(listed, level, i, j):

    while level >= 0:
        if (level, i, j) in listed:
            return (level, i, j)
        level, i, j = level - 1, i >> 1, j >> 1
    return None


def _cells_across(listed, cell, side):


    level, i, j = cell
    a = i + (1 if side == RIGHT else -1 if side == LEFT else 0)
    b = j + (1 if side == TOP else -1 if side == BOTTOM else 0)
    if not (0 <= a < 2 ** level and 0 <= b < 2 ** level):
        return []
    if (level, a, b) in listed:
        return [(level, a, b)]
    f = level + 1
    if side == RIGHT:
        halves = [(f, 2 * a, 2 * b), (f, 2 * a, 2 * b + 1)]
    elif side == LEFT:
        halves = [(f, 2 * a + 1, 2 * b), (f, 2 * a + 1, 2 * b + 1)]
    elif side == TOP:
        halves = [(f, 2 * a, 2 * b), (f, 2 * a + 1, 2 * b)]
    else:
        halves = [(f, 2 * a, 2 * b + 1), (f, 2 * a + 1, 2 * b + 1)]
    if all(half in listed for half in halves):
        return halves
    return []


def tiles_integers(intervals, where):

    require(len(intervals) > 0, f"nothing is booked on {where}")
    below = [x for x in intervals if x[0] is None]
    require(len(below) == 1, f"on {where} exactly one interval must be unbounded below")
    last = below[0]
    for x in sorted((y for y in intervals if y[0] is not None), key=lambda y: y[0]):
        require(last[1] is not None and x[0] == last[1] + 1,
                f"gap or overlap between {last} and {x} on {where}")
        require(x[1] is None or x[1] >= x[0], f"empty interval {x} on {where}")
        last = x
    require(last[1] is None, f"Z is not covered above {last} on {where}")


class SkeletonBooking:
















    def __init__(self, index, data, plane):
        self.index = index
        self.data = data
        self.plane = plane
        self.m = int(index["m"])
        require(self.m >= 1, "the symmetry order m is at least 1")
        mesh = index["mesh"]
        self.cells = [tuple(int(v) for v in cell) for cell in mesh["cells"]]
        self.L_max = int(mesh["L_max"])
        self.width = 2 ** self.L_max

    def unit_box(self, cell):

        level, i, j = cell
        w = 2 ** (self.L_max - level)
        return (i * w, (i + 1) * w, j * w, (j + 1) * w)

    def check_triples(self):
        require(len(set(self.cells)) == len(self.cells), "a cell occurs twice")
        for level, i, j in self.cells:
            require(0 <= level <= self.L_max and 0 <= i < 2 ** level and 0 <= j < 2 ** level,
                    f"{(level, i, j)} is not a cell of the quadtree")
        Fraction(self.index["mesh"]["H0"])

    def check_cover(self):

        listed = set(self.cells)
        for level, i, j in self.cells:
            while level > 0:
                level, i, j = level - 1, i >> 1, j >> 1
                require((level, i, j) not in listed, f"a cell lies inside the cell {(level, i, j)}")
        area = sum(2 ** (2 * (self.L_max - cell[0])) for cell in self.cells)
        require(area == self.width ** 2, "the cells have not the area of the root square")

    def check_balance(self):

        listed = set(self.cells)
        for level, i, j in self.cells:
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if not (0 <= a < 2 ** level and 0 <= b < 2 ** level):
                    continue
                other = _leaf_containing(listed, level, a, b)
                require(other is None or other[0] >= level - 1,
                        f"the mesh is not 2:1 balanced at {(level, i, j)}, {other}")

    def read_mode_sets(self):

        self.R, self.B, self.W, self.booked = [], [], [], []
        for cell, entry in zip(self.cells, self.index["cells"]):
            if "R" in entry:
                resolved = {int(x[0]): (int(x[1]), int(x[2]), int(x[3])) for x in entry["R"]}
                require(len(resolved) == len(entry["R"]), f"a mode is listed twice in R_K on {cell}")
                band = [int(n) for n in entry.get("B", [])]
                harmonics = [int(alpha) for alpha in entry.get("W", [])]
            else:
                J = int(entry["J"])
                J_band = int(entry.get("J_band", 0))
                J_harm = int(entry.get("J_harm", 0))
                require(J >= 0 and J_band >= 0 and J_harm >= 0, f"negative J on {cell}")
                degrees = (int(entry["q"]), int(entry["Q"]), int(entry.get("row", 1)))
                resolved = {n: degrees for n in range(-J, J + 1)}
                band = [n for n in range(-J - J_band, J + J_band + 1) if abs(n) > J]
                harmonics = [alpha for alpha in range(-J_harm, J_harm + 1) if alpha != 0]
            require(len(set(band)) == len(band), f"a mode is listed twice in B_K on {cell}")
            self.R.append(resolved)
            self.B.append(set(band))
            self.W.append(set(harmonics))
            self.booked.append([(x[0], x[1], x[2]) for x in entry.get("bookings", [])])

    def check_axis_modes(self):

        for cell, resolved in zip(self.cells, self.R):
            if cell[1] == 0:
                require(all(n == 0 for n in resolved), f"a mode n != 0 is resolved on the axis cell {cell}")

    def check_degrees(self):

        for cell, resolved in zip(self.cells, self.R):
            for n, (q, Q, row) in resolved.items():
                row_ok = row in (0, 1) and (q >= 2 or not row)
                require(q >= -1 and Q >= max(q, 0) + 2 and row_ok,
                        f"degrees {(q, Q, row)} of the mode {n} on {cell}")

    def _has_blocks(self):
        if "block_cell" not in self.data:
            return False
        if not hasattr(self, "bc"):
            self.bc = self.data["block_cell"]
            self.bk = self.data["block_key"]
            self.bo = self.data["block_offset"]
            self.bd = self.data["block_datum"]
            self.n_data = len(self.data["datum_mode"])
        return True

    def datum_groups(self):

        if getattr(self, "_groups", None) is None:
            key_and_mode = np.column_stack([self.data["datum_key"], self.data["datum_mode"]])
            keys, first, where = np.unique(key_and_mode, axis=0, return_index=True, return_inverse=True)
            slot = self.data["datum_slot"]
            require(slot.min() >= 0 and slot.max() < 63, "slot numbers lie in 0..62")
            bits = np.zeros(len(keys), dtype=np.int64)
            np.bitwise_or.at(bits, where.reshape(-1), np.left_shift(np.int64(1), slot.astype(np.int64)))
            self._groups = (keys, first, bits)
        return self._groups

    def check_data_slots(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        degrees = {value[0] for resolved in self.R for value in resolved.values()}
        require(len(degrees) == 1, "one degree q on all cells")
        (q,) = degrees
        self.q = q
        gauge = self.index.get("gauge", {})
        require(gauge.get("pslot_low") == 5 * (q + 1) and gauge.get("pslot_high", 6 * q + 7) == 6 * q + 7,
                "slot numbers of the gauge coordinates")
        keys, first, bits = self.datum_groups()
        datum_type = self.data["datum_key"][:, 0]
        slot = self.data["datum_slot"]
        kind = self.data["datum_kind"]
        pressure = (((datum_type == R_SEGMENT) & (slot >= 5 * (q + 1)))
                    | ((datum_type == Z_SEGMENT) & (slot >= 5 * q + 8)))
        stream = (datum_type == VERTEX) & (slot == 3)
        require(np.array_equal(kind == PRESSURE, pressure) and np.array_equal(kind == STREAM, stream),
                "kinds of the data against the layout of the slots")
        w = q + 2
        for group, have in zip(keys, bits):
            t, a, b, c, n = (int(v) for v in group)
            have = int(have)
            if t == R_SEGMENT:
                require(a > 0, "a datum on the axis")
                want = _bits(0, 6 * q + 5) ^ (1 if n == 0 else 0)
            elif t == Z_SEGMENT:
                want = _bits(0, 6 * q + 8)
                if n == 0:
                    want &= ~(1 << (2 * w))
                if a == 0 and n == 0:
                    want &= ~_bits(w, 3 * w + q + 1)
            else:
                require(a > 0, "a vertex datum on the axis")
                want = 15 if n == 0 else 7
                if b == 0 and n == 0:
                    want = 1
            require(have == want,
                    f"data deleted or added against the definitions at {(t, a, b, c)}, mode {n}: {bin(have ^ want)}")

    def incidence(self):

        if hasattr(self, "cells_of"):
            return
        owner = np.repeat(self.bc, np.diff(self.bo))
        order = np.argsort(self.bd, kind="stable")
        datum = self.bd[order]
        user = owner[order]
        cuts = [0] + list(np.flatnonzero(datum[1:] != datum[:-1]) + 1) + [len(datum)]
        self.cells_of = {int(datum[s]): tuple(sorted(int(k) for k in user[s:e]))
                         for s, e in zip(cuts, cuts[1:])}
        self.sides, self.corners = {}, {}
        for t, cell in enumerate(self.cells):
            r0, r1, z0, z1 = self.unit_box(cell)
            self.sides.setdefault((R_SEGMENT, r0), []).append((z0, z1, t))
            self.sides.setdefault((R_SEGMENT, r1), []).append((z0, z1, t))
            self.sides.setdefault((Z_SEGMENT, z0), []).append((r0, r1, t))
            self.sides.setdefault((Z_SEGMENT, z1), []).append((r0, r1, t))
            for point in _corners(r0, r1, z0, z1):
                self.corners.setdefault(point, []).append(t)

    def boundary_cells(self, key):


        t, a, b, c = key
        if t in (R_SEGMENT, Z_SEGMENT):
            on = tuple(sorted(k for lo, hi, k in self.sides.get((t, a), []) if lo <= b and c <= hi))
            return on, on
        at = self.corners.get((a, b), [])
        touching = set(at)
        touching |= {k for lo, hi, k in self.sides.get((R_SEGMENT, a), []) if lo <= b <= hi}
        touching |= {k for lo, hi, k in self.sides.get((Z_SEGMENT, b), []) if lo <= a <= hi}
        return tuple(sorted(at)), tuple(sorted(touching))

    def check_sides_data(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        self.incidence()
        keys, first, bits = self.datum_groups()
        covered = {}
        for group, d in zip(keys, first):
            t, a, b, c, n = (int(v) for v in group)
            for k in self.cells_of[d]:
                r0, r1, z0, z1 = self.unit_box(self.cells[k])
                if t < VERTEX:
                    covered[(k, n, t, a)] = covered.get((k, n, t, a), 0) + c - b
                elif a in (r0, r1) and b in (z0, z1):
                    covered[(k, n, VERTEX)] = covered.get((k, n, VERTEX), 0) + 1
        for k, cell in enumerate(self.cells):
            r0, r1, z0, z1 = self.unit_box(cell)
            for n in self.R[k]:
                complete = (all(covered.get((k, n, R_SEGMENT, x), 0) == (z1 - z0 if x else 0) for x in (r0, r1))
                            and all(covered.get((k, n, Z_SEGMENT, y), 0) == r1 - r0 for y in (z0, z1))
                            and covered.get((k, n, VERTEX), 0) == (4 if r0 else 2))
                require(complete, f"a side or corner of {cell} has no data of the mode {n}")

    @staticmethod
    def _find_root(parent, x):

        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def check_blocks_once(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        bc, bk, bo, bd = self.bc, self.bk, self.bo, self.bd
        require(len(bo) == len(bc) + 1 and bo[0] == 0 and bo[-1] == len(bd)
                and bool(np.all(np.diff(bo) >= 0)), "offsets of the blocks")
        pairs = set(zip(bc.tolist(), bk.tolist()))
        require(len(pairs) == len(bc), "a block (cell, key) occurs twice")
        require(bc.min() >= 0 and bc.max() < len(self.cells), "block of no cell")
        for t in range(len(bc)):
            block = bd[bo[t]:bo[t + 1]]
            require(len(np.unique(block)) == len(block), f"a datum occurs twice in the block {t}")
        require(bd.min() >= 0 and bd.max() < self.n_data, "datum number out of range")

    def check_block_modes(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        keys_of_cell = {}
        for cell_index, key in zip(self.bc.tolist(), self.bk.tolist()):
            keys_of_cell.setdefault(cell_index, []).append(key)
        for c in range(len(self.cells)):
            keys = keys_of_cell.get(c, [])
            if COUPLED in keys:
                require(keys == [COUPLED], f"a coupled block beside others on {self.cells[c]}")
                continue
            carried = set()
            for k in keys:
                require(k not in carried, f"the mode {k} is in two blocks of {self.cells[c]}")
                carried.add(k)

            mismatch = carried ^ set(self.R[c])
            require(not mismatch, f"the blocks of {self.cells[c]} do not carry exactly R_K: {sorted(mismatch)[:6]}")

    def check_unique_data(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        key_mode_slot = np.column_stack([self.data["datum_key"], self.data["datum_mode"], self.data["datum_slot"]])
        distinct = len(np.unique(key_mode_slot, axis=0))
        shared = self.n_data - distinct - len(self.index.get("copies", []))
        require(shared == 0, f"{shared} data share (key, mode, slot) with another datum and are not declared copies")

    def check_incidence(self, shared=False):



        if not self._has_blocks():
            return InputMissing("numbered data")
        self.incidence()
        boundary_of = {}
        declared_copies = {int(x) for pair in self.index.get("copies", []) for x in pair}
        require(len(self.cells_of) == self.n_data, f"{self.n_data - len(self.cells_of)} data occur in no block")
        key, mode = self.data["datum_key"], self.data["datum_mode"]
        for d, users in self.cells_of.items():
            k = tuple(int(x) for x in key[d])
            n = int(mode[d])
            if k not in boundary_of:
                boundary_of[k] = self.boundary_cells(k)
            must, may = boundary_of[k]
            if not shared:
                require(len(set(users)) == len(users), f"the datum {d} occurs twice in one cell")
                for t in users:
                    require(t in may, f"the datum {d} at {k} is used by {self.cells[t]}, whose boundary does not contain it")
                    require(n in self.R[t], f"the datum {d} of mode {n} is used by {self.cells[t]}, where the mode is not resolved")
            elif d not in declared_copies:
                for t in must:
                    require(n not in self.R[t] or t in users,
                            f"the datum {d} at {k} of mode {n} is not shared with {self.cells[t]}, which resolves the mode")

    def check_kinds(self):

        if not self._has_blocks():
            return InputMissing("numbered data")
        kind, mode = self.data["datum_kind"], self.data["datum_mode"]
        require(len(kind) == self.n_data and set(np.unique(kind).tolist()) <= {VELOCITY, PRESSURE, STREAM},
                "kinds of the data")
        require(not np.any((kind == STREAM) & (mode != 0)), "a datum of psi for a mode n != 0")

    def check_plane_list(self):

        if not self._has_blocks() or self.plane is None or "datum" not in self.plane:
            return InputMissing("plane list")
        key, mode, slot = self.data["datum_key"], self.data["datum_mode"], self.data["datum_slot"]
        kind_of_key = key[:, 0]
        at_plane = (mode != 0) & (((kind_of_key == Z_SEGMENT) & (key[:, 1] == 0))
                                  | ((kind_of_key == VERTEX) & (key[:, 2] == 0)))
        d = np.asarray(self.plane["datum"])
        require(len(np.unique(d)) == len(d) and np.array_equal(np.sort(d), np.flatnonzero(at_plane)),
                "plane list differs from the data with n != 0 at z = 0")
        on_z_segment = key[d, 0] == Z_SEGMENT
        require(np.array_equal(self.plane["mode"], mode[d])
                and np.array_equal(self.plane["slot"], slot[d])
                and np.array_equal(self.plane["a"], np.where(on_z_segment, key[d, 2], key[d, 1]))
                and np.array_equal(self.plane["b"], np.where(on_z_segment, key[d, 3], -1))
                and bool(np.all(np.isin(self.plane["keep"], (0, 1)))),
                "entries of the plane list")

    def check_exterior_cover(self):

        exterior_bookings = self.index.get("exterior")
        if exterior_bookings is None:
            return InputMissing("exterior bookings")
        for x in exterior_bookings:
            require(x[2] in (POINTWISE, EXTERIOR), f"kind of the exterior booking {x}")
        tiles_integers([(x[0], x[1]) for x in exterior_bookings], "the exterior")

    def _is_down_set(self, active, square):


        require(len(active) > 0, "the active set is empty")
        boxes = [self.unit_box(self.cells[t]) for t in active]
        r_values = sorted({x for r0, r1, _, _ in boxes for x in (r0, r1)})
        require(r_values[0] == 0, "the origin cell is not active")
        previous = None
        for a, b in zip(r_values, r_values[1:]):
            strip = sorted((z0, z1) for r0, r1, z0, z1 in boxes if r0 <= a and r1 >= b)
            require(len(strip) > 0 and strip[0][0] == 0, f"the strip {(a, b)} is not attached to z = 0")
            h = 0
            for z0, z1 in strip:
                require(z0 == h, f"hole in the strip {(a, b)} at height {h}")
                h = z1
            require(previous is None or h <= previous, f"the height increases with r at the strip {(a, b)}")
            previous = h
            if square:
                require(h == r_values[-1], f"H_0 = 2 needs a square active set (strip {(a, b)})")

    def check_staircase(self):



        exterior_bookings = self.index.get("exterior")
        if exterior_bookings is None:
            return InputMissing("exterior bookings")
        booked_outside = {(x[0], x[1]): x for x in exterior_bookings if x[2] == EXTERIOR}
        booked_on_cells = {}
        for t, entries in enumerate(self.booked):
            for lo, hi, kind in entries:
                if kind == EXTERIOR:
                    booked_on_cells.setdefault((lo, hi), set()).add(t)
        for k in booked_on_cells:
            require(k in booked_outside, f"the exterior test on some cells but not outside the root square for the class {k}")
        for k, x in booked_outside.items():
            exterior_cells = booked_on_cells.get(k, ())
            self._is_down_set([t for t in range(len(self.cells)) if t not in exterior_cells],
                              Fraction(x[3]) == 2 and k == (0, 0))

    def check_exterior_constant(self):

        exterior_bookings = self.index.get("exterior")
        if exterior_bookings is None:
            return InputMissing("exterior bookings")
        quarter = Fraction(1, 4)
        for lo, hi, kind, *rest in exterior_bookings:
            if kind != EXTERIOR:
                continue
            require(rest, f"no constant H for the class {(lo, hi)}")
            H = Fraction(rest[0])
            contains_zero = (lo is None or lo <= 0) and (hi is None or hi >= 0)
            k = self.m * (0 if contains_zero else min(abs(x) for x in (lo, hi) if x is not None))
            if k == 0:

                require(((lo, hi) == (0, 0) and H in (quarter, 2)) or H <= quarter,
                        f"H = {H} is too large for the class {(lo, hi)}, which contains k = 0")
            else:
                require(0 < H <= quarter + (k - 1) ** 2,
                        f"H = {H} exceeds 1/4 + (|k| - 1)^2 for {(lo, hi)}, k = {k}")

    def pressure_classes(self, mode):


        listed = set(self.cells)
        position = {c: t for t, c in enumerate(self.cells)}
        row_cells = {c for c in self.cells if mode in self.R[position[c]] and self.R[position[c]][mode][2]}
        degrees = {self.R[position[c]][mode][0] for c in row_cells}
        require(len(degrees) <= 1, f"gauges: q differs between the row cells {sorted(degrees)}")
        nodes = [(c, s) for c in row_cells for s in (LEFT, RIGHT) if not (s == LEFT and c[1] == 0)]
        parent = {x: x for x in nodes}

        def join(x, y):
            if x in parent and y in parent:
                parent[self._find_root(parent, x)] = self._find_root(parent, y)

        for c in row_cells:
            for s in (RIGHT, LEFT, TOP, BOTTOM):
                across = _cells_across(listed, c, s)
                if not across or not all(x in row_cells for x in across):
                    continue
                if s in (RIGHT, LEFT):
                    for x in across:
                        join((c, s), (x, LEFT if s == RIGHT else RIGHT))
                else:
                    join((c, LEFT), (across[0], LEFT))
                    join((c, RIGHT), (across[-1], RIGHT))
                    if len(across) == 2:
                        join((across[0], RIGHT), (across[1], LEFT))
        return {x: self._find_root(parent, x) for x in nodes}, row_cells, listed

    def check_gauge(self):






        gauge_list = self.index.get("gauge")
        if gauge_list is None:
            return InputMissing("gauge list")
        if not self._has_blocks():
            return InputMissing("numbered data")
        if self.index.get("copies"):
            return InputMissing("gauges with unshared copies")
        pinned = [list(x) for x in gauge_list.get("p", [])] + [list(x) for x in gauge_list.get("pz", [])]
        require(all(x[2] in LEFT + RIGHT for x in gauge_list.get("p", []))
                and all(x[2] in TOP + BOTTOM for x in gauge_list.get("pz", [])),
                "left or right pins in p, top or bottom pins in pz")
        key, mode = self.data["datum_key"], self.data["datum_mode"]
        slot, kind = self.data["datum_slot"], self.data["datum_kind"]
        class_of, row_cells, listed = self.pressure_classes(0)
        representatives = set(class_of.values())
        hit, deleted = set(), set()
        self.incidence()

        if any(x[2] in TOP + BOTTOM for x in pinned):

            position = {c: t for t, c in enumerate(self.cells)}
            q = next(iter({self.R[position[c]][0][0] for c in row_cells}))
            require(q >= 3, "the forest of gauges needs q >= 3")
            forest = {r: r for r in representatives}
            tree_root = {}

            def top(x):
                while forest[x] != x:
                    x = forest[x]
                return x

            for x in pinned:
                d, t, side = int(x[0]), int(x[1]), x[2]
                c = self.cells[t]
                require(d not in deleted, "a coordinate is deleted twice")
                deleted.add(d)
                require(c in row_cells and kind[d] == PRESSURE and mode[d] == 0,
                        f"{d} is not a pressure datum of n = 0 on a row cell")
                r0, r1, z0, z1 = self.unit_box(c)
                k = tuple(int(v) for v in key[d])
                if side in TOP + BOTTOM:
                    require(c[1] > 0, f"{c} is an axis cell")
                    require(k == (Z_SEGMENT, z1 if side == TOP else z0, r0, r1),
                            f"the segment of {d} is not the full side {side} of {c}")
                    require(int(slot[d]) == int(gauge_list["pslot_high"]), f"{d} is not the highest pressure moment")
                    left_class, right_class = top(class_of[(c, LEFT)]), top(class_of[(c, RIGHT)])
                    require(left_class != right_class, f"forest of gauges: a cycle through {c}")
                    forest[left_class] = right_class
            for x in pinned:
                d, t, side = int(x[0]), int(x[1]), x[2]
                if side not in LEFT + RIGHT:
                    continue
                k = tuple(int(v) for v in key[d])
                require(k[0] == R_SEGMENT and int(slot[d]) == int(gauge_list["pslot_low"]),
                        f"{d} must be the pressure moment of lowest degree on an r-segment")
                may = self.boundary_cells(k)[1]
                full_sides = [(self.cells[u], RIGHT if self.unit_box(self.cells[u])[1] == k[1] else LEFT)
                       for u in may
                       if self.cells[u] in row_cells and self.unit_box(self.cells[u])[2:] == (k[2], k[3])]
                require(full_sides, f"the r-segment of {d} is no full side of any row cell")
                require(t in may, f"the cell of {d} does not contain its segment")
                trees = {top(class_of[node]) for node in full_sides if node in class_of}
                require(len(trees) == 1, f"the class of {d} is ambiguous")
                r = next(iter(trees))
                require(r not in tree_root, f"two roots in one tree at {d}")
                tree_root[r] = d
            require(set(tree_root) == {top(r) for r in representatives},
                    "forest of gauges: a tree without its r-segment deletion")
            require(len(deleted) == len(representatives),
                    f"{len(representatives)} classes of joined nodes, {len(deleted)} deletions")
        else:

            for x in pinned:
                d, t, side = int(x[0]), int(x[1]), x[2]
                c = self.cells[t]
                require(d not in deleted, "a coordinate is deleted twice")
                deleted.add(d)
                require((c, side) in class_of, f"{(c, side)} is not a node of the gauge lemma")
                r0, r1, z0, z1 = self.unit_box(c)
                k = key[d]
                require(kind[d] == PRESSURE and mode[d] == 0 and int(slot[d]) == int(gauge_list["pslot_low"]),
                        f"{d} is not the lowest pressure moment of n = 0")
                require(k[0] == R_SEGMENT and k[1] == (r1 if side == RIGHT else r0) and z0 <= k[2] and k[3] <= z1,
                        f"the segment of {d} does not lie in the side {side} of {c}")
                across = _cells_across(listed, c, side)
                if len(across) == 2 and (k[2], k[3]) != (z0, z1):
                    row_half = [y in row_cells for y in across]
                    pin_half = 0 if k[2] == z0 else 1
                    require(not (row_half[pin_half] and not row_half[1 - pin_half]),
                            f"gauges at {d}: the deletion lies on the half with the row cell")
                require(class_of[(c, side)] not in hit, f"two deletions in one class at {(c, side)}")
                hit.add(class_of[(c, side)])
            require(hit == representatives, f"{len(representatives)} classes of joined nodes, {len(hit)} deletions")


        resolved_cells = [t for t, R in enumerate(self.R) if 0 in R and R[0][0] >= 0]
        resolved_set = set(resolved_cells)
        parent = list(range(len(self.cells)))
        self.incidence()
        for t in resolved_cells:
            for r, z in _corners(*self.unit_box(self.cells[t])):
                for u in self.boundary_cells((VERTEX, r, z, 0))[1]:
                    if 0 in self.R[u] and self.R[u][0][0] >= 0:
                        parent[self._find_root(parent, u)] = self._find_root(parent, t)
        meets_axis_or_plane = {self._find_root(parent, t) for t in resolved_cells if self.cells[t][1] == 0 or self.cells[t][2] == 0}
        used_components = set()
        for d in gauge_list.get("psi", []):
            d = int(d)
            require(d not in deleted, "a coordinate is deleted twice")
            deleted.add(d)
            require(kind[d] == STREAM and mode[d] == 0 and key[d][0] == VERTEX, f"{d} is not a datum of psi")
            components = {self._find_root(parent, u)
                          for u in self.boundary_cells(tuple(int(v) for v in key[d]))[1] if u in resolved_set}
            require(len(components) == 1, f"the vertex of {d} lies outside the resolved cells")
            component = next(iter(components))
            require(component not in meets_axis_or_plane, f"psi deleted at {d} on a connected set touching r = 0 or z = 0")
            require(component not in used_components, f"two deletions of psi in one component at {d}")
            used_components.add(component)
        self.n_deleted = len(deleted)
