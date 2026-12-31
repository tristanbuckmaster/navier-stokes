from __future__ import annotations

import concurrent.futures
import hashlib
import multiprocessing
import os
import string

from ..data import require
from .store import file_checksum

LIST = "SHA256SUMS"
HASH_PROCESSES = 8
NAME_CHARACTERS = frozenset(string.ascii_letters + string.digits)
HEX = frozenset("0123456789abcdef")


def plain_name(name) -> bool:
    return isinstance(name, str) and name != "" and set(name) <= NAME_CHARACTERS


def _options(ctx) -> dict:
    return ctx.store.plan(ctx.stage).get("options", {})


def own_name(options: dict) -> str:
    name = options.get("data_hash_name")
    require(plain_name(name), "data_hash: the run names its unit with letters and digits only")
    return name


def list_of(root: str, options: dict) -> tuple[str, bool]:
    root = os.path.abspath(root)
    path = os.path.abspath(options["data_list"]) if options.get("data_list") else os.path.join(root, LIST)
    return path, os.path.commonpath([root, path]) == root


def read_list(path: str) -> dict:
    listed = {}
    with open(path, "rb") as f:
        text = f.read().decode("utf-8")
    require(text.endswith("\n"), "data_hash: the list ends with a new line")
    for line in text[:-1].split("\n"):
        digest, sep, name = line.partition("  ")
        require(sep == "  " and len(digest) == 64 and set(digest) <= HEX, "data_hash: a line of the list is <sha256>  <path>")
        require(name != "" and not name.startswith(("/", "\\")) and ".." not in name.split("/")
                and os.path.normpath(name) == name, "data_hash: a path of the list is a plain path inside the data")
        require(name not in listed, "data_hash: every path is listed once")
        listed[name] = digest
    return listed


def list_digest(listed: dict) -> str:
    text = "".join(digest + "  " + name + "\n" for name, digest in sorted(listed.items()))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def files_of(root: str) -> set:
    found, seen = set(), set()
    for d, subdirs, names in os.walk(root, followlinks=True):
        real = os.path.realpath(d)
        require(real not in seen, "data_hash: no folder of the data is reached twice through links")
        seen.add(real)
        subdirs.sort()
        for n in names:
            found.add(os.path.relpath(os.path.join(d, n), root))
    return found


def _mark(path: str) -> str:
    stat = os.stat(path)
    return f"{stat.st_size} {stat.st_mtime_ns} {stat.st_ino}"


def _write_table(table: str, entries: dict) -> int:
    os.makedirs(table, exist_ok=True)
    for name, (mark, digest) in entries.items():
        entry = os.path.join(table, hashlib.sha256(name.encode()).hexdigest())
        with open(f"{entry}.{os.getpid()}.t", "w") as f:
            f.write(f"{mark} {digest}")
        os.replace(f"{entry}.{os.getpid()}.t", entry)
    return len(entries)


def _first(names) -> str:
    return names[0] if names else ""


def units(ctx) -> list[str]:
    own = own_name(_options(ctx))
    d = ctx.store.stage_dir("data_hash")
    present = [n for n in os.listdir(d) if os.path.isfile(os.path.join(d, n, "DONE"))] if os.path.isdir(d) else []
    require(all(plain_name(n) for n in present), "data_hash: the units present are named with letters and digits only")
    return sorted(set(present) | {own})


def _only_this_unit_started(work: str, unit: str) -> bool:
    from .worker import STARTS, starts
    folder = os.path.join(os.path.abspath(work), STARTS)
    others = [n for n in os.listdir(folder) if n != "data_hash"] if os.path.isdir(folder) else []
    mine = os.path.join(folder, "data_hash")
    logs = sorted(os.listdir(mine)) if os.path.isdir(mine) else []
    return not others and logs == [unit + ".log"] and len(starts(work, "data_hash", unit)) >= 2


