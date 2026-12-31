











from __future__ import annotations

import argparse
import os
import sys

from .driver.run import Driver
from .driver.stages import BY_NAME


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="nsorbit")
    sub = p.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("data")
    r.add_argument("work")
    r.add_argument("--cards", default="0,1,2,3,4,5,6,7")
    r.add_argument("--cpus", type=int, default=os.cpu_count())
    r.add_argument("--stage", choices=sorted(BY_NAME))
    r.add_argument("--units")
    r.add_argument("--leaf-workers", type=int, default=None,
                   help="leaf workers per card in the leaves stage (default 2); the pool is capped at --cpus")
    r.add_argument("--stream-leaves", action="store_true",
                   help="run the leaves unit by unit, each followed at once by its tree parts and the trees it alone forms"
                        " (--units A:B selects leaves units); merges and tops then run as usual. It clears half-made units of these"
                        " three stages at start: no other driver may run them in the same WORK at the same time")
    r.add_argument("--release-leaves", action="store_true",
                   help="with --stream-leaves: release each leaves unit's arrays once its parts and trees are complete")
    r.add_argument("--selftest-full", action="store_true",
                   help="the self-test stage also plants its whole-stage faults (default: without them)")
    r.add_argument("--data-hash-name", default=None,
                   help="the name (letters and digits) of this folder's unit of the stage data_hash; every run gives it")
    r.add_argument("--data-list", default=None,
                   help="the list of the data's files with their sums (default: SHA256SUMS inside the data folder)")
    r.add_argument("--geometries-sample", action="store_true",
                   help="test a sample of the local geometries (modes 0, 1, J and one negative mode per box) instead of all")
    u = sub.add_parser("units")
    u.add_argument("data")
    u.add_argument("work")
    u.add_argument("stage", choices=sorted(BY_NAME))
    u.add_argument("--cards", default="0,1,2,3,4,5,6,7")
    rl = sub.add_parser("release")
    rl.add_argument("work")
    rl.add_argument("stage", choices=sorted(BY_NAME))
    rl.add_argument("--names", default=None, help="comma-separated unit names (default: the whole stage)")
    rl.add_argument("--audit", default=None,
                    help="with one name: the record of an audit that hashed every listed file of the unit; it is kept in"
                         " the unit as audit.json in place of hashing the files again")
    a = p.parse_args(argv)
    if a.command == "release":
        from .driver.store import Store
        Store(a.work).release(a.stage, a.names.split(",") if a.names else None, a.audit)
        return 0
    name = getattr(a, "data_hash_name", None)
    if name is not None and not (name.isascii() and name.isalnum()):
        p.error("--data-hash-name takes letters and digits only")
    cards = [c for c in getattr(a, "cards", "").split(",") if c]
    if getattr(a, "leaf_workers", None) is not None and a.leaf_workers < 1:
        p.error("--leaf-workers needs a number of at least 1")
    driver = Driver(a.data, a.work, cards, getattr(a, "cpus", 1) or 1, getattr(a, "leaf_workers", None),
                    getattr(a, "geometries_sample", False), getattr(a, "selftest_full", False), name,
                    getattr(a, "data_list", None))
    if a.command == "units":
        for i, name in enumerate(driver.units(BY_NAME[a.stage])):
            print(i, name)
        return 0
    span = None
    if a.units:
        if not a.stage and not a.stream_leaves:
            p.error("--units needs --stage")
        lo, hi = a.units.split(":")
        span = (int(lo), int(hi))
    if a.stream_leaves:
        if a.stage:
            p.error("--stream-leaves runs the stages leaves, tree_parts and trees itself; no --stage")
        driver.run_streaming(span, release=a.release_leaves)
        return 0
    if a.release_leaves:
        p.error("--release-leaves goes with --stream-leaves")
    return driver.run(a.stage, span)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
