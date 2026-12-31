






import numpy as np

from nsorbit.data import require

KEPT = 1 << 40


def harmonic_path(key):

    if key == "C":
        return ()
    return key if isinstance(key, tuple) else (key,)


def _postorder(tree):

    stack = [(tree, False)]
    while stack:
        node, expanded = stack.pop()
        if isinstance(node, list) and not expanded:
            stack.append((node, True))
            stack.append((node[1], False))
            stack.append((node[0], False))
        else:
            yield node


def symbolic_fronts(leaves, tree, kept, small=1500, lazy=0.15, stage=None):








    kept = np.asarray(kept)
    n_ids = max(int(ids.max()) for _, _, ids in leaves if len(ids)) + 1
    mult = np.zeros(n_ids, np.int64)
    for _, _, ids in leaves:
        require(len(np.unique(ids)) == len(ids), "a variable twice in one leaf")
        mult[ids] += 1
    require((mult[kept] > 0).all() and len(np.unique(kept)) == len(kept), "each kept variable once, and in some leaf")
    mult[kept] += KEPT
    if stage is not None:
        stage = np.asarray(stage)

    fronts = []
    rank = np.full(n_ids, -1, np.int64)
    next_rank = 0
    leaves_of = {}
    for i, (cell, _, _) in enumerate(leaves):
        leaves_of.setdefault(cell, []).append(i)
    taken = np.zeros(len(leaves), int)

    def complete(groups, force):

        nonlocal next_rank
        ids = np.unique(np.concatenate([g[0] for g in groups]))
        seen = np.zeros(len(ids), np.int64)
        for g in groups:
            seen[np.searchsorted(ids, g[0])] += g[1]
        parts = [p for g in groups for p in g[2]]
        ready = seen == mult[ids]
        waits = not force and (len(ids) < small or (len(parts) == 1 and ready.sum() < lazy * len(ids)))
        if (not ready.any() and not (force == 2 and len(parts) > 1)) or waits:
            return ids, seen, parts
        while True:
            split = stage is not None and ready.any() and stage[ids[ready]].min() < stage[ids[ready]].max()
            if split:
                ready &= stage[ids] == stage[ids[ready]].min()
            k = int(ready.sum())
            rank[ids[ready]] = next_rank + np.arange(k)
            next_rank += k
            fronts.append((ids, k, parts))
            ids, seen, parts = ids[~ready], seen[~ready], [("front", len(fronts) - 1)]
            if not split:
                return ids, seen, parts
            ready = seen == mult[ids]

    def of_cell(cell):
        by_key = {}
        require(cell in leaves_of, "a cell of the tree without leaves, or twice in the tree")
        for i in leaves_of.pop(cell):
            key = harmonic_path(leaves[i][1])
            require(key not in by_key, "two leaves of one cell with the same key")
            taken[i] += 1
            ids = np.sort(leaves[i][2])
            by_key[key] = complete([(ids, np.ones(len(ids), np.int64), [("leaf", i)])], 0)
        return by_key

    def merge(left, right):

        present = set(left) | set(right)
        by_key = {}
        for side in (left, right):
            for key, g in side.items():
                head = next(key[:j] for j in range(len(key) + 1) if key[:j] in present)
                by_key.setdefault(head, []).append(g if head == key else complete([g], 1))
        return {key: complete(by_key[key], 0) for key in sorted(by_key)}

    values = []
    for node in _postorder(tree):
        if isinstance(node, list):
            right = values.pop()
            values.append(merge(values.pop(), right))
        else:
            values.append(of_cell(node))
    top = values.pop()
    root = complete([complete([g], 1) for g in top.values()], 2)
    require(not leaves_of and (taken == 1).all(), "a cell or a leaf outside the tree")
    require(set(root[0]) == set(kept), "the root does not hold exactly the kept variables")
    rank[kept] = next_rank + np.arange(len(kept))
    require((rank[mult > 0] >= 0).all(), "a variable that is neither eliminated nor kept")
    return [(np.sort(rank[ids]), k, parts) for ids, k, parts in fronts], rank
