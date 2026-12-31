






from __future__ import annotations

import concurrent.futures
import hashlib
import json
import math
import os
import threading
from fractions import Fraction

import numpy as np

ARRAY_KINDS = "fciubU"
DONE = "DONE"
RELEASED = "RELEASED"
COMPLETE = "COMPLETE"
MERGED = "summary.json"
PLAN = "units.json"
CODE = "code.json"
DIGESTS = "digests"
AUDIT = "audit.json"
LISTING_THREADS = 8


def encode(x):

    if isinstance(x, bool) or x is None or isinstance(x, str):
        return x
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        return float(x).hex()
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    if hasattr(x, "mid") and hasattr(x, "rad"):
        mid, rad = _ball_ends(x)
        return {"mid": encode(mid), "rad": encode(rad)}
    raise TypeError(f"no exact json form for {type(x).__name__}")


def _ball_ends(b):

    m, r = b.mid().man_exp(), b.rad().man_exp()
    return _dyadic(*m), _dyadic(*r)


def _dyadic(man, exp):
    man, exp = int(man), int(exp)
    return Fraction(man * 2 ** exp) if exp >= 0 else Fraction(man, 2 ** -exp)


def as_double(s: str) -> float:

    return float.fromhex(s)


def as_rational(s) -> Fraction:

    if isinstance(s, int):
        return Fraction(s)
    return Fraction(float.fromhex(s)) if s.startswith(("0x", "-0x")) else Fraction(s)


