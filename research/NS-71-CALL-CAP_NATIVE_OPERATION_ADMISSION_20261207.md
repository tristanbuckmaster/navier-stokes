# NS-71-CALL-CAP — bounded native operations in the Python/Zig bridge

Task: `NS-71-CALL-CAP`  
Base: `f128d8407a3d1e8c50bce808c36c330136983fb9`  
Branch: `research/NS-71-CALL-CAP-kernel-20261207`  
Scope: one-process loader resource accounting and concurrency correctness.

## Problem and reproduced behavior

The Python loader's leases retain a library while a task references it, but
previously did not limit concurrent execution. The manager's lock was released
before calling `KernelHandle.run`. Python's `ctypes.CDLL` and `CFUNCTYPE`
interfaces release the GIL around foreign calls, so the GIL is not a native
execution budget. See the [Python ctypes reference](https://docs.python.org/3/library/ctypes.html#ctypes.CDLL)
and [function prototype reference](https://docs.python.org/3/library/ctypes.html#ctypes.CFUNCTYPE).

A bounded two-thread test at the base revision used blocking ABI callbacks and
observed both callers inside the callback concurrently:

```text
baseline_two_calls_overlap: true
peak_native_callbacks: 2
```

This demonstrated a missing invocation cap. It did not measure sustained CPU
utilization or a Navier–Stokes numerical bottleneck.

## Change and invariant

Each `KernelManager` now owns one nonblocking native-operation gate. Every handle
created by that manager shares the same gate, including retained generations.
The following operations require exclusive ownership:

1. `KernelHandle.run`, before host buffer validation, copying or allocation and
   until native return/output validation completes.
2. `KernelManager.swap`, before candidate verification/loading and until the
   verified candidate is published. This covers possible library constructors,
   the ABI entrypoint and native self-test.

If the slot is already owned, the operation raises `KernelBusyError`, a subclass
of `KernelError`, immediately. A caller may schedule a later retry; the loader
does not busy-wait or create an unbounded waiter queue. Merely retaining a lease
does not occupy the execution slot. An idle leased old generation can therefore
remain available across a swap, while its later `run` still shares the new
generation's execution cap.

For one manager let `A(t)` count admitted `run` or `swap` operations that have not
left their guarded section. The maintained invariant is

\[
0 \leq A(t) \leq 1.
\]

The underlying mutex provides atomic acquisition. A losing acquisition throws
before entering the guarded section. A successful acquisition has exactly one
`finally` release, including input errors, allocation/copy failures, native error
statuses and failed candidate initialization. No native callback is executed
while the manager's lifecycle lock is held. Reentrant `run`/`swap` calls fail
immediately instead of waiting on the slot owned by their caller. This argument
assumes clients use the public `run`/`swap` methods, rather than directly invoking
the low-level ABI pointers or private loader helpers.

## Validation

```sh
PYTHONPATH=research OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest \
  research.test_moana_kernel_loader \
  research.test_moana_kernel_loader_boundaries \
  research.test_moana_kernel_loader_concurrency -v
git diff --check
```

At this revision the targeted suite passes **29 tests**, including seven new
concurrency regressions. The simultaneous eight-caller fixture admits exactly
one callback and rejects the other seven before native entry. The suite also
covers retained-old/current-generation overlap, initialization/run overlap,
competing swaps, pre-copy rejection, native/host errors, reentrant callbacks,
previous-generation preservation and final lease-count cleanup. Threaded tests
use events and bounded waits, rather than assuming a sleep establishes overlap.

Validation ran in the local development environment. These are software
regressions with `ctypes` ABI callback fixtures; they are not a Zig compilation,
hardware benchmark, native numerical equivalence certificate or fleet run.

## Limits and next obligation

The gate limits invocation concurrency per manager. It cannot constrain threads
or allocations created by a native plugin, other manager instances/processes,
or arbitrary calls to exposed ABI pointers. OS-enforced CPU/memory budgets and
the authenticated Moana scheduler remain separate requirements. The native ABI,
buffer-size policy and trusted manifest-verifier interface are unchanged. The
change supplies neither worker identity/route authentication nor a dispatch
permission.

There is no claimed speedup, proof improvement or Navier–Stokes blowup evidence.
The local environment had no Zig compiler. No Python proof checker was ported,
no native build was scheduled on X48, no assembly was introduced and no X24
workload was dispatched. A future numerical port still needs a measured hot
path, preserved numerical/error contract, pinned toolchain and independently
reproduced reference-equivalence benchmark on an admitted worker.
