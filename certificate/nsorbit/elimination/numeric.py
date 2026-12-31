













import os
import time

import numpy as np
import torch
import torch.distributed as dist

from nsorbit.arith.front import SUM_FACTOR, add_to_diagonal, pow2_exponent
from nsorbit.arith.residue_product import ArithmeticFault, exact_pow2, moduli_plan
from nsorbit.data import require
from nsorbit.elimination import factor
from nsorbit.elimination import stored_forms as sf

BITS = 90
LARGEST_MARGIN = 19
SHIFT_STEP = 100.0


def free_card_memory(arena):

    cap = arena.cap if getattr(arena, "cap", None) is not None else 1e30
    if getattr(arena, "hold", None):
        return cap - torch.cuda.memory_allocated()
    return min(torch.cuda.mem_get_info()[0], cap - torch.cuda.memory_reserved())


def reserve_card_memory(arena, gb):

    torch.cuda.set_per_process_memory_fraction(min(1.0, (gb + 5) / 85.0))
    arena.cap = gb * 1e9 * 0.985
    arena.hold = 1
    blocks = []
    total = 0
    while total < arena.cap - 1.2e9:
        try:
            blocks.append(torch.empty(10 ** 9, dtype=torch.uint8, device=arena.device))
            total += 10 ** 9
        except torch.cuda.OutOfMemoryError:
            time.sleep(0.3)
    torch.cuda.empty_cache = lambda *args, **kwargs: None


