







import multiprocessing
from concurrent.futures import ProcessPoolExecutor, as_completed
from concurrent.futures.process import BrokenProcessPool

import numpy as np
import torch

from .. import data as stored
from ..data import require

COLUMN_KINDS = ('kappa', 'zeta', 'eta_real', 'eta')
HOLD_PARTS = ('b', 'Xl', 'Xh')

CHUNK = 64


def is_global(i):

    return isinstance(i, tuple) and len(i) > 0 and i[0] == 'R'


def _conjugate(X):
    if isinstance(X, torch.Tensor):
        return X.conj().resolve_conj()
    return np.conj(X)


def _identical(X, Y):
    if isinstance(X, torch.Tensor) and isinstance(Y, torch.Tensor):
        return torch.equal(X, Y)
    return np.array_equal(X, Y)


def _real_on_block_zero(table, present):

    for s in list(table):
        n, l = s
        if l != 0 or n < 0:
            continue
        if not present(s, (-n, 0)):
            return False
    return True


def joined_columns(S, c, ids_only=False):





    cell = S.cells['cells'][c]
    source = S.columns
    if source is None:
        holds = None
    else:
        holds = source.hold_keys(c) if ids_only else source.holds(c)
    ids, place, fields, first_of = [], {}, {}, {}
    if source is not None and cell['DL']:
        for x in (source.port_ids(c) if ids_only else source.port_folders(c)):
            names = list(x['ids'])
            require(len(set(names)) == len(names) and all(is_global(i) for i in names if i in place),
                    'a port is stored once, only global ports in several sets')
            for i in names:
                if i not in place:
                    place[i] = len(ids)
                    ids.append(i)
            slots = np.asarray([place[i] for i in names], dtype=np.int64)
            for kind in ('w', 'u'):
                for s, (matrix, which) in x[kind].items():
                    require(s[1] >= 0, 'ports are stored for l >= 0')
                    pos = slots[which]
                    pos = first_of.setdefault(pos.tobytes(), pos)
                    require(matrix is None or matrix.shape[1] == len(pos), 'one column of data for each port')
                    fields.setdefault((kind, s), []).append((None if ids_only else matrix, pos))
            if not ids_only:
                for kind in ('w', 'u'):
                    table = x[kind]

                    def mirrored(s, t, table=table):
                        if t not in table:
                            return False
                        (A, a), (B, b) = table[s], table[t]
                        return np.array_equal(slots[a], slots[b]) and _identical(B, _conjugate(A))

                    require(_real_on_block_zero(table, mirrored), 'ports of block 0 are real fields')

    glob = np.asarray([is_global(i) for i in ids], dtype=bool)
    at_zero = np.zeros(len(ids), dtype=bool)
    elsewhere = np.zeros(len(ids), dtype=bool)
    for (kind, s), v in fields.items():
        marks = elsewhere if s[1] != 0 else at_zero
        for _, pos in v:
            marks[pos] = True
        listed = v[0][1] if len(v) == 1 else np.concatenate([pos for _, pos in v])
        require(len(np.unique(listed)) == len(listed), 'no port is listed twice for one mode and kind')
    require(not (at_zero & elsewhere & ~glob).any(), 'ports of l = 0, other than global ones, reach only l = 0')

    if holds:
        modes = set().union(*(holds[p].keys() for p in HOLD_PARTS))
        if not ids_only:
            for p in HOLD_PARTS:
                part = holds[p]
                require(_real_on_block_zero(part, lambda s, t: t in part and _identical(part[t], _conjugate(part[s]))),
                        'holds of block 0 are real')
        bounds = S.eps.bounds['cells'][c]
        require(all(key in bounds for key in ('eb', 'eX', 'xD')), 'the bounds of the cell include those of the holds')
        require(max(abs(l) for _, l in modes) <= S.eps.l_b, 'holds lie in |l| <= l_b')
        J, top = cell['J'], S.last_block(c)
        require(all(abs(n) <= J and 0 <= l <= top for n, l in modes), 'holds lie on resolved modes')
        if ids_only:
            holds = dict(k=holds['k'], **{p: dict.fromkeys(holds[p]) for p in HOLD_PARTS})
    return holds, ids, glob, at_zero | glob, fields


