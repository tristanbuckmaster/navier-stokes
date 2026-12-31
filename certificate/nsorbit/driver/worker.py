






from __future__ import annotations

import json
import os
import sys

from .environment import COMPILER_PREFIXES, COUNT_ENV, FIXED_ENV, PRECISION_PREFIXES
from .stages import BY_NAME, target
from .store import Store

FAILED_TEST = 3
STARTS = "starts"
MACHINE_MESSAGES = (
    r"a worker process ended without returning its result$",
    r"^every worker process lives until the work is done",
    r"^a reader process of the port files ended abruptly",
    r"^host memory is mapped at the same address$",
    r"^kernel launch returned ",
    r"^accumulate$",
    r"^launch of the sampling kernel$",
    r"^card \d+: the rounding probe kernel did not run$",
    r"^arithmetic: card .+ corrects memory errors and has had no uncorrected error$",
    r"^the card allocator grows in place$",
    r"^the host buffer could not be page-locked$",
    r"^a part is missing$",
    r"^file transfer made progress$",
    r"^the file is complete$",
    r"^(tree|part \d+) of block \d+: its leaves are complete$",
    r"^parts of the blocks: part .+ is complete$",
    r"^tree of block \d+: its parts are complete$",
    r"^fronts of block .+: part .+ is complete$",
    r"^the leaves of a block are read from a unit whose arrays are kept$",
    r"^leaves of block \d+: every cell gives a leaf; reasons of the machine only: ",
    r" is listed and is on this machine$",
)
JUDGING_STAGES = ("final", "clauses", "side_conditions")
CARRIED = "starts_carried"
ARITHMETIC_KINDS = ("surplus", "check", "raised", "fault_word", "count", "vector_test")
FAULT_MESSAGES = (r"^the checksum of a complement differs$", r"^checksum of the words of a stored form$")
FAULT_KINDS = ("ranks", "checksum")


def starts_log(work: str, stage: str, unit: str | None) -> str:

    folder = os.path.join(os.path.abspath(work), STARTS)
    return os.path.join(folder, stage + ".merge.log") if unit is None else os.path.join(folder, stage, unit + ".log")


