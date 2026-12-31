







from __future__ import annotations

import json
import os
import subprocess
import sys
import time

from .stages import BY_NAME, STAGES, readers
from .code import stage_code
from .store import Store
from .environment import COUNT_ENV, FIXED_ENV, LOOPBACK_ENV, PRECISION_PREFIXES
from .worker import FAILED_TEST, add_start

WORKER = __package__ + ".worker"
DATA_HASH = "data_hash"
UNIT_OF_DATA_HASH = ("arithmetic", "leaves")



class Failure(Exception):
    pass


def _drop(path: str) -> None:
    import shutil
    shutil.rmtree(path)


class _WorkerFiles:

    def __init__(self, log: str):
        self.out_path = os.path.splitext(log)[0] + ".out"
        self.err = open(log, "a")
        self.out = open(self.out_path, "w")

    def close(self) -> None:
        self.err.close()
        self.out.close()


class Driver:
    def __init__(self, data: str, work: str, cards: list[str], cpus: int, leaf_workers: int | None = None,
                 geometries_sample: bool = False, selftest_full: bool = False, data_hash_name: str | None = None,
                 data_list: str | None = None):
        self.data, self.work = os.path.abspath(data), os.path.abspath(work)
        self.cards, self.cpus = cards, cpus

        self.options = {"cpus": cpus, **({"leaf_workers": leaf_workers} if leaf_workers else {}),
                        **({"geometries_sample": True} if geometries_sample else {}),
                        **({"selftest_full": True} if selftest_full else {}),
                        **({"data_hash_name": data_hash_name} if data_hash_name else {}),
                        **({"data_list": os.path.abspath(data_list)} if data_list else {})}
        self.store = Store(self.work)
        os.makedirs(os.path.join(self.work, "messages"), exist_ok=True)


    def _env(self, stage, cards: list[str]) -> dict:
        env = {k: v for k, v in os.environ.items() if not k.startswith(PRECISION_PREFIXES)}
        env.update(FIXED_ENV, CUDA_VISIBLE_DEVICES=",".join(cards),


                   TRITON_CACHE_DIR=os.path.join(self.work, "build", "triton"),
                   CUDA_CACHE_PATH=os.path.join(self.work, "build", "cuda_cache"))
        if stage.env == "count":
            env.update(COUNT_ENV)
        if stage.deterministic:
            env["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"
        if stage.cards == "all":
            env.update(LOOPBACK_ENV)
        return env

    def _start(self, stage, mode: list[str], cards: list[str], log: str):
        cmd = [sys.executable, "-m", WORKER, self.data, self.work, stage.name] + mode
        os.makedirs(os.path.dirname(log), exist_ok=True)
        files = _WorkerFiles(log)
        return subprocess.Popen(cmd, stdout=files.out, stderr=files.err, text=True, env=self._env(stage, cards)), files

    def _finish(self, stage, proc, files) -> None:
        proc.wait()
        files.close()
        with open(files.out_path, errors="replace") as f:
            sys.stdout.write(f.read())
        sys.stdout.flush()
        if proc.returncode == FAILED_TEST:
            with open(os.path.join(self.store.stage_dir(stage.name), "FAILED")) as f:
                raise Failure(json.loads(f.read().splitlines()[-1])["test"])
        if proc.returncode != 0:
            raise RuntimeError(f"stage {stage.name} stopped (exit {proc.returncode}); see messages/{stage.name}")

    def units(self, stage) -> list[str]:
        cmd = [sys.executable, "-m", WORKER, self.data, self.work, stage.name, "--units"]
        r = subprocess.run(cmd, capture_output=True, text=True, env=self._env(stage, self.cards))
        if r.returncode != 0:
            raise RuntimeError(f"units of stage {stage.name}: {r.stderr[-2000:]}")
        return json.loads(r.stdout)


    def _closing(self, stage: str, unit: str) -> bool:

        final = self.store.unit_dir(stage, unit)
        return os.path.isdir(final) and not os.path.exists(final + ".tmp")

    def _log_closing(self, stage: str, unit: str, cards: list[str]) -> None:

        q = subprocess.run(["nvidia-smi", "--query-gpu=index,memory.used", "--format=csv,noheader", "-i", ",".join(cards)],
                           capture_output=True, text=True)
        used = "; cards in use: " + " | ".join(q.stdout.strip().splitlines()) if q.returncode == 0 else ""
        print(f"{stage}: {unit} is closing (listing its files); its cards take the next unit{used}", flush=True)

    def run_units(self, stage, pending: list[str]) -> None:
        outdir = os.path.join(self.work, "messages", stage.name)
        os.makedirs(outdir, exist_ok=True)
        if stage.cards == "all":
            slots = [self.cards]
        elif stage.cards == 1:
            shared = [[c] for _ in range(stage.per_card) for c in self.cards]
            slots = shared[:max(len(self.cards), self.cpus)]
        else:
            slots = [[] for _ in range(self.cpus)]
        if not slots:
            raise RuntimeError(f"stage {stage.name} needs cards")
        free, running, queue = list(range(len(slots))), {}, list(pending)
        try:
            while queue or running:
                while queue and free:
                    unit, slot = queue.pop(0), free.pop(0)
                    add_start(self.work, stage.name, unit)
                    self.store.clear_unit(stage.name, unit)
                    running[unit] = (slot, *self._start(stage, ["--unit", unit], slots[slot],
                                                        os.path.join(outdir, unit + ".txt")))
                for unit, (slot, proc, err) in list(running.items()):
                    if proc.poll() is not None:
                        del running[unit]
                        if slot is not None:
                            free.append(slot)
                        self._finish(stage, proc, err)
                    elif slot is not None and self._closing(stage.name, unit):



                        running[unit] = (None, proc, err)
                        free.append(slot)
                        if slots[slot]:
                            self._log_closing(stage.name, unit, slots[slot])
                time.sleep(0.5)
        finally:
            for _, proc, err in running.values():
                proc.kill()
                proc.wait()
                err.close()

    def _prepare(self, stage) -> list[str]:

        self.store.bind_stage(stage.name, stage_code(stage))
        grows = stage.name == DATA_HASH
        self.store.put_plan(stage.name, self.store.planned_units(stage.name), self.cards, self.options, grows)
        names = self.units(stage)
        if not names and not stage.may_have_no_units:
            raise RuntimeError(f"stage {stage.name}: the stage has no units")
        self.store.put_plan(stage.name, names, self.cards, self.options, grows)
        for u in names:
            partial = self.store.unit_dir(stage.name, u) + ".tmp"
            if os.path.exists(partial):
                self.store.clear_unit(stage.name, u) if not self.store.unit_done(stage.name, u) else _drop(partial)
        return names

    def _keep_failed(self, name: str) -> None:

        d = self.store.stage_dir(name)
        failed = os.path.join(d, "FAILED")
        if os.path.exists(failed):
            kept = [int(n[7:]) for n in os.listdir(d) if n.startswith("FAILED.") and n[7:].isdigit()]
            os.rename(failed, os.path.join(d, f"FAILED.{max(kept, default=0) + 1}"))

    def _data_hash_done(self, stage: str) -> None:

        name = self.options.get("data_hash_name")
        if name is None:
            raise RuntimeError(f"stage {stage}: a run names the data_hash unit of its folder (--data-hash-name)")
        if stage != DATA_HASH and not self.store.unit_done(DATA_HASH, name):
            raise RuntimeError(f"stage {stage} needs the data_hash unit {name} of this folder (run --stage {DATA_HASH})")

    def run_streaming(self, unit_range: tuple[int, int] | None = None, release: bool = False) -> None:




        from ..data import open_data, require
        leaves, parts, trees = BY_NAME["leaves"], BY_NAME["tree_parts"], BY_NAME["trees"]
        self._data_hash_done(leaves.name)
        for r in leaves.reads:
            if r != DATA_HASH and not self.store.stage_complete(r):
                raise RuntimeError(f"streaming: stage {leaves.name} needs stage {r}")
        for stage in (leaves, parts, trees):
            self._keep_failed(stage.name)
        leaf_units, part_units, tree_units = self._prepare(leaves), self._prepare(parts), self._prepare(trees)
        ranges = list(open_data(self.data).leaf_ranges())
        require(len(ranges) == len(leaf_units), "streaming: one leaves unit per leaf range")
        chosen = range(len(leaf_units)) if unit_range is None else range(*unit_range)
        for i in chosen:
            unit = leaf_units[i]
            if not self.store.unit_done("leaves", unit):
                self.run_units(leaves, [unit])
            require(self.store.unit_done("leaves", unit), f"streaming: leaves unit {unit} is complete")
            own_parts, own_trees = [], []
            for l in range(ranges[i]["first"], ranges[i]["last"] + 1):
                holders = [k for k, r in enumerate(ranges) if r["first"] <= l <= r["last"]]
                (own_parts.append(f"l{l:02d}_p{holders.index(i)}") if len(holders) > 1 else own_trees.append(f"l{l:02d}"))
            for stage, wanted, listed in ((parts, own_parts, part_units), (trees, own_trees, tree_units)):
                require(set(wanted) <= set(listed), f"streaming: the {stage.name} units of {unit} are listed")
                self.run_units(stage, [u for u in wanted if not self.store.unit_done(stage.name, u)])
                require(all(self.store.unit_done(stage.name, u) for u in wanted),
                        f"streaming: the {stage.name} units of {unit} are complete")
            if release:
                self.store.release("leaves", [unit])
                print(f"streaming: {unit} done with its {len(own_parts)} parts and {len(own_trees)} trees; leaf arrays released",
                      flush=True)
            else:
                print(f"streaming: {unit} done with its {len(own_parts)} parts and {len(own_trees)} trees", flush=True)

    def run_stage(self, stage, unit_range: tuple[int, int] | None = None, merge: bool = True) -> bool:


        self._data_hash_done(stage.name)
        for r in stage.reads:
            own_unit = r == DATA_HASH and stage.name in UNIT_OF_DATA_HASH
            if not own_unit and unit_range is None and not self.store.stage_complete(r):
                raise RuntimeError(f"stage {stage.name} needs stage {r}")
        if stage.name == DATA_HASH and unit_range is not None:
            raise RuntimeError(f"stage {DATA_HASH}: a start runs its own unit; no --units")
        if stage.name == DATA_HASH and not merge and self.store.unit_done(DATA_HASH, self.options["data_hash_name"]):
            self.store.bind_stage(stage.name, stage_code(stage))
            return False
        self._keep_failed(stage.name)
        names = self._prepare(stage)
        chosen = names if unit_range is None else names[unit_range[0]:unit_range[1]]
        if stage.name == DATA_HASH:
            chosen = [self.options["data_hash_name"]]
        self.run_units(stage, [u for u in chosen if not self.store.unit_done(stage.name, u)])
        if (unit_range is not None and len(chosen) < len(names)) or not merge:
            return False
        if not all(self.store.unit_done(stage.name, u) for u in names):
            raise RuntimeError(f"stage {stage.name}: a unit is not complete")
        add_start(self.work, stage.name, None)
        proc, err = self._start(stage, ["--merge"], self.cards[:1] if stage.cards else [],
                                os.path.join(self.work, "messages", stage.name + ".merge.txt"))
        self._finish(stage, proc, err)
        self.release_done()
        return True

    def release_done(self) -> None:
        if os.environ.get("NSORBIT_KEEP_ARRAYS") == "1":
            return
        for s in STAGES:
            d = self.store.stage_dir(s.name)
            if (self.store.stage_complete(s.name) and not os.path.exists(os.path.join(d, "RELEASED"))
                    and readers(s.name) and all(self.store.stage_complete(r) for r in readers(s.name))):
                self.store.release(s.name)


    def run(self, only: str | None = None, unit_range: tuple[int, int] | None = None) -> int:
        try:
            for stage in ([BY_NAME[only]] if only else STAGES):
                if not self.store.stage_complete(stage.name):
                    if not self.run_stage(stage, unit_range, merge=not (only == DATA_HASH)):
                        return 0
        except Failure as failure:
            self._print_data_digest()
            print(f"FAIL: {failure}")
            return 1
        if only is None:
            self._print_data_digest()
            print("PASS")
        return 0

    def _print_data_digest(self) -> None:

        if self.store.stage_complete("final"):
            final = self.store.summary("final")
            if "data_sha256" in final:
                print(f"data read, sha256: {final['data_sha256']} ({final['data_files']} files)")
