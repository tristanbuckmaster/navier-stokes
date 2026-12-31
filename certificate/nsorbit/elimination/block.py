









import os
import threading
from collections import deque, namedtuple
from concurrent.futures import ThreadPoolExecutor

import numpy
import torch

from nsorbit.data import require
from nsorbit.elimination import stored_forms as sf
from nsorbit.elimination.numeric import eliminate_fronts, reserve_card_memory
from nsorbit.elimination.symbolic import symbolic_fronts

COLUMN_FLOOR = -5
BIG_LEAF = 3000
DUMP_ORDER = 2600
DUMP_COUNT = 2
BLOCK_ENTRIES = 2 ** 24

LowerTriangles = namedtuple('LowerTriangles', ['hi', 'lo', 'n'])
LowerTriangles.__doc__ = """A leaf pair given by the lower triangles, row by row, of its two matrices of order n:
hi and lo are 1-D arrays or tensors of length n(n + 1)/2."""


def host_array(value):

    if isinstance(value, torch.Tensor):
        return value.detach().cpu().resolve_conj().numpy()
    return numpy.asarray(value)


def full_from_lower(v, n, device):








    v = torch.as_tensor(v).to(device)
    require(v.dim() == 1 and v.numel() == n * (n + 1) // 2,
            "a lower triangle of order n has n(n + 1)/2 entries")
    A = torch.zeros((n, n), dtype=v.dtype, device=device)
    rows = max(1, BLOCK_ENTRIES // max(n, 1))
    for r0 in range(0, n, rows):
        r1 = min(n, r0 + rows)

        s0, s1 = r0 * (r0 + 1) // 2, r1 * (r1 + 1) // 2
        i = torch.repeat_interleave(torch.arange(r0, r1, device=device),
                                    torch.arange(r0 + 1, r1 + 1, device=device))
        j = torch.arange(s0, s1, device=device) - i * (i + 1) // 2
        A[i, j] = v[s0:s1]
    for r0 in range(0, n, rows):
        r1 = min(n, r0 + rows)

        M = A[:, r0:r1].transpose(0, 1)
        if A.is_complex():
            M = torch.complex(M.real, 0.0 - M.imag)
        upper = (torch.arange(n, device=device)[None, :]
                 > torch.arange(r0, r1, device=device)[:, None])
        A[r0:r1] = torch.where(upper, M, A[r0:r1])
    return A


def part_of_fronts(fronts, leaves, parts):





    part_of_cell = {}
    for a, cells in enumerate(parts):
        for cell in cells:
            part_of_cell[cell] = a
    require(len(part_of_cell) == sum(len(cells) for cells in parts),
            "the parts of the cells are not disjoint")
    last = len(fronts) - 1
    own = []
    for f, (_, _, children) in enumerate(fronts):
        parts_met = set()
        for kind, index in children:
            if kind == 'leaf':
                parts_met.add(part_of_cell[leaves[index][0]])
            else:
                parts_met.add(own[index])
        if len(parts_met) == 1 and f != last:
            own.append(parts_met.pop())
        else:
            own.append(-1)
    return numpy.array(own)


def handed_on(roots):

    arrays = {}
    numbers = {}
    for g, form in roots.items():
        if form is None:
            numbers[str(g)] = None
            continue
        numbers[str(g)] = {
            'scalars': {key: value for key, value in form.items()
                        if key != 'file' and numpy.ndim(value) == 0},
            'tensors': [key for key, value in form.items()
                        if isinstance(value, torch.Tensor)],
        }
        for key, value in form.items():
            if key != 'file' and numpy.ndim(value) > 0:
                arrays['%s_%s' % (g, key)] = host_array(value)
    return arrays, numbers


def taken_over(arrays, numbers):

    roots = {}
    for g, entry in numbers.items():
        if entry is None:
            roots[int(g)] = None
            continue
        prefix = '%s_' % g
        form = dict(entry['scalars'])
        for name in arrays:
            if name.startswith(prefix):
                key = name[len(prefix):]
                if key in entry['tensors']:
                    form[key] = torch.as_tensor(numpy.asarray(arrays[name]))
                else:
                    form[key] = arrays[name]
        roots[int(g)] = form
    return roots


def free_pivot_counts(fronts, rank, stage):

    is_free = numpy.zeros(len(rank), dtype=numpy.int8)
    placed = rank >= 0
    is_free[rank[placed]] = numpy.asarray(stage)[:len(placed)][placed] != 1
    return [int(numpy.count_nonzero(is_free[ids[:k]])) for ids, k, _ in fronts]


def dense_limit(card_gb, device_gb, cx):

    cap = 30000 if cx else 42000
    return int(min(cap, ((0.86 * card_gb - device_gb - 9) * 1e9 / (16 * (cx + 1))) ** 0.5))


def dense_front_sample(directory):





    written = [0, 0]

    def write(f, ids, k, M0, M, p, report):
        negative = 1 if report is not None and report['n_neg'] > 0 else 0
        if k > 0 and written[negative] < DUMP_COUNT and (negative or f % 11 == 0):
            written[negative] += 1
            numpy.savez(os.path.join(directory, 'front_%05d' % f),
                        front_hi=host_array(M0[0]), front_lo=host_array(M0[1]),
                        factor_hi=host_array(M[0][:, :k]), factor_lo=host_array(M[1][:, :k]),
                        complement_hi=host_array(M[0][k:, k:]),
                        complement_lo=host_array(M[1][k:, k:]),
                        expo=host_array(report['expo']),
                        neg=numpy.asarray(report['neg'], dtype=numpy.int64),
                        k=k, block=512, delta=host_array(report['delta']))

    return DUMP_ORDER, write


def eliminate_block(leaves, tree, kept, cx, read_leaf, arena, *, delta=1e-19,
                    card_gb=None, stage=None, n_columns=0, dump_dir=None,
                    block_data=None, parts=None, part=None, part_results=None,
                    handed_dir=None, packed=None):



















    kept = numpy.asarray(kept, dtype=numpy.int64)
    fronts, rank = symbolic_fronts(leaves, tree, kept, stage=stage)

    if n_columns:
        sf.COLUMN_RULE[:] = [int(numpy.max(rank)) + 1 - n_columns, COLUMN_FLOOR]
    else:
        sf.COLUMN_RULE[:] = [1 << 62, 0]

    free_pivots = None if stage is None else free_pivot_counts(fronts, rank, stage)

    device = arena.device
    require(arena.device_used == 0 and arena.host_used == 0 and arena.journal is None,
            "the arena of the card is not empty")
    arena.peak = 0
    sf.reset_flags(device)

    options = {}
    ahead_bytes = 3e10
    if card_gb:
        require("expandable_segments:True" in os.environ.get('PYTORCH_CUDA_ALLOC_CONF', ''),
                "the card allocator grows in place")
        if not getattr(arena, 'hold', False):
            reserve_card_memory(arena, card_gb)
        options = {'dense_limit': dense_limit(card_gb, arena.device_budget / 1e9, cx),
                   'reserve': 5e9 + 0.14e9 * card_gb}
        ahead_bytes = 0.28e9 * card_gb

    if dump_dir is not None:
        options['dump'] = dense_front_sample(dump_dir)

    only = list(range(len(fronts)))
    roots = {}
    if part is not None:
        own = part_of_fronts(fronts, leaves, parts)
        wanted = -1 if part == 'top' else int(part)
        only = [f for f in range(len(fronts)) if own[f] == wanted]
        options['only'] = only
        if part == 'top':
            require(len(part_results) == len(parts), "a part is missing")
            handed = [taken_over(arrays, numbers['roots']) for arrays, numbers in part_results]

            def external(g):
                form = handed[own[g]][g]
                if form is None:
                    return None
                return sf.read_form(sf.Ranks(single=True), arena,
                                    dict(form, file='complement_%d' % g), True,
                                    handed_dir, host=False)

            options['external'] = external
        else:
            def finished(g, S):
                if S is None:
                    roots[g] = None
                else:
                    roots[g] = sf.form_meta(sf.write_form(S, handed_dir, 'complement_%d' % g, arena))

            options['finished'] = finished

    order = [index for f in only for kind, index in fronts[f][2] if kind == 'leaf']

    def big(j):
        return len(leaves[j][2]) > BIG_LEAF

    local = threading.local()

    def worker_stream():
        if not hasattr(local, 'stream'):
            torch.cuda.set_device(device)
            local.stream = torch.cuda.Stream(device=device)
        return local.stream

    def fetch(i):
        H, L, n_neg, n_free = read_leaf(i)
        if isinstance(H, LowerTriangles):
            full = None
            if big(i):
                stream = worker_stream()
                try:
                    stream.wait_stream(torch.cuda.default_stream(device))
                    with torch.cuda.stream(stream):
                        full = (full_from_lower(H.hi, H.n, device), full_from_lower(H.lo, H.n, device))
                    stream.synchronize()
                except torch.cuda.OutOfMemoryError:
                    full = None
            if full is None:
                host = torch.device('cpu')
                full = (full_from_lower(H.hi, H.n, host), full_from_lower(H.lo, H.n, host))
            return full[0], full[1], n_neg, n_free
        if isinstance(H, dict) and 'pieces' in H:
            return H, L, n_neg, n_free
        if isinstance(H, dict) or big(i):
            stream = worker_stream()
            try:
                sources = H['panels'] if isinstance(H, dict) else [t for t in (H, L) if t is not None]
                targets = [torch.empty(s.shape, dtype=s.dtype, device=device) for s in sources]
                stream.wait_stream(torch.cuda.default_stream(device))
                with torch.cuda.stream(stream):
                    for target, source in zip(targets, sources):
                        target.copy_(source)
                stream.synchronize()
                if isinstance(H, dict):
                    H = dict(H, panels=targets)
                else:
                    H, L = (targets + [None])[:2]
            except torch.cuda.OutOfMemoryError:
                pass
        return H, L, n_neg, n_free

    pending = deque()
    position = 0
    leaf_totals = [0, 0]
    leaf_summaries = []
    pack_arena = sf.Arena(device, 1e18, 0) if packed is not None else None
    pool = ThreadPoolExecutor(6)

    def squared_orders_of_big(indices):
        return sum(len(leaves[j][2]) ** 2 for j in indices if big(j))

    def load(i):
        nonlocal position
        while (position < len(order) and len(pending) < 200
               and sum(1 for j, _ in pending if big(j)) < 3
               and (not pending
                    or squared_orders_of_big([order[position]] + [j for j, _ in pending])
                    * (16 * (cx + 1)) <= ahead_bytes)):
            pending.append((order[position], pool.submit(fetch, order[position])))
            position += 1
        j, future = pending.popleft()
        require(i == j, "leaves are asked for out of order")
        H, L, n_neg, n_free = future.result()
        require(n_neg >= 0 and n_free >= 0, "negative counts of a leaf")
        leaf_totals[0] += n_neg
        leaf_totals[1] += n_free
        leaf_summaries.append((i, n_neg, n_free))
        if packed is not None and not isinstance(H, dict) and packed(i):
            single_rank = sf.Ranks(single=True)
            lower = torch.zeros_like(H) if L is None else L
            S = sf.pack_form(single_rank, pack_arena, H.to(device).contiguous(),
                             lower.to(device).contiguous(), numpy.arange(H.shape[0]))
            single_rank.check_flags()
            torch.cuda.synchronize()
            H = sf.form_to_dict(S, on_card=True)
            S.free(pack_arena)
        stream = torch.cuda.current_stream()
        if isinstance(H, dict):
            require('sg' not in H and 'cj' not in H, "signs or conjugation on a leaf of a block")
            for panel in H['panels']:
                if panel.is_cuda:
                    panel.record_stream(stream)
            return H
        for t in (H, L):
            if t is not None and t.is_cuda:
                t.record_stream(stream)
        H = H.resolve_conj()
        if L is not None:
            L = L.resolve_conj()
        if L is None and cx:
            if not H.is_cuda:
                H = H.clone()
            H.diagonal().imag.zero_()
        return H, L

    try:
        S, report = eliminate_fronts(leaves, load, fronts, rank, arena, cx, delta=delta,
                                     free_pivots=free_pivots, **options)
    finally:
        pool.shutdown()
    require(not pending and position == len(order), "leaves left unread")

    if part is not None and part != 'top':
        arrays, numbers = handed_on(roots)
        return arrays, {'roots': numbers, 'report': report, 'leaves': list(leaf_totals),
                        'leaf_summaries': leaf_summaries}

    for _, other in part_results or []:
        r = other['report']
        report['n_neg'] += r['n_neg']
        report['sur'] = max(report['sur'], r['sur'])
        report['extra_attempts'] += r['extra_attempts']
        report['neg'] = report['neg'] + [tuple(x) for x in r['neg']]
        report['fronts'] = sorted(report['fronts'] + [tuple(x) for x in r['fronts']])
        leaf_totals[0] += other['leaves'][0]
        leaf_totals[1] += other['leaves'][1]
        leaf_summaries += [tuple(x) for x in other['leaf_summaries']]

    require([s[0] for s in report['fronts']] == list(range(len(fronts)))
            and sorted(s[0] for s in leaf_summaries) == list(range(len(leaves))),
            "every front and every leaf exactly once")
    require((S is None) == (len(kept) == 0), "a root form exactly when variables are kept")
    require(sum(s[3] for s in report['fronts']) == report['n_neg']
            and [sum(s[1] for s in leaf_summaries), sum(s[2] for s in leaf_summaries)] == leaf_totals,
            "the counts add up")

    saved = sf.form_to_dict(S) if S is not None else sf.empty_form_dict()
    if S is not None:
        S.free(arena)
    root_arrays = {'panel_%d' % p: host_array(panel) for p, panel in enumerate(saved['panels'])}
    root_arrays.update({key: host_array(value) for key, value in saved.items() if key != 'panels'})
    root_numbers = dict(block_data or {}, kept=kept.tolist(), n_neg=report['n_neg'],
                        n_neg_leaves=leaf_totals[0], n_free_leaves=leaf_totals[1])
    report['front_summaries'] = report.pop('fronts')
    report['leaf_summaries'] = sorted(leaf_summaries)
    report['passes'] = [(len(fronts), max(len(ids) for ids, _, _ in fronts))]
    return root_arrays, root_numbers, report