def file_checksum(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def package_checksum() -> str:



    package = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    top, name = os.path.split(package)
    files = {}
    for d, subdirs, names in os.walk(package):
        subdirs[:] = sorted(x for x in subdirs if x != "__pycache__")
        for n in names:
            if not n.endswith(".pyc"):
                p = os.path.join(d, n)
                files[os.path.join(name, os.path.relpath(p, package))] = p
    if os.path.isfile(os.path.join(top, "README.md")):
        files["README.md"] = os.path.join(top, "README.md")
    lines = "".join(f"{file_checksum(p)}  {rel}\n" for rel, p in sorted(files.items()))
    return hashlib.sha256(lines.encode()).hexdigest()


class Store:


    def __init__(self, work: str, stage: str | None = None, unit: str | None = None):
        self.work = os.path.abspath(work)
        self.stage, self.unit = stage, unit
        self._checked: set[str] = set()
        self._listings: dict[tuple, str | None] = {}


    def bind_stage(self, stage: str, code: dict) -> str:


        d = self.stage_dir(stage)
        path = os.path.join(d, CODE)
        if not os.path.exists(path):
            os.makedirs(d, exist_ok=True)
            with open(path + f".{os.getpid()}.t", "w") as f:
                json.dump(code, f, indent=1)
            os.replace(path + f".{os.getpid()}.t", path)
        with open(path) as f:
            bound = json.load(f)["sha256"]
        if bound != code["sha256"]:
            raise RuntimeError(f"stage {stage} in {self.work} was begun by code {bound[:12]} and its code is now "
                               f"{code['sha256'][:12]}: redo the stage in a fresh folder, or run the code that began it")
        return bound


    def stage_dir(self, stage: str) -> str:
        return os.path.join(self.work, stage)

    def unit_dir(self, stage: str, unit: str) -> str:
        return os.path.join(self.work, stage, unit)

    def open_dir(self) -> str:


        d = self.stage_dir(self.stage) if self.unit is None else self.unit_dir(self.stage, self.unit) + ".tmp"
        os.makedirs(d, exist_ok=True)
        return d


    def put(self, name: str, arrays: dict | None = None, summary: dict | None = None) -> None:
        d = self.open_dir()
        if arrays is not None:
            for k, a in arrays.items():
                if not isinstance(a, np.ndarray) or a.dtype.kind not in ARRAY_KINDS or a.dtype.hasobject:
                    raise TypeError(f"{name}.{k}: numeric arrays only")
            np.savez(os.path.join(d, name + ".npz"), **arrays)
        if summary is not None:
            with open(os.path.join(d, name + ".json"), "w") as f:
                json.dump(encode(summary), f, indent=1, sort_keys=True)


    def digest(self, path: str) -> str:


        stat = os.stat(path)
        mark = f"{stat.st_size} {stat.st_mtime_ns} {stat.st_ino}"
        table = os.path.join(self.work, DIGESTS)
        entry = os.path.join(table, hashlib.sha256(os.path.abspath(path).encode()).hexdigest())
        try:
            with open(entry) as f:
                kept, digest = f.read().rsplit(" ", 1)
            if kept == mark:
                return digest
        except (FileNotFoundError, ValueError):
            pass
        digest = file_checksum(path)
        os.makedirs(table, exist_ok=True)
        temporary = f"{entry}.{os.getpid()}.{threading.get_ident()}.t"
        with open(temporary, "w") as f:
            f.write(f"{mark} {digest}")
        os.replace(temporary, entry)
        return digest

    def checked(self, stage: str, unit: str | None, name: str) -> str:


        p = self.path(stage, unit, name)
        if p in self._checked:
            return p
        listing = os.path.join(self.unit_dir(stage, unit), DONE) if unit is not None \
            else os.path.join(self.stage_dir(stage), COMPLETE)
        with open(listing) as f:
            listed = json.load(f)
        if name not in listed or self.digest(p) != listed[name]:
            where = f"{stage}/{unit}" if unit is not None else stage
            raise RuntimeError(f"{where}/{name} differs from the file that was written")
        self._checked.add(p)
        return p

    def get(self, stage: str, unit: str | None, name: str):


        base = self.path(stage, unit, name)
        for ext in (".npz", ".json"):
            if os.path.exists(base + ext):
                self.checked(stage, unit, name + ext)
        arrays = summary = None
        if os.path.exists(base + ".npz"):
            with np.load(base + ".npz", allow_pickle=False) as z:
                arrays = {k: z[k] for k in z.files}
        if os.path.exists(base + ".json"):
            with open(base + ".json") as f:
                summary = json.load(f)
        if arrays is None and summary is None:
            raise FileNotFoundError(f"{stage}/{unit}/{name}")
        return arrays, summary

    def path(self, stage: str, unit: str | None, name: str) -> str:


        key = (stage, unit)
        if key not in self._listings:
            listing = self._listing(stage, unit)
            self._listings[key] = file_checksum(listing) if os.path.exists(listing) else None
        return os.path.join(self.stage_dir(stage) if unit is None else self.unit_dir(stage, unit), name)

    def _listing(self, stage: str, unit: str | None) -> str:
        return os.path.join(self.unit_dir(stage, unit), DONE) if unit is not None \
            else os.path.join(self.stage_dir(stage), COMPLETE)

    def units_read(self) -> list:

        return [[s, u, d] for (s, u), d in sorted(self._listings.items(), key=lambda x: (x[0][0], x[0][1] or ""))]

    def require_current(self, where: str, units_read: list) -> None:

        for stage, unit, digest in units_read:
            listing = self._listing(stage, unit)
            now = file_checksum(listing) if os.path.exists(listing) else None
            if digest is None or now != digest:
                read = f"{stage}/{unit}" if unit is not None else f"the merge of {stage}"
                raise RuntimeError(f"{where} was computed from {read} before it was redone (or while it was not "
                                   f"complete); {where} must be redone")

    def summary(self, stage: str) -> dict:
        with open(self.checked(stage, None, MERGED)) as f:
            return json.load(f)


    def unit_done(self, stage: str, unit: str) -> bool:
        d = self.unit_dir(stage, unit)
        try:
            with open(os.path.join(d, DONE)) as f:
                listed = json.load(f)
        except (OSError, ValueError):
            return False
        released = released_mark(self.stage_dir(stage), COMPLETE) or released_mark(d, DONE)
        for name, digest in listed.items():
            p = os.path.join(d, name)
            if released and not name.endswith(".json"):
                continue
            if not os.path.isfile(p) or self.digest(p) != digest:
                return False
        return True

    def close_unit(self, stage: str, unit: str) -> None:

        tmp, final = self.unit_dir(stage, unit) + ".tmp", self.unit_dir(stage, unit)
        os.makedirs(tmp, exist_ok=True)
        if os.path.exists(final):
            _remove(final)
        os.replace(tmp, final)
        paths = [os.path.join(root, n) for root, _, files in os.walk(final) for n in sorted(files)]
        with concurrent.futures.ThreadPoolExecutor(LISTING_THREADS) as pool:
            listed = dict(zip((os.path.relpath(p, final) for p in paths), pool.map(self.digest, paths)))
        with open(os.path.join(final, DONE + ".t"), "w") as f:
            json.dump(listed, f, indent=1, sort_keys=True)
        os.replace(os.path.join(final, DONE + ".t"), os.path.join(final, DONE))

    def clear_unit(self, stage: str, unit: str) -> None:

        for d in (self.unit_dir(stage, unit) + ".tmp", self.unit_dir(stage, unit)):
            if os.path.exists(d):
                _remove(d)

    def planned_units(self, stage: str) -> list[str]:

        try:
            return list(self.plan(stage)["units"])
        except FileNotFoundError:
            return []

    def put_plan(self, stage: str, units: list[str], cards: list[str], options: dict | None = None,
                 may_grow: bool = False) -> None:


        d = self.stage_dir(stage)
        os.makedirs(d, exist_ok=True)
        kept = self.planned_units(stage)
        if kept and (not set(kept) <= set(units) if may_grow else kept != list(units)):
            raise RuntimeError(f"stage {stage} in {self.work} has a plan of {len(kept)} units and this start forms "
                               f"{len(units)} other units; a plan is never replaced by one with other units")
        temporary = os.path.join(d, f"{PLAN}.{os.getpid()}.t")
        with open(temporary, "w") as f:
            json.dump({"units": list(units), "cards": list(cards), "options": dict(options or {})}, f, indent=1)
        os.replace(temporary, os.path.join(d, PLAN))

    def plan(self, stage: str) -> dict:

        with open(os.path.join(self.stage_dir(stage), PLAN)) as f:
            return json.load(f)

    def stage_complete(self, stage: str) -> bool:
        return os.path.exists(os.path.join(self.stage_dir(stage), COMPLETE))

    def close_stage(self, stage: str, summary: dict) -> None:
        d = self.stage_dir(stage)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, MERGED + ".t"), "w") as f:
            json.dump(encode(summary), f, indent=1, sort_keys=True)
        os.replace(os.path.join(d, MERGED + ".t"), os.path.join(d, MERGED))
        listed = {n: file_checksum(os.path.join(d, n)) for n in sorted(os.listdir(d))
                  if os.path.isfile(os.path.join(d, n)) and n not in (COMPLETE, RELEASED, "FAILED")}
        with open(os.path.join(d, COMPLETE + ".t"), "w") as f:
            json.dump(listed, f, indent=1, sort_keys=True)
        os.replace(os.path.join(d, COMPLETE + ".t"), os.path.join(d, COMPLETE))

    def release(self, stage: str, units: list[str] | None = None, audit: str | None = None) -> None:


        if units is not None:
            if audit is not None and len(units) != 1:
                raise RuntimeError("a record of an audit releases one unit")
            for u in units:
                if os.path.isfile(os.path.join(self.unit_dir(stage, u), DONE)):
                    self._release_folder(self.unit_dir(stage, u), DONE, audit, (stage, u))
            return
        if audit is not None:
            raise RuntimeError("a record of an audit releases one unit, not a stage")
        self._release_folder(self.stage_dir(stage), COMPLETE)

    def _fresh(self, d: str, listing: str) -> int:

        with open(os.path.join(d, listing)) as f:
            listed = json.load(f)
        paths = [os.path.join(d, n) for n in sorted(listed)]
        missing = [p for p in paths if not os.path.isfile(p)]
        if missing:
            raise RuntimeError(f"release of {d}: {len(missing)} listed files are missing, first {missing[0]}")
        with concurrent.futures.ThreadPoolExecutor(LISTING_THREADS) as pool:
            digests = list(pool.map(file_checksum, paths))
        differ = [p for p, x in zip(paths, digests) if x != listed[os.path.relpath(p, d)]]
        if differ:
            raise RuntimeError(f"release of {d}: {len(differ)} files differ from their listed sums, first {differ[0]}")
        hashed = len(paths)
        if listing == COMPLETE:
            for u in sorted(os.listdir(d)):
                unit = os.path.join(d, u)
                if os.path.isdir(unit) and os.path.isfile(os.path.join(unit, DONE)) and not released_mark(unit, DONE):
                    hashed += self._fresh(unit, DONE)
        return hashed

    def _release_folder(self, d: str, listing: str, audit: str | None = None, where: tuple | None = None) -> None:
        if not released_mark(d, listing):
            self._mark_released(d, listing, audit, where)
        for root, _, files in os.walk(d):
            for n in files:
                if n.endswith(".json") or n in (DONE, COMPLETE, RELEASED) or n == "FAILED" or n.startswith("FAILED."):
                    continue
                os.remove(os.path.join(root, n))

    def _mark_released(self, d: str, listing: str, audit: str | None, where: tuple | None) -> None:
        done = file_checksum(os.path.join(d, listing))
        if audit is None:
            mark = {"listing": done, "fresh": True, "files_hashed": self._fresh(d, listing)}
        else:
            with open(audit) as f:
                record = json.load(f)
            with open(os.path.join(d, listing)) as f:
                listed = json.load(f)
            if not (isinstance(record, dict) and record.get("verdict") == "PASS" and where is not None
                    and record.get("stage") == where[0] and record.get("unit") == where[1]
                    and record.get("done_sha256") == done and type(record.get("untested")) is int
                    and record["untested"] == 0 and type(record.get("files_hashed")) is int
                    and record["files_hashed"] == len(listed)):
                raise RuntimeError(f"release of {d}: the record of the audit does not cover this listing whole")
            with open(audit, "rb") as f:
                kept = f.read()
            with open(os.path.join(d, AUDIT + ".t"), "wb") as f:
                f.write(kept)
            os.replace(os.path.join(d, AUDIT + ".t"), os.path.join(d, AUDIT))
            mark = {"listing": done, "fresh": file_checksum(os.path.join(d, AUDIT)), "files_hashed": len(listed)}
        with open(os.path.join(d, RELEASED + ".t"), "w") as f:
            json.dump(mark, f, indent=1, sort_keys=True)
        os.replace(os.path.join(d, RELEASED + ".t"), os.path.join(d, RELEASED))