def add_start(work: str, stage: str, unit: str | None, **fields) -> None:

    import time
    path = starts_log(work, stage, unit)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    line = dict(fields, stage=stage, unit=unit, time=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    torn = False
    if os.path.exists(path) and os.path.getsize(path) > 0:
        with open(path, "rb") as f:
            f.seek(-1, os.SEEK_END)
            torn = f.read(1) != b"\n"
    with open(path, "a") as f:
        f.write(("\n" if torn else "") + json.dumps(line, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def starts_elsewhere(work: str, stage: str, unit: str) -> dict:

    folder = os.path.join(os.path.abspath(work), CARRIED)
    found = {}
    if os.path.isdir(folder):
        for source in sorted(os.listdir(folder)):
            path = os.path.join(folder, source, stage, unit + ".log")
            if os.path.isfile(path):
                found[source] = _lines_of(path, stage, unit)
    return found


def kind_of_stop(failure, phase: str) -> str:

    import re
    message = str(failure)
    if phase == "machine" or any(re.search(p, message) for p in MACHINE_MESSAGES):
        return "machine"
    if getattr(failure, "kind", None) in FAULT_KINDS or any(re.search(p, message) for p in FAULT_MESSAGES):
        return "fault"
    return "failed"


def _faults() -> tuple:

    loaded = sys.modules.get(__package__.rpartition(".")[0] + ".arith.residue_product")
    return (loaded.ArithmeticFault,) if loaded is not None else ()


def _lines_of(path: str, stage: str, unit: str | None) -> list:

    found = []
    with open(path, errors="replace") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                entry = None
            if not isinstance(entry, dict):
                kind = "failed" if '"failed"' in line else "machine"
                entry = {"stage": stage, "unit": unit, kind: "unreadable line: " + line.strip()[:200]}
            found.append(entry)
    return found


def starts(work: str, stage: str, unit: str | None) -> list:

    path = starts_log(work, stage, unit)
    if not os.path.exists(path):
        return []
    return _lines_of(path, stage, unit)


def _library_settings(stage) -> None:


    wanted = dict(FIXED_ENV, **(COUNT_ENV if stage.env == "count" else {}))
    differ = sorted(k for k, v in wanted.items() if os.environ.get(k) != v)
    if differ:
        raise RuntimeError("the worker was started without the driver's environment: " + ", ".join(differ))
    compiler = sorted(k for k in os.environ if k.startswith(COMPILER_PREFIXES))
    if compiler:
        raise RuntimeError("the environment sets options of the compiler, which would change the built libraries: "
                           + ", ".join(compiler))
    for k in [k for k in os.environ if k.startswith(PRECISION_PREFIXES)]:
        del os.environ[k]
    if stage.env == "count":
        os.environ["NVIDIA_TF32_OVERRIDE"] = "0"
    if stage.deterministic:
        os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"
    os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"


def _source_files_only() -> None:


    package = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    found = sorted(os.path.relpath(os.path.join(d, n), package) for d, subdirs, names in os.walk(package)
                   for n in subdirs + names if n == "__pycache__" or n.endswith((".pyc", ".pyo")))
    elsewhere = getattr(sys, "pycache_prefix", None)
    if not sys.dont_write_bytecode or elsewhere is not None or found:
        raise RuntimeError("the package runs from its source files only (python -B, or PYTHONDONTWRITEBYTECODE=1, "
                           "and no compiled files under the package); found: " + (", ".join(found[:5]) or "none")
                           + ("" if sys.dont_write_bytecode else "; this process may write compiled files")
                           + ("" if elsewhere is None else "; compiled files are kept in " + str(elsewhere)))


class Context:


    def __init__(self, data_root: str, work: str, stage: str, unit: str | None):
        from ..data import open_data
        self.data = open_data(data_root)
        self.params = self.data.params
        self.work = os.path.abspath(work)
        self.stage, self.unit = stage, unit
        self.store = Store(work, stage, unit)
        self.cards = [c for c in os.environ.get("CUDA_VISIBLE_DEVICES", "").split(",") if c]
        self.device = "cuda" if self.cards else "cpu"

    def unit_folder(self) -> str:

        return self.store.open_dir()


def _prepare_cards(stage) -> None:
    if stage.deterministic:
        import torch
        torch.use_deterministic_algorithms(True)
    if stage.cards == 0:
        return
    import torch
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    if stage.fma_products:
        from ..arith import fma_products
        fma_products.install()


def _memory_errors(cards: list[str]) -> list[tuple[str, str]]:




    if not cards:
        return []
    import subprocess
    import torch
    from ..data import require
    own = [str(torch.cuda.get_device_properties(i).uuid)[-36:] for i in range(len(cards))]
    q = subprocess.run(["nvidia-smi", "--query-gpu=index,uuid,ecc.mode.current,ecc.errors.uncorrected.volatile.total",
                        "--format=csv,noheader"], capture_output=True, text=True, check=True)
    state, uuid_of_index = {}, {}
    for line in q.stdout.strip().splitlines():
        index, uuid, mode, errors = (x.strip() for x in line.split(","))
        state[uuid[-36:]] = (mode, errors)
        uuid_of_index[index] = uuid[-36:]
    if os.environ.get("CUDA_MPS_PIPE_DIRECTORY"):
        print("cards: under the card-sharing service only membership among the node's cards is tested",
              file=sys.stderr, flush=True)
        require(all(u in state for u in own), "cards: every card of the unit is among the node's cards")
    else:
        visible = [x.strip() for x in os.environ.get("CUDA_VISIBLE_DEVICES", "").split(",") if x.strip()]
        named = [uuid_of_index.get(x, x[-36:] if len(x) >= 36 else None) for x in visible]
        require(len(named) >= len(own) and all(named[i] == own[i] for i in range(len(own))),
                "cards: visible card i is the node's card named by CUDA_VISIBLE_DEVICES[i]")
    return [state[u] for u in own]


def _card_state(cards: list[str], tests: bool) -> tuple:


    probes = []
    if tests:
        from ..arith import float_checks
        for i in range(len(cards)):
            probes.append(float_checks.card(i))
    return probes, _memory_errors(cards)


def _card_state_in_child(cards: list[str], tests: bool) -> tuple:
    if not cards:
        return [], []
    import multiprocessing
    with multiprocessing.get_context("spawn").Pool(1) as pool:
        probes, state = pool.apply(_card_state, (list(cards), tests))
    return list(probes), [tuple(x) for x in state]


def _probe_passed(result) -> bool:
    return isinstance(result, dict) and result.get("passed") is True and isinstance(result.get("checks"), int) \
        and not isinstance(result.get("checks"), bool) and result["checks"] > 0


def _arithmetic_of_this_machine(ctx, cards: bool = True) -> tuple:


    from ..arith import float_checks
    from ..data import require
    import numpy as np
    with np.errstate(all="ignore"):
        host = float_checks.host()
    probes, state = _card_state_in_child(ctx.cards if cards else [], True)
    require(all(mode == "Enabled" and errors == "0" for mode, errors in state),
            "cards: error-correcting memory enabled and no uncorrected error")
    passed = _probe_passed(host) and len(probes) == (len(ctx.cards) if cards else 0) and all(_probe_passed(p) for p in probes)
    require(passed, "the probes of the arithmetic returned their results: the host and every card of the process")
    return {"passed": passed, "host": host["checks"], "cards": [p["checks"] for p in probes]}, state


def _same_package(ctx, name: str, package: str) -> None:


    from .data_hash import own_name
    first = own_name(ctx.store.plan(name).get("options", {}))
    with open(os.path.join(ctx.store.unit_dir("data_hash", first), "read.json")) as f:
        recorded = json.load(f).get("package")
    if recorded != package:
        raise RuntimeError(f"stage {name}: this process runs the package {package[:12]}, and the data_hash unit {first} "
                           f"of this WORK ran the package {str(recorded)[:12]}: the package changed during the run")


def _require_cards(stage, mode: str, cards: list[str]) -> None:


    if stage.cards == 0:
        wanted, ok = "no card", not cards
    elif mode == "--merge" or stage.cards == 1:
        wanted, ok = "exactly one card", len(cards) == 1
    else:
        wanted, ok = "at least one card", len(cards) >= 1
    if not ok:
        raise RuntimeError(f"stage {stage.name}: a {'merge' if mode == '--merge' else 'unit'} runs with {wanted}, "
                           f"and this process sees {len(cards)}")


DIGEST_PROCESSES = 8


def _checksums_of_read_files(ctx) -> dict:




    import concurrent.futures
    import hashlib
    import multiprocessing
    from ..data import OPENED
    from .store import file_checksum
    table = os.path.join(ctx.store.work, "data_digests")
    os.makedirs(table, exist_ok=True)
    out, todo = {}, []
    for p in sorted(OPENED):
        full = os.path.join(ctx.data.root, p)
        stat = os.stat(full)
        mark = f"{stat.st_size} {stat.st_mtime_ns} {stat.st_ino}"
        entry = os.path.join(table, hashlib.sha256(p.encode()).hexdigest())
        try:
            with open(entry) as f:
                size_and_time, digest = f.read().rsplit(" ", 1)
            if size_and_time == mark:
                out[p] = digest
                continue
        except (FileNotFoundError, ValueError):
            pass
        todo.append((p, full, mark, entry))
    if todo:
        with concurrent.futures.ProcessPoolExecutor(min(DIGEST_PROCESSES, len(todo)),
                                                    mp_context=multiprocessing.get_context("spawn")) as pool:
            digests = pool.map(file_checksum, [full for _, full, _, _ in todo], chunksize=16)
            for (p, _, mark, entry), digest in zip(todo, digests):
                with open(f"{entry}.{os.getpid()}.t", "w") as f:
                    f.write(f"{mark} {digest}")
                os.replace(f"{entry}.{os.getpid()}.t", entry)
                out[p] = digest
    return out


def main(argv: list[str]) -> int:
    data_root, work, name, mode = argv[:4]
    stage = BY_NAME[name]
    _library_settings(stage)
    _source_files_only()
    from ..arith import build
    build.set_build_dir(os.path.join(os.path.abspath(work), "build"))
    if stage.monitor and mode != "--units":
        from ..arith import range_monitor_numpy
        range_monitor_numpy.install(stage.monitor)
    unit = argv[4] if mode == "--unit" else None
    ctx = Context(data_root, work, name, unit)
    from .code import stage_code
    code = ctx.store.bind_stage(name, stage_code(stage))
    from .store import package_checksum
    package = package_checksum()
    if mode == "--units":
        print(json.dumps(list(target(stage.units)(ctx))))
        return 0
    _require_cards(stage, mode, ctx.cards)
    from flint import ctx as flint_ctx
    from ..data import CheckFailed, require
    _prepare_cards(stage)
    if mode == "--unit" and name not in JUDGING_STAGES:
        lines = starts(ctx.store.work, name, unit)
        earlier = [x["failed"] for x in lines if "failed" in x]
        if earlier:
            os.makedirs(ctx.store.stage_dir(name), exist_ok=True)
            with open(os.path.join(ctx.store.stage_dir(name), "FAILED"), "a") as f:
                f.write(json.dumps({"unit": unit, "test": f"stage {name}: a test of the unit {unit} failed at an earlier "
                                                          f"start, and the unit is not started again: {earlier[0]}"}) + "\n")
            return FAILED_TEST
    if name != "data_hash":
        _same_package(ctx, name, package)
    phase = "machine"
    try:
        if mode == "--unit":
            arithmetic, before = _arithmetic_of_this_machine(ctx)
            if name != "data_hash":
                from .data_hash import record_read
                record_read(ctx)
            phase = "failed"
            flint_ctx.prec = 53
            target(stage.run)(ctx, unit)
            require(flint_ctx.prec == 53, f"stage {name}: the ball precision is restored after the unit")
            phase = "machine"
            require(_card_state_in_child(ctx.cards, False)[1] == before, "cards: no uncorrected memory error during the unit")
            phase = "failed"
            ctx.store.put("read", summary={"read": _checksums_of_read_files(ctx), "arithmetic": arithmetic["passed"],
                                            "probes": {k: arithmetic[k] for k in ("host", "cards")},
                                            "package": package, "code": code, "units_read": ctx.store.units_read(),
                                            "starts": starts(ctx.store.work, name, unit),
                                            "starts_elsewhere": starts_elsewhere(ctx.store.work, name, unit)})
            ctx.store.close_unit(name, unit)
        else:
            arithmetic, _ = _arithmetic_of_this_machine(ctx, cards=False)
            phase = "failed"
            for u in ctx.store.plan(name)["units"]:
                ctx.store.require_current(f"{name}/{u}", ctx.store.get(name, u, "read")[1]["units_read"])
            flint_ctx.prec = 53
            summary = target(stage.merge)(ctx) if stage.merge else {}
            require(flint_ctx.prec == 53, f"stage {name}: the ball precision is restored after the merge")
            with open(os.path.join(ctx.store.stage_dir(name), "read.json"), "w") as f:
                json.dump({"read": _checksums_of_read_files(ctx), "arithmetic": arithmetic["passed"],
                           "probes": {k: arithmetic[k] for k in ("host", "cards")}, "package": package, "code": code,
                           "units_read": ctx.store.units_read(), "starts": starts(ctx.store.work, name, None)},
                          f, indent=1, sort_keys=True)
            ctx.store.close_stage(name, summary)
    except (CheckFailed, *_faults()) as failure:
        os.makedirs(ctx.store.stage_dir(name), exist_ok=True)
        with open(os.path.join(ctx.store.stage_dir(name), "FAILED"), "a") as f:
            f.write(json.dumps({"unit": unit, "test": str(failure)}) + "\n")
        stop = {kind_of_stop(failure, phase): str(failure)}
        if getattr(failure, "kind", None) in ARITHMETIC_KINDS:
            stop["kind"] = failure.kind
        add_start(ctx.store.work, name, unit, **stop)
        return FAILED_TEST
    return 0


def _descendants() -> list[int]:

    children = {}
    for entry in os.listdir("/proc"):
        if entry.isdigit():
            try:
                with open(f"/proc/{entry}/stat") as f:
                    parent = int(f.read().rsplit(")", 1)[1].split()[1])
            except (OSError, IndexError, ValueError):
                continue
            children.setdefault(parent, []).append(int(entry))
    found, todo = [], [os.getpid()]
    while todo:
        for child in children.get(todo.pop(), []):
            found.append(child)
            todo.append(child)
    return found


def _end_descendants(grace: float = 1.0) -> None:


    import signal
    import threading
    import time
    pool = getattr(sys.modules.get(__package__.rpartition(".")[0] + ".orbit.tables"), "_process_pool", None)
    if pool is not None:
        stopping = threading.Thread(target=pool.terminate, daemon=True)
        stopping.start()
        stopping.join(5.0)
    started = _descendants()
    for pid in started:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    deadline = time.time() + grace
    while time.time() < deadline:
        while True:
            try:
                if os.waitpid(-1, os.WNOHANG)[0] == 0:
                    break
            except ChildProcessError:
                break
        if not _descendants():
            return
        time.sleep(0.1)
    for pid in _descendants():
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass


if __name__ == "__main__":


    try:
        exit_code = main(sys.argv[1:])
    except BaseException:
        import traceback
        traceback.print_exc()
        exit_code = 1
    sys.stdout.flush()
    sys.stderr.flush()
    _end_descendants()
    os._exit(exit_code if isinstance(exit_code, int) else 1)
