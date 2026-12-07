# NS-71-ROLLBACK: retain and fence one native-kernel fallback

Date: 2026-12-07 UTC. Base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33`.
Task coordinated with the master chat. Software lifecycle improvement only;
no mathematical theorem, performance speedup, worker admission, or blow-up
claim is made.

## Observed gap and change

`research/moana_kernel_loader.py` already verifies a candidate through the
host-supplied manifest verifier, checks ABI v1, and runs its self-test before
publication. It also retains old handles while their leases remain open. But
after a successful unleased swap, there was no retained fallback handle or
rollback operation. A candidate can pass its self-test and subsequently return
an error on a real research input. Reopening the old pathname would reenter
the verifier and dynamic loader and need not recover the originally loaded
artifact.

The manager now retains **one previous verified handle** after every successful
swap. `rollback(expected_epoch=...)` restores that exact object without loading
code, invoking a verifier, or repeating the self-test. The operation increments
a monotonic activation epoch and consumes the fallback slot. The rejected
generation does not become a second fallback: repeated rollback cannot bounce
between two generations. A later successful ordinary swap starts a new window.

`close_rollback_window(expected_epoch=...)` discards that fallback reference
after the caller's validation period. It does not invalidate existing leases
or explicitly unload native code. A subsequent successful swap also replaces
the fallback reference, so history is bounded independently of leases.

## State invariants

All activation and fallback changes occur under the existing nonblocking native
call gate and the manager state lock, in that order.

1. The activation epoch starts at zero and increments exactly once for a
   successful swap or rollback. Candidate, authorization, ABI, self-test,
   invalid-token, stale-token, unavailable-fallback, and busy failures leave
   the active handle, epoch, and fallback unchanged.
2. Only a strict positive integer equal to the current epoch can authorize
   rollback or closing the rollback window. Plugin names are not fences:
   distinct artifacts may report identical names.
3. Every ordinary candidate still follows the existing manifest/ABI/self-test
   checks. The fallback can only be a handle formerly published by those checks.
4. All generations share one native call gate. Rollback cannot overlap an
   executing native call or candidate initialization. Contention raises
   `KernelBusyError` immediately and preserves the fallback.
5. An existing lease continues to reference its original handle. Restoring an
   older handle removes it from the retired list and marks it active. A leased
   displaced handle remains retired until its last lease drains. No lease is
   redirected and no forced native unload occurs.
6. The manager holds at most one non-current fallback reference in addition to
   handles needed by outstanding leases. This is a Python-reference bound,
   not a bound on all memory held by the platform dynamic linker or plugin code.

These invariants apply to calls made through the manager's public API. Direct
mutation of its internals, arbitrary native memory writes, and foreign runtime
operations remain outside this Python lifecycle contract.

## Use

```python
manager.swap(reviewed_candidate_path)

# Capture before the task, so an intervening activation makes recovery stale.
task_epoch = manager.activation_epoch
try:
    result = manager.run(payload)
    independently_check(result)
except ResearchValidationFailure:
    manager.rollback(expected_epoch=task_epoch)
else:
    manager.close_rollback_window(expected_epoch=task_epoch)
```

The application decides which native errors or validation failures warrant
rollback. Catching every exception and silently accepting a fallback result
would hide provenance changes. Record the activation epoch and the externally
authenticated artifact/source hashes in the task receipt, and rerun the task
explicitly when appropriate. A stale token means another activation occurred;
the caller must reconcile current task ownership rather than retry with a newly
read epoch automatically. No fallback exists for the first loaded generation.

## Validation

From the repository root:

```sh
PYTHONPATH=research python3 -B -m unittest \
  research.test_moana_kernel_loader \
  research.test_moana_kernel_loader_boundaries \
  research.test_moana_kernel_loader_concurrency \
  research.test_moana_kernel_loader_rollback -v
PYTHONPATH=research python3 -OO -B -m unittest \
  research.test_moana_kernel_loader_rollback -v
git diff --check
```

The normal suite passes 43 tests, including 14 new rollback tests. The 14 new
tests also pass with Python `-OO`. The new native regression compiles two tiny
Linux shared libraries with the same reported name. The first succeeds; the
second passes self-test but returns `-17` on a real call. After unlinking the
first library's pathname, rollback restores its binary input/output behavior,
including embedded NUL bytes, without another loader or verifier invocation.
This test runs with Linux plus `cc` and explicitly skips otherwise. Its local
hash allowlist is fixture authorization, not a production signature verifier.

Other tests cover preserved live leases in both generations, bounded fallback
retention, single-use rollback, strict/stale epochs, failed candidates, a blocked
native call, and two competing rollback requests. The latter allow exactly one
activation. Native ABI layout is unchanged; the C regression exercises the same
C-compatible layout used by the existing Zig identity module. This is not an
ARM execution or Zig compiler validation claim.

## Limits and next work

Rollback restores a loaded module **and its current internal state**, not an
earlier data snapshot. ABI v1 has no data migration, checkpoint/restore, native
cancellation, or process-crash recovery. It does not reauthenticate publisher
trust, consult revocations, repair an already corrupted process, enforce CPU
quotas, or authorize X24 execution. The host remains responsible for current
trust, immutable artifacts, task provenance, resource admission, and any worker
lease. In-process native code is trusted code; Python's `ctypes` documentation
explains that it can bypass Python memory safety [1].

No profiled research hot loop was changed. Porting this short synchronization
operation to Zig would not address the remaining numerical workloads. A next
runtime step is a separately reviewed artifact-loading interface that pins the
actual loaded bytes to an authenticated digest, followed by explicit native
task provenance. The current boolean verifier/path API does not by itself
establish that invariant.

## P versus NP transfer checkpoint

Bounded connected GitHub repository searches on 2026-12-07 for
`user:MatthewUtzig pnp`, `user:MatthewUtzig complexity`, and
`user:MatthewUtzig sat` returned no matching repository. Existing Navier–Stokes
notes already contain independent finite-inventory and signed-source certificate
checks; no new result from a separate parallel P versus NP project was located
or imported in this task. These bounded negative results are not an inventory
of every user project.

The usable connection remains the separation of **candidate discovery** from
**independent witness verification**. Cook's official formulation distinguishes
a polynomial-time checking relation from finding an appropriately bounded
witness [2]. Applying that discipline here means keeping candidate search and
the certificate checker independently reviewable and recording the exact
verifier generation used. This rollback improvement allows recovery of that
previous verifier generation after a failed candidate, but it does not prove
either P=NP or a continuum Navier–Stokes implication. Finite source envelopes,
tail bounds, and same-trajectory PDE estimates still require their own proofs.

## Sources

1. Python documentation, `ctypes`, retrieved 2026-12-07:
   <https://docs.python.org/3/library/ctypes.html>.
2. Stephen Cook, *The P versus NP Problem*, official Clay problem description,
   p. 2, checking-relation formulation:
   <https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf>.
