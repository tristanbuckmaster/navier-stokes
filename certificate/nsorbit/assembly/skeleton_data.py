












from fractions import Fraction

import numpy as np

from nsorbit.data import require

SEGMENT_R = 0
SEGMENT_Z = 1
VERTEX = 2


def is_global_port(name):

    return name.startswith("('R',")


def skeleton(numbering, maps, ids, cells, Q, q, m, depth, H0, active, exterior=None):









    datum_count = numbering.count
    datum_key = np.zeros((datum_count, 4), np.int64)
    datum_mode = np.zeros(datum_count, np.int64)
    datum_slot = np.zeros(datum_count, np.int64)
    datum_kind = np.array(numbering.kind, np.int64)
    plane_rows = []
    deleted = numbering.removed


    for (side, j), members in numbering.side_table.items():
        slots = list(enumerate(members))
        if j == 0 and side in deleted:
            slots.append((numbering.gauge[side], deleted[side]))
        for slot_index, datum in slots:
            if datum < 0:
                continue
            segment = SEGMENT_R if side[0] == "R" else SEGMENT_Z
            datum_key[datum] = (segment, side[1], side[2], side[3])
            datum_mode[datum] = j
            datum_slot[datum] = slot_index
            if j != 0 and side[0] == "Z" and side[1] == 0:
                plane_rows.append((datum, j, slot_index, side[2], side[3]))


    for (vertex, j), members in numbering.vertex_table.items():
        for slot_index, datum in enumerate(members):
            if datum < 0:
                continue
            datum_key[datum] = (VERTEX, vertex[0], vertex[1], 0)
            datum_mode[datum] = j
            datum_slot[datum] = slot_index
            datum_kind[datum] = 2 if slot_index == 3 else 0
            if j != 0 and vertex[1] == 0:
                plane_rows.append((datum, j, slot_index, vertex[0], -1))


    psi_gauge = {}
    for (vertex, j), members in numbering.vertex_table.items():
        if j == 0 and vertex[0] > 0 and vertex[1] > 0 and members[3] < 0:
            datum = int(members[2]) + 1
            psi_gauge[vertex] = datum
            datum_key[datum] = (VERTEX, vertex[0], vertex[1], 0)
            datum_mode[datum] = 0
            datum_slot[datum] = 3
            datum_kind[datum] = 2

    cell_order = sorted(cells)
    block_cell = []
    block_mode = []
    block_data = []
    block_size = []
    cell_entries = []
    pressure_radial = []
    pressure_axial = []
    deletions_placed = set()

    def degree_of(K):
        return int(Q[K]) if Q else q + 2

    for position, K in enumerate(cell_order):
        if K not in active:
            cell_entries.append({"R": [], "q": q, "Q": degree_of(K),
                                 "bookings": [[None, None, "pt"]]})
            continue

        J = cells[K]["J"]
        open_faces = [face for face, neighbours in numbering.finer_neighbours(K).items()
                      if set(neighbours).isdisjoint(active)]
        sides_of_face = numbering.mesh.sides(K, open_faces)
        box = numbering.mesh.box_units(K)

        removed_data = [deleted[side] for face in sides_of_face
                        for side in sides_of_face[face] if side in deleted]
        removed_data += [psi_gauge[(a, b)] for a in box[:2] for b in box[2:]
                         if (a, b) in psi_gauge]



        for face in sides_of_face:
            for side in sides_of_face[face]:
                if side not in deleted or side in deletions_placed:
                    continue
                if face in "LR" or (len(sides_of_face[face]) == 1 and K[1] > 0):
                    deletions_placed.add(side)
                    target = pressure_radial if face in "LR" else pressure_axial
                    target.append([deleted[side], position, face])

        cell_entries.append({
            "J": J,
            "J_band": 0,
            "J_harm": 0,
            "q": q,
            "Q": degree_of(K),
            "row": 1,
            "map_sizes": [int(matrix.shape[1]) for matrix in maps[K]],
            "bookings": [[None, -J - 1, "pt"], [J + 1, None, "pt"]],
        })


        for j in range(-J, J + 1):
            block_cell.append(position)
            block_mode.append(j)
            block_size.append(len(ids[K][j]))
            block_data.append(np.r_[ids[K][j], removed_data if j == 0 else []].astype(np.int64))

    require(deletions_placed == set(deleted), "a gauge deletion on no side")

    plane_table = np.array(plane_rows, np.int64).reshape(-1, 5)

    exterior_weight = str(Fraction(1, 4) + (m - 1) ** 2)

    index = {
        "m": m,
        "mesh": {
            "L_max": int(depth),
            "H0": str(Fraction(float(H0))),
            "cells": [list(K) for K in cell_order],
        },
        "cells": cell_entries,
        "exterior": exterior if exterior else [[None, -1, "ext", exterior_weight],
                                               [0, 0, "ext", "2"],
                                               [1, None, "ext", exterior_weight]],
        "gauge": {
            "p": pressure_radial,
            "pz": pressure_axial,
            "pslot_low": 5 * (q + 1),
            "pslot_high": 6 * q + 7,
            "psi": sorted(psi_gauge.values()),
        },
        "copies": [],
        "Q_given": bool(Q),
    }
    data = {
        "block_cell": np.array(block_cell),
        "block_key": np.array(block_mode),
        "block_offset": np.r_[0, np.cumsum([len(group) for group in block_data])],
        "block_datum": np.concatenate(block_data),
        "block_size": np.array(block_size),
        "datum_key": datum_key,
        "datum_mode": datum_mode,
        "datum_slot": datum_slot,
        "datum_kind": datum_kind,
    }
    plane_arrays = {
        "datum": plane_table[:, 0],
        "mode": plane_table[:, 1],
        "slot": plane_table[:, 2],
        "a": plane_table[:, 3],
        "b": plane_table[:, 4],
        "keep": np.ones(len(plane_table), np.int64),
    }
    return index, data, plane_arrays