def released_mark(d: str, listing: str) -> bool:

    try:
        with open(os.path.join(d, RELEASED)) as f:
            mark = json.load(f)
        with open(os.path.join(d, listing)) as f:
            listed = json.load(f)
        if not (isinstance(mark, dict) and mark.get("listing") == file_checksum(os.path.join(d, listing))
                and type(mark.get("files_hashed")) is int):
            return False
        if listing == DONE and mark["files_hashed"] != len(listed) or mark["files_hashed"] < len(listed):
            return False
        fresh = mark.get("fresh")
        return fresh is True or (listing == DONE and isinstance(fresh, str) and os.path.isfile(os.path.join(d, AUDIT))
                                 and file_checksum(os.path.join(d, AUDIT)) == fresh)
    except (OSError, ValueError):
        return False


def _remove(path: str) -> None:
    for root, dirs, files in os.walk(path, topdown=False):
        for n in files:
            os.remove(os.path.join(root, n))
        for n in dirs:
            os.rmdir(os.path.join(root, n))
    os.rmdir(path)


def typed(x):

    if isinstance(x, dict):
        if all(isinstance(k, str) for k in x):
            return {k: typed(v) for k, v in x.items()}
        return {"~map": [[typed(k), typed(v)] for k, v in x.items()]}
    if isinstance(x, tuple):
        return {"~tuple": [typed(v) for v in x]}
    if isinstance(x, list):
        return [typed(v) for v in x]
    if isinstance(x, np.ndarray):
        return typed(x.tolist())
    if isinstance(x, np.generic):
        return typed(x.item())
    if isinstance(x, Fraction):
        return {"~rational": str(x)}
    if isinstance(x, float):
        if not math.isfinite(x):
            raise ValueError("summaries hold finite numbers only")
        return {"~double": x.hex()}
    return x


def untyped(x):

    if isinstance(x, list):
        return [untyped(v) for v in x]
    if isinstance(x, dict):
        if len(x) == 1:
            (k, v), = x.items()
            if k == "~map":
                return {untyped(a): untyped(b) for a, b in v}
            if k == "~tuple":
                return tuple(untyped(y) for y in v)
            if k == "~rational":
                return Fraction(v)
            if k == "~double":
                return float.fromhex(v)
        return {k: untyped(v) for k, v in x.items()}
    return x