def run(ctx, unit: str) -> None:
    options = _options(ctx)
    require(unit == own_name(options), "data_hash: a start hashes the data under its own name only")
    table = os.path.join(ctx.work, "data_digests")
    table_empty = not os.path.isdir(table) or not os.listdir(table)
    left_by_own_start = not table_empty and _only_this_unit_started(ctx.work, unit)
    require(table_empty or left_by_own_start, "data_hash: the table of data digests is empty at the start of the unit, "
                                              "or only earlier starts of this unit ran in this WORK")
    build = os.path.join(ctx.work, "build")
    build_empty = not os.path.isdir(build) or not os.listdir(build)
    require(build_empty, "data_hash: the build folder was empty at the start of the unit")
    root = os.path.abspath(ctx.data.root)
    path, inside = list_of(root, options)
    listed = read_list(path)
    found = files_of(root)
    if inside:
        found.discard(os.path.relpath(path, root))
    missing = sorted(set(listed) - found)
    unlisted = sorted(found - set(listed))
    require(not missing, f"data_hash: {len(missing)} listed files are missing from the data {_first(missing)}")
    require(not unlisted, f"data_hash: {len(unlisted)} files of the data are not listed {_first(unlisted)}")
    names = sorted(listed)
    before = {n: _mark(os.path.join(root, n)) for n in names}
    with concurrent.futures.ProcessPoolExecutor(HASH_PROCESSES, mp_context=multiprocessing.get_context("spawn")) as pool:
        digests = list(pool.map(file_checksum, [os.path.join(root, n) for n in names], chunksize=16))
    bad = [n for n, x in zip(names, digests) if x != listed[n]]
    require(not bad, f"data_hash: {len(bad)} files of the data differ from their listed sums {_first(bad)}")
    moved = [n for n in names if _mark(os.path.join(root, n)) != before[n]]
    require(not moved, f"data_hash: {len(moved)} files of the data changed while they were hashed {_first(moved)}")
    written = _write_table(table, {n: (before[n], x) for n, x in zip(names, digests)})
    ctx.store.put("data_hash", summary={
        "unit": unit,
        "list_sha256": file_checksum(path),
        "data_sha256": list_digest(listed),
        "files": len(listed),
        "hashed": len(digests),
        "bad": len(bad),
        "missing": len(missing),
        "unlisted": len(unlisted),
        "list_inside": inside,
        "build_empty_at_start": build_empty,
        "digest_table_empty_at_start": table_empty,
        "digest_table_from_own_earlier_start": left_by_own_start,
        "table_written": written,
        "passed": True,
    })


def _passed(r, unit) -> bool:
    return (isinstance(r, dict) and r.get("unit") == unit and r.get("bad") == 0 and r.get("missing") == 0
            and r.get("unlisted") == 0 and r.get("hashed") == r.get("files") and r.get("passed") is True
            and r.get("build_empty_at_start") is True
            and (r.get("digest_table_empty_at_start") is True or r.get("digest_table_from_own_earlier_start") is True))


def record_read(ctx) -> None:
    name = own_name(_options(ctx))
    require(ctx.store.unit_done("data_hash", name), f"{ctx.stage}: the data_hash unit {name} of this folder is complete")
    _, r = ctx.store.get("data_hash", name, "data_hash")
    require(_passed(r, name), f"{ctx.stage}: the data_hash unit {name} found every listed file with its sum")


def merge(ctx) -> dict:
    names = ctx.store.plan("data_hash")["units"]
    require(len(names) > 0, "data_hash: at least one unit")
    results = {}
    for unit in names:
        require(ctx.store.unit_done("data_hash", unit), f"data_hash: the unit {unit} is complete")
        _, r = ctx.store.get("data_hash", unit, "data_hash")
        require(_passed(r, unit), f"data_hash: the unit {unit} found every listed file with its sum")
        results[unit] = {key: r[key] for key in ("list_sha256", "data_sha256", "files")}
    require(len({tuple(sorted(r.items())) for r in results.values()}) == 1, "data_hash: every unit hashed the same list")
    return {"units": results, **results[names[0]], "passed": True}