class ColumnIndex:


    def __init__(self, S):
        self.S = S
        self.ids_only = {}
        self.full = {}

    def of(self, c, ids_only=False):
        if ids_only:
            if c not in self.ids_only:
                self.ids_only[c] = joined_columns(self.S, c, True)
            return self.ids_only[c]
        if c not in self.full:
            self.full.clear()
            self.full[c] = joined_columns(self.S, c)
        return self.full[c]

    def prefetch(self, cells, processes=16):


        S = self.S
        missing = [c for c in cells if c not in self.ids_only]
        source = S.columns
        if source is not None and source.port_sets and missing:
            pairs = [(name, c) for c in missing if S.cells['cells'][c]['DL']
                     for name in source.port_sets if c in source.cells_of(name)]
            if pairs:
                _read_positions(source, pairs, processes)
        for c in missing:
            self.ids_only[c] = joined_columns(S, c, True)


_WORKER = {}


def _open_reader(root):

    from ..data.read import Data
    _WORKER['data'] = Data(root)
    stored.OPENED.clear()


def _read_chunk(pairs):

    data = _WORKER['data']
    found = [(name, c, data.port_index(name, c)) for name, c in pairs]
    opened = list(stored.OPENED)
    stored.OPENED.clear()
    return found, opened


def _read_positions(source, pairs, processes):


    chunks = [pairs[i:i + CHUNK] for i in range(0, len(pairs), CHUNK)]
    read = 0
    futures = []
    with ProcessPoolExecutor(min(processes, len(pairs)), mp_context=multiprocessing.get_context('forkserver'),
                             initializer=_open_reader, initargs=(source.data.root,)) as pool:
        try:
            for chunk in chunks:
                futures.append(pool.submit(_read_chunk, chunk))
            for future in as_completed(futures):
                found, opened = future.result()
                stored.OPENED.update(opened)
                for name, c, index in found:
                    source.index_cache[name, c] = index
                read += len(found)
        except BaseException as error:
            for future in futures:
                future.cancel()
            if isinstance(error, BrokenProcessPool):
                require(False, 'a reader process of the port files ended abruptly; not read: %d of %d '
                        '(folder, cell) pairs' % (len(pairs) - read, len(pairs)))
            raise


def _reach(S, c):

    shifts = list(S.cells['cells'][c]['DL'])
    opt = S.opt
    if opt.band_ports:
        near = {0} | set(shifts) | {a + b for a in shifts for b in shifts}
        low = set()
    else:
        near = {0} | {d for d in shifts if abs(d) <= opt.port_reach}
        low = set(shifts) if opt.l_ports_low >= 0 else set()

    def reaches(y, x):
        d = y - x
        return d in near or (d in low and S.ports_near(y, x))
    return reaches


def column_data(S, c, L=None, ids_only=False):




    holds, ids, glob, real, fields = S.column_index.of(c, ids_only)
    if not ids:
        return holds, None
    reaches = _reach(S, c)
    terms = []
    for k, s in fields:
        if L is None:
            if reaches(s[1], 0) or reaches(-s[1], 0):
                terms.append((k, s, 1))
        else:
            for g in ((1, -1) if s[1] else (1,)):
                if reaches(g * s[1], L):
                    terms.append((k, s, g))
    code = {}
    for k, s, g in terms:
        for _, pos in fields[k, s]:
            code[pos.tobytes(), g] = 2 * pos + (glob[pos] | (g > 0))
    if not code:
        return holds, None
    chosen = np.unique(np.concatenate(list(code.values())))
    where = {key: np.searchsorted(chosen, v) for key, v in code.items()}
    port = chosen >> 1
    ports = dict(ids=[ids[i] for i in port], sg=np.where(chosen & 1, 1, -1).tolist(), re=real[port].tolist(),
                 gl=glob[port].tolist(), w={}, u={})
    for k, s, g in terms:
        at = ports[k].setdefault((g * s[0], g * s[1]), [])
        for matrix, pos in fields[k, s]:
            at.append((matrix, where[pos.tobytes(), g], g))
    return holds, ports


