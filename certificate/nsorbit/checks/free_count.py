















from collections import defaultdict

from ..arith.checks import require

KINDS = ("u", "w")


def within_reach(a, b, reach, reach_low, l_low):

    distance = abs(a - b)
    return distance <= reach or (distance <= reach_low and max(abs(a), abs(b)) <= l_low)


def _is_real_global(name):
    return name[0] == "R"


def _ports_by_kind_and_block(fields):

    ports = defaultdict(set)
    for (kind, n, l), names in fields.items():
        ports[(kind, l)] |= names
    return ports


def count_free(index, cells, *, k, l_star, reach, reach_low, l_low):





    require(k > 0, "k > 0")
    require(all(cell in cells for cell in index), "ports only on cells of the mesh")

    named = set()
    used = set()
    copies = set()
    for cell, (port_names, fields) in index.items():
        require(len(set(port_names)) == len(port_names), "the ports of a cell are distinct")
        shifts = set(cells[cell]["DL"])
        require(shifts == {-d for d in shifts} and 0 not in shifts,
                "the cross shifts of a cell are symmetric and nonzero")
        highest_mode = cells[cell]["J"]
        for kind, n, l in fields:
            require(kind in KINDS and 0 <= l <= l_star and abs(n) <= highest_mode,
                    "a port field of a resolved mode")
        ports = _ports_by_kind_and_block(fields)
        for (kind, l), names in ports.items():
            require(all(_is_real_global(x) or tuple(x[:2]) == (l, kind) for x in names),
                    "every port of a field is real global or of its own kind and block")

        named |= set(port_names)
        if shifts:
            for names in ports.values():
                used |= names
        for (kind, l), names in ports.items():

            if l > 0 and any(-(L + l) in shifts and within_reach(-l, L, reach, reach_low, l_low)
                             for L in range(1, l_star + 1)):
                copies |= {x for x in names if not _is_real_global(x)}

    real_global = sum(1 for x in used if _is_real_global(x))
    block_zero = sum(1 for x in used if x[0] == 0)
    complex_ports = len(used) - real_global - block_zero
    return dict(
        passed=(used == named),
        b=k + real_global + block_zero + 2 * complex_ports + 2 * len(copies),
        k=k,
        real_global=real_global,
        block0=block_zero,
        complex=complex_ports,
        copies=len(copies),
        named_not_used=len(named - used),
    )


def index_from_data(data, k):





    index = {}
    for directory in data.port_folders():
        for cell in data.port_cells(directory):
            port_file = data.port_index(directory, cell)
            file_names = [tuple(x) for x in port_file["ids"]]
            require(len(set(file_names)) == len(file_names),
                    "the columns of one port file have distinct names")
            if cell not in index:
                index[cell] = ([], {}, set())
            port_names, fields, seen = index[cell]
            for x in file_names:
                if x in seen:
                    require(_is_real_global(x),
                            "a column of a block is named in one port file of the cell only")
                else:
                    port_names.append(x)
                    seen.add(x)
            for kind, columns in (("w", port_file["wcol"]), ("u", port_file["ucol"])):
                for (n, l), positions in columns.items():
                    fields.setdefault((kind, n, l), set()).update(
                        file_names[int(i)] for i in positions)
    for cell in index:
        holds = data.hold_count(cell)
        require(holds == 0 or holds == k, "every hold file carries the k holds")
    return {cell: (port_names, fields) for cell, (port_names, fields, seen) in index.items()}