def tile_sizes(arena, card_group, n, k, cx, need, reserve):

    torch.cuda.empty_cache()
    width = 8192 >> cx
    budget = arena.device_budget
    used = arena.device_used
    m = n - k
    complement_bytes = need + (6 * (cx + 1)) * (m ** 2) / card_group.size
    spare = free_card_memory(arena) - max(min(need, budget), min(budget - used, complement_bytes)) - reserve
    if card_group.size > 1:
        t = torch.tensor([spare], dtype=torch.float64, device=card_group.device)
        dist.all_reduce(t, op=dist.ReduceOp.MIN, group=card_group.group)
        spare = float(t.item())
    channels = moduli_plan(2 * BITS, cx).n_chan
    row_bytes = 12 * (cx + 1) * width + 16
    spare = spare + 3e9
    rows = int(min(20480 if card_group.size == 1 else 32768,
                   sf.round_up(int(m / card_group.size * 1.03) + 128, 128)))
    staged = used + need > budget
    base = 3 * 16384 * (card_group.size > 1 or staged)
    while True:
        per_row = (spare - channels * (rows + 16384) * width
                   - (base + 2 * rows * staged) * row_bytes - 2e9) / (channels + 28 * (cx + 1))
        if per_row >= (2 if rows > 12000 else 1) * rows * width or rows <= 2048:
            break
        rows = max(2048, int(rows * 0.8) // 128 * 128)
    if card_group.size > 1:
        t = torch.tensor([-per_row, -rows], dtype=torch.float64, device=card_group.device)
        dist.all_reduce(t, op=dist.ReduceOp.MAX, group=card_group.group)
        per_row = -(t[0].item())
        rows = int(-(t[1].item()))
    if spare > 27e9:
        pivot_rows = 16384
    elif spare > 15e9 or cx == 0:
        pivot_rows = 8192
    else:
        pivot_rows = 4096
    return {
        "pass_rows_schur": rows,
        "pass_cols_schur": int(max(width, per_row // rows // width * width)),
        "mem_rows_x": min(12e9, max(1e9, 0.3 * spare)),
        "pass_rows_x": max(2048, int(0.15 * spare / channels / width)),
        "pass_rows_pivot": pivot_rows,
    }


def eliminate_fronts(leaves, load, fronts, rank, arena, cx, *, card_group=None, delta=1e-21,
                     margin_start=1, reserve=9e9, overflow_dir=None, tiles=None,
                     dense_limit=None, free_pivots=None, dump=None, only=None,
                     external=None, finished=None):

    require(0 < delta <= 1e-9, "the shift lies in (0, 1e-9]")
    card_group = card_group or sf.Ranks(single=True)
    if card_group.size > 1:
        dense_limit = -1
    if dense_limit is None or dense_limit == 0:
        dense_limit = 30000 if cx else 42000
    dev = card_group.device
    dtype = torch.complex128 if cx else torch.float64
    automatic_tiles = tiles is None

    report = {"n_neg": 0, "sur": 0.0, "largest": 0, "fronts": [], "neg": [],
              "neg_over_free": 0, "extra_attempts": 0}
    done = {}
    in_use = set()
    parent = {}
    for f, (_, _, parts) in enumerate(fronts):
        for kind, i in parts:
            if kind == "front":
                parent[i] = f
    if only is None:
        only = list(range(len(fronts)))
    here = set(only)

    def spill_name(g):
        return "s%d_%d" % (g, card_group.rank)

    def on_host(S):
        return any(panel.host_run is not None for panel in S.panels)

    def clear(want):
        torch.cuda.empty_cache()
        for g, S in list(done.items()):
            if free_card_memory(arena) >= want:
                break
            if S is not None:
                in_use.add(g)
                arena.move_to_host(S)
                in_use.clear()
                torch.cuda.empty_cache()

    def when_full():
        for g, S in done.items():
            if (overflow_dir and S is not None and S.panels is not None
                    and g not in in_use and on_host(S)):
                sf.write_form(S, overflow_dir, spill_name(g), arena)
                return True
        return None

    arena.when_full = when_full

    def make_room(words, keep):
        for g, S in list(done.items()):
            host_free = ((len(arena.host_words) if arena.host_words is not None else 0)
                         - arena.host_used // 4)
            if host_free >= words or overflow_dir is None:
                break
            if S is not None and S.panels is not None and g not in keep:
                sf.write_form(S, overflow_dir, spill_name(g), arena)

    def as_addend(M, i):
        ids = rank[leaves[i][2]]
        if isinstance(M, sf.StoredForm):
            return M
        if isinstance(M, dict) and "pieces" in M:
            return sf.form_from_pieces(card_group, arena, ids, M["pieces"], M["get"], cx,
                                       host=card_group.size > 1 and len(ids) > 2e5)
        if card_group.size > 1 and not isinstance(M, dict):
            H, L = (M, None) if torch.is_tensor(M) else M
            return sf.form_from_pieces(card_group, arena, ids, [(0, len(H), 0, len(H))],
                                       lambda *_: (H, L), cx)
        if isinstance(M, dict):
            return sf.relabel_form(card_group, arena, M, ids, sg=M.get("sg"),
                                   cj=M.get("cj", False), host=card_group.size > 1)
        H, L = (M, None) if torch.is_tensor(M) else M
        H = H.to(dev)
        require(H.dtype == dtype and H.shape == (len(ids), len(ids))
                and (L is None or (L.dtype == dtype and L.shape == H.shape)),
                "a leaf matrix of the wrong type or order")
        H = H.resolve_conj().contiguous()
        if L is not None:
            L = L.to(dev).resolve_conj().contiguous()
        return (ids, H, L)

    def leaf(i):
        return as_addend(load(i), i)

    def positions(ids, sub):
        return torch.from_numpy(np.searchsorted(ids, np.asarray(sub))).to(dev)

    def assemble(ids, plain, forms):

        n = len(ids)
        pos = [positions(ids, x[0]) for x in plain]
        size = torch.zeros(n, dtype=torch.float64, device=dev)
        for x, px in zip(plain, pos):
            d = x[1].diagonal()
            d = d.real if d.is_complex() else d
            size.index_add_(0, px, d.abs())
        for S in forms:
            value = torch.where(S.diag != 0, S.diag.abs(), S.rowmax)
            size.index_add_(0, positions(ids, S.ids), value * exact_pow2(2 * S.expo))
        p = pow2_exponent(torch.sqrt(size))

        col = sf.column_mask(ids, dev)
        if col is not None:
            p = torch.where(col, torch.clamp(p, min=sf.COLUMN_RULE[1]), p)
            for x, px in zip(plain, pos):
                c = torch.nonzero(col[px]).flatten()
                if c.numel() == 0:
                    continue
                H = x[1]
                w = exact_pow2(-p[px])
                t = torch.arange(len(px), device=dev)
                above = (H[c, :].abs() * w * (t[None, :] < c[:, None])).amax(dim=1)
                below = (H[:, c].T.abs() * w * (t[None, :] > c[:, None])).amax(dim=1)
                largest = torch.maximum(above, below)
                floor = torch.where(largest > 0, pow2_exponent(largest),
                                    torch.full_like(largest, -999)).to(p.dtype)
                j = px[c]
                p[j] = torch.maximum(p[j], floor)
            for S in forms:
                j = positions(ids, S.ids)
                p[j] = torch.where(col[j] & (S.rowmax > 0),
                                   torch.maximum(p[j], S.expo + pow2_exponent(S.rowmax)), p[j])
        if card_group.size > 1:
            card_group.require_equal(p, "the exponents of a front")

        M = torch.zeros((2, n, n), dtype=dtype, device=dev)
        amax = torch.zeros(n, dtype=torch.int64, device=dev)
        hash_rows = torch.from_numpy(sf.odd_hash(ids, 1)).to(dev)
        hash_cols = torch.from_numpy(sf.odd_hash(ids, 2)).to(dev)
        staged = any(on_host(S) for S in forms)
        staging = torch.zeros(2 ** 24 if staged else 4, dtype=torch.int32, device=dev)
        for x, px in zip(plain, pos):
            sf.add_leaf_block(x[1], x[2], px.to(torch.int32), (-p[px]).contiguous(),
                              M[0], M[1], amax)
        for S in forms:
            a = sf.Addend(S, ids, np.arange(n), p, dev)
            a.add_into(M[0], M[1], 0, n, 0, n, amax, hash_rows, hash_cols, staging)
            require(int(a.checksum_acc) == S.checksum, "the checksum of a complement differs")
        if forms:
            add_to_diagonal(M[0], M[1], factor.pending_surplus(forms, ids, p, dev), -1.0)
        return M, p, (amax.view(torch.float64), len(plain) + len(forms))

    def take_back(g):
        S = done.pop(g) if g in here else external(g)
        if g in here and S is not None and S.file:
            name = S.file
            if S.panels is None:
                S = sf.read_form(card_group, arena, sf.form_meta(S), False, overflow_dir)
            S.file = None
            os.remove(os.path.join(overflow_dir, name))
        return S

    for f in only:
        ids, k, parts = fronts[f]
        n = len(ids)
        kids = [i for kind, i in parts if kind == "front"]
        leaf_parts = [i for kind, i in parts if kind == "leaf"]


        large = int(n > dense_limit)
        W = sum((len(fronts[i][0]) - fronts[i][1]) ** 2 / 2 for i in kids
                if i not in done or (done[i] is not None and done[i].panels is None))
        W += sum(len(leaves[i][2]) ** 2 / 2 for i in leaf_parts)
        W += (n - k) ** 2 / 2 + max(0, n * k - k * k / 2
                                    - arena.device_budget * card_group.size / (12 * (cx + 1)))
        words = (arena.device_used / 4 * large + 1.15 * 3 * (cx + 1) / card_group.size * W) * large
        make_room(words, kids)

        plain = [leaf(i) for i in leaf_parts]
        forms = [take_back(i) for i in kids]
        for i, S in zip(kids, forms):
            kept = fronts[i][0][fronts[i][1]:]
            require(np.array_equal(np.asarray(kept),
                                   np.asarray(S.ids) if S is not None else np.asarray(kept)[:0]),
                    "a complement on other variables than its front left")
        forms = [x for x in forms + plain if x is not None and isinstance(x, sf.StoredForm)]
        plain = [x for x in plain if not isinstance(x, sf.StoredForm)]
        margin_pivot = margin_start

        if n > dense_limit:
            for x in plain:
                order = len(x[0])
                if order > 5000:
                    clear(23.0 * (cx + 1) * order ** 2 + 2e9)
                o = np.argsort(x[0])
                M, p, _ = assemble(x[0][o], [x], [])
                forms.append(sf.pack_form(card_group, arena, M[0], M[1], x[0][o], e=p))
                del M
            need = 12 * (cx + 1) * (n * k - k * k // 2) * 1.02 / card_group.size
            plain = []
            for S in list(done.values()) + forms:
                if arena.device_used + need > arena.device_budget and S is not None:
                    in_use.update(g for g, T in done.items() if T is S)
                    arena.move_to_host(S)
                    in_use.clear()
            torch.cuda.empty_cache()

        shift = delta
        while True:
            try:
                if n > dense_limit and k > 0:
                    if automatic_tiles:
                        tiles = tile_sizes(arena, card_group, n, k, cx, need, reserve)
                    S, res = factor.eliminate_front_packed(
                        card_group, arena, forms, ids, k, bits=BITS, delta=shift,
                        margin_pivot=margin_pivot, margin_rows=1 + margin_pivot // 3, **tiles)
                    sur = res["sur"]
                else:
                    M, p, pre = assemble(ids, plain, forms)
                    M0 = M.clone() if dump is not None and n <= dump[0] else None
                    if k > 0:
                        res = factor.eliminate_front_dense(
                            M[0], M[1], k, bits=BITS, delta=shift, n_add=0,
                            margin_pivot=margin_pivot, margin_rows=1 + margin_pivot // 3,
                            restore_units=False, assembly_term=pre,
                            keep_F_neg=M0 is not None, columns=sf.column_mask(ids, dev))
                        e = p + res["expo"]
                        sur = float(res["sur"].max())
                        sur_kept = None
                    else:


                        res = {"n_neg": 0}
                        e = p
                        amax, N = pre
                        sur_kept = ((2.0 ** -104 * N) * (amax * n + torch.sum(amax))) * SUM_FACTOR
                        sur = float(sur_kept.max())
                    if M0 is not None:
                        dump[1](f, ids, k, M0, M, p, res)
                    S = None if n == k else sf.pack_form(
                        card_group, arena, M[0][k:, k:], M[1][k:, k:], ids[k:], e=e[k:],
                        sur=sur_kept, clean=True)
                    del M, M0
                    for T in forms:
                        T.free(arena)
                break
            except ArithmeticFault as x:
                if x.kind == "surplus" and shift < 1e3 * delta:
                    shift = shift * SHIFT_STEP
                    margin_pivot -= 3
                elif margin_pivot >= LARGEST_MARGIN or x.kind != "fault_word":
                    raise
                margin_pivot += 3
                report["extra_attempts"] += 1
                sf.reset_flags(dev)

        if finished is not None and parent.get(f) not in here:
            finished(f, S)
        else:
            done[f] = S

        n_neg = int(res["n_neg"])
        report["n_neg"] += n_neg
        report["sur"] = max(report["sur"], sur)
        report["largest"] = max(report["largest"], n)
        report["fronts"].append((f, n, k, n_neg, sur, shift, margin_pivot))
        excess = n_neg - (free_pivots[f] if free_pivots is not None else 0)
        report["neg_over_free"] += excess
        if excess != 0:
            mag = torch.as_tensor(res["mag"]) if n_neg else None
            report["neg"].append((f, n, k, excess,
                                  float(mag.min()) if n_neg else 0.0,
                                  float(mag.max()) if n_neg else 0.0))

    if finished is not None:
        require(len(done) == 0, "a complement left over in a part")
        return None, report
    require(list(done) == [len(fronts) - 1], "the root is not the last front")
    return done[len(fronts) - 1], report