def cell_columns(K, shifts, harmonics, hold_modes, port_families):






    out = {"harmonics": sorted([int(a), int(b)] for a, b in harmonics)}
    if hold_modes is not None:
        out["hold_modes"] = sorted([int(a), int(b)] for a, b in hold_modes)

    port_names = []
    position_of_name = {}
    columns_of_mode = {}
    family_of_harmonic = {}
    arrays_by_content = {}

    for family_index, family in enumerate(port_families if shifts else []):
        if family is None:
            continue
        family_names, positions = family
        require(len(set(family_names)) == len(family_names)
                and all(is_global_port(name) or name not in position_of_name
                        for name in family_names),
                ("a complex column in two families", K))
        for name in family_names:
            if name not in position_of_name:
                port_names.append(name)
                position_of_name[name] = len(port_names) - 1
        global_positions = np.array([position_of_name[name] for name in family_names], np.int32)
        for (kind, harmonic), local_positions in positions.items():
            columns = global_positions[np.asarray(local_positions, np.int64)]
            columns = arrays_by_content.setdefault(columns.tobytes(), columns)
            columns_of_mode.setdefault((kind, harmonic), []).append(columns)
            family_of_harmonic[harmonic] = family_index

    unions = {}

    def union(arrays):

        identity = tuple(id(array) for array in arrays)
        if identity not in unions:
            unions[identity] = np.unique(np.concatenate(arrays))
        return unions[identity]

    for arrays in columns_of_mode.values():
        require(len(union(arrays)) == sum(len(array) for array in arrays),
                ("a column listed twice for one mode", K))


    arrays_of_block = {}
    for (kind, harmonic), arrays in columns_of_mode.items():
        arrays_of_block.setdefault((kind, harmonic[1]), {}).update(
            (id(array), array) for array in arrays)

    blocks_using = np.zeros(len(port_names), int)
    for arrays in arrays_of_block.values():
        blocks_using[union(list(arrays.values()))] += 1

    require(all(is_global_port(port_names[i]) for i in np.flatnonzero(blocks_using > 1)),
            ("a complex column used by two blocks or by trial data and tests", K))

    if port_names:
        out["port_names"] = port_names
        out["port_modes"] = [
            (a, b,
             union(columns_of_mode.get(("w", (a, b)), []) + columns_of_mode.get(("u", (a, b)), [])),
             family_of_harmonic[(a, b)],
             ("w", (a, b)) in columns_of_mode)
            for a, b in sorted(family_of_harmonic)
        ]
    return out


