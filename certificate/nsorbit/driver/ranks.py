



from __future__ import annotations

import multiprocessing as mp
import os
import queue
import traceback

from ..data import CheckFailed

WAIT = 5.0
LOOPBACK = {"NCCL_SOCKET_IFNAME": "lo", "GLOO_SOCKET_IFNAME": "lo", "NCCL_IB_DISABLE": "1", "NCCL_NET": "Socket"}


def _rank_main(fn, rank, world, rendezvous, backend, build_dir, args, results):
    os.environ.update(LOOPBACK, RANK=str(rank), WORLD_SIZE=str(world), LOCAL_RANK=str(rank))
    try:
        if build_dir is not None:
            from ..arith import build
            build.set_build_dir(build_dir)
        if backend is not None:
            import torch
            import torch.distributed as dist
            from ..data import require
            torch.cuda.set_device(rank)
            store = dist.FileStore(rendezvous, world)
            require(isinstance(store, dist.FileStore), "ranks: the processes meet through a file")
            dist.init_process_group(backend, store=store, rank=rank, world_size=world)
        try:
            results.put((rank, "value", fn(rank, world, rendezvous, *args)))
        finally:
            if backend is not None:
                dist.destroy_process_group()
        return
    except CheckFailed as failure:
        results.put((rank, "test", str(failure)))
    except BaseException:
        results.put((rank, "error", traceback.format_exc()[-4000:]))
    results.close()
    results.join_thread()
    os._exit(1)


def _build_dir():

    try:
        from ..arith import build
    except ImportError:
        return None
    return build.build_dir()


def run_ranks(fn, world: int, folder: str, *args, backend: str | None = "nccl") -> list:




    rendezvous = os.path.join(os.path.abspath(folder), "rendezvous")
    if os.path.exists(rendezvous):
        os.remove(rendezvous)
    ctx = mp.get_context("spawn")
    results = ctx.Queue()
    procs = [ctx.Process(target=_rank_main, args=(fn, r, world, rendezvous, backend, _build_dir(), args, results))
             for r in range(world)]
    for p in procs:
        p.start()
    out, failure, test = {}, None, None
    try:
        while len(out) < world and failure is None:
            try:
                rank, kind, value = results.get(timeout=WAIT)
            except queue.Empty:


                ended = [r for r, p in enumerate(procs) if r not in out and p.exitcode not in (None, 0)]
                if ended:
                    try:
                        rank, kind, value = results.get(timeout=WAIT)
                    except queue.Empty:
                        failure = f"rank {ended[0]} ended without a result (exit code {procs[ended[0]].exitcode})"
                        continue
                else:
                    continue
            if kind == "value":
                out[rank] = value
            else:
                failure, test = f"rank {rank} failed:\n{value}", value if kind == "test" else None
    finally:
        for p in procs:
            if failure is not None and p.is_alive():
                p.kill()
            p.join()
        if os.path.exists(rendezvous):
            os.remove(rendezvous)
    if test is not None:
        raise CheckFailed(test)
    if failure is not None:
        raise RuntimeError(failure)
    return [out[r] for r in range(world)]