def column_keys(hold, ports, L, js):


    keys = []
    if hold and any((n, L) in hold[p] for p in HOLD_PARTS for n in js):
        for name in ('kappa', 'zeta'):
            keys.extend((name, i, 1) for i in range(hold['k']))
    if ports:
        for i, sign, is_real in zip(ports['ids'], ports['sg'], ports['re']):
            keys.append(('eta_real' if is_real else 'eta', i, sign))
    return keys


def _key_order(key):
    kind, i, sign = key
    return COLUMN_KINDS.index(kind), -sign, is_global(i), i


def add_columns(S, leaves, cells, L, n):

    of_cell = {}
    for x in leaves:
        of_cell.setdefault(x[0], []).append(x)
    shared, per_leaf = {}, {}
    for c in cells:
        hold, ports = column_data(S, c, L, True)
        if not hold and not ports:
            continue
        port_keys = tuple(column_keys(None, ports, L, []))
        port_keys = shared.setdefault(port_keys, port_keys)
        J = S.cells['cells'][c]['J']
        for x in of_cell.get(c, []):
            js = range(-J, J + 1) if x[1] == 'C' else [x[1]]
            per_leaf[c, x[1]] = (tuple(column_keys(hold, None, L, js)), port_keys)
    keys = sorted({key for pair in per_leaf.values() for part in pair for key in part}, key=_key_order)
    number = {key: m for m, key in enumerate(keys)}
    positions = {leaf: np.asarray([number[key] for key in hold_keys + port_keys], dtype=np.int32)
                 for leaf, (hold_keys, port_keys) in per_leaf.items()}
    out = []
    for x in leaves:
        p = positions.get((x[0], x[1]))
        if p is not None and len(p):
            x = (x[0], x[1], np.concatenate([x[2], n + p.astype(np.int64)])) + tuple(x[3:])
        out.append(x)
    return out, keys, positions


def port_matrices(S, ports, real, device):


    count = len(ports['ids'])
    is_real = np.asarray(ports['re'], dtype=bool)
    second = np.cumsum(~is_real) - 1
    opt = S.opt
    out = dict(n_ports=count + (second[-1] + 1 if real else 0), w={}, u={}, columns={}, real=real,
               dp=opt.port_reach, lp3=opt.l_ports_low, dp3=opt.port_reach_low, bp=opt.band_ports)
    taken = np.zeros(count, dtype=bool)
    glob = np.asarray(ports['gl'], dtype=bool)
    for kind in ('w', 'u'):
        table = ports[kind]
        for l in sorted({s[1] for s in table}):
            on_l = [(s, entries) for s, entries in table.items() if s[1] == l]
            u = np.unique(np.concatenate([ii for _, entries in on_l for _, ii, _ in entries]))
            local_ports = u[~glob[u]]
            require(not taken[local_ports].any(), 'one port is one field of one kind in one block')
            taken[local_ports] = True
            split = bool(real) and l != 0
            cx = np.nonzero(~is_real[u])[0]
            port_columns = np.concatenate([u, count + second[u[cx]]]) if split else u
            out['columns'][kind, l] = port_columns
            if split:
                out['columns'][kind, -l] = port_columns
            for s, entries in on_l:
                if len(entries) == 1 and np.array_equal(entries[0][1], u):
                    X, _, g = entries[0]
                    Y = X.to(device)
                    require(Y.is_complex(), 'port data are complex')
                    if g < 0:
                        Y = Y.conj().resolve_conj()
                else:
                    dtype = torch.complex128 if any(X.dtype != torch.complex64 for X, _, _ in entries) else torch.complex64
                    rows = max(X.shape[0] for X, _, _ in entries)
                    Y = torch.zeros(rows, len(u), dtype=dtype, device=device)
                    for X, ii, g in entries:
                        B = X.to(device=device, dtype=dtype)
                        if g < 0:
                            B = B.conj().resolve_conj()
                        at = torch.as_tensor(np.searchsorted(u, ii), device=device)
                        Y[rows - X.shape[0]:, at] = B
                if split:
                    Z = torch.cat([Y, 1j * Y[:, torch.as_tensor(cx, device=Y.device)]], dim=1)
                    out[kind][s] = Z
                    out[kind][-s[0], -l] = Z.conj().resolve_conj()
                else:
                    out[kind][s] = Y
    return out