def harmonics_table(per_cell, families):

    port_names = []
    position_of_name = {}
    tables = []
    table_of_content = {}
    rows = {}

    def table(values):

        values = np.ascontiguousarray(values, np.int32)
        content = values.tobytes()
        if content not in table_of_content:
            tables.append(values)
            table_of_content[content] = len(tables) - 1
        return table_of_content[content]

    for K, columns in per_cell.items():
        require(K not in rows, ("cell twice", K))
        row = {
            "harmonics": columns["harmonics"],
            "hold_modes": columns.get("hold_modes", []),
        }
        if columns.get("port_names"):
            for name in columns["port_names"]:
                if name not in position_of_name:
                    port_names.append(name)
                    position_of_name[name] = len(port_names) - 1
            table_of_array = {}
            row["port_table"] = table([position_of_name[name] for name in columns["port_names"]])
            mode_rows = []
            for a, b, union_columns, family_index, has_trial in columns["port_modes"]:
                if id(union_columns) not in table_of_array:
                    table_of_array[id(union_columns)] = table(union_columns)
                mode_rows.append((a, b, table_of_array[id(union_columns)], family_index,
                                  1 if has_trial else 0))
            row["port_modes"] = np.array(mode_rows, dtype=np.int32).reshape(-1, 5)
        rows[K] = row

    return {"port_names": port_names, "tables": tables, "families": families, "cells": rows}


def ranges_of_active_cells(last_block, cells, l_star):

    return [0] + sorted({last_block(K) + 1 for K in cells if last_block(K) < l_star})


def cell_inputs(K, shifts, data, families, cells_of_family):

    hold = data.hold(K)
    hold_modes = None if hold is None else set(hold["b"]) | set(hold["Xb"]) | set(hold["Xc"])

    ports = []
    for family in (families if shifts else []):
        if K not in cells_of_family[family]:
            ports.append(None)
            continue
        port = data.port_index(family, K)
        positions = {("w", harmonic): place for harmonic, place in port["wcol"].items()}
        positions.update({("u", harmonic): place for harmonic, place in port["ucol"].items()})
        ports.append(([repr(name) for name in port["ids"]], positions))

    return cell_columns(K, shifts, list(data.model(K)), hold_modes, ports)


_READ = {}


def _set_readers(cells, data, families, cells_of_family):
    _READ.update(cells=cells, data=data, families=families, cells_of_family=cells_of_family)


def _cell_inputs_of(K):
    return K, cell_inputs(K, _READ["cells"][K]["shifts"], _READ["data"],
                          _READ["families"], _READ["cells_of_family"])


def book_tables(numbering_of, last_block, cells, Q, q, m, depth, H0, l_star, data, workers=1):






    skeletons = {}
    for first_block in ranges_of_active_cells(last_block, cells, l_star):
        block_numbering = numbering_of(first_block)
        numbering, maps, ids = block_numbering[0], block_numbering[1], block_numbering[3]
        active = {K for K in cells if last_block(K) >= first_block}
        index, arrays, plane = skeleton(numbering, maps, ids, cells, Q, q, m, depth, H0, active)
        skeletons[first_block] = {"index": index, "data": arrays, "plane": plane}

    families = data.port_folders()
    readers = (cells, data, families, {family: set(data.port_cells(family)) for family in families})
    cell_order = sorted(cells)

    if workers > 1:
        import multiprocessing
        with multiprocessing.Pool(workers, initializer=_set_readers, initargs=readers) as pool:
            per_cell = dict(pool.map(_cell_inputs_of, cell_order, chunksize=8))
    else:
        _set_readers(*readers)
        per_cell = dict(map(_cell_inputs_of, cell_order))
        _READ.clear()

    return skeletons, harmonics_table({K: per_cell[K] for K in cell_order}, families)
