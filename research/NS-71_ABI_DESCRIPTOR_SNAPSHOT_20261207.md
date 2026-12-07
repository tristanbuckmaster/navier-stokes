# NS-71-ABI-SNAPSHOT: retain the verified native entrypoints by value

Date: 2026-12-07 UTC. Base: `f23f8a5052c950ed0d03cfe56ff93220ad50db9d`.
Scope coordinated with the master session. Engineering correctness evidence;
no mathematical certificate, numerical speedup or live runtime deployment.

## Reproduced defect

The loader kept `pointer.contents`, a ctypes view of the plugin's exported
`KernelV1` table. Retaining the library and that view kept the code mapped, but
did not keep the validated entrypoint values fixed. A later change to the
exported `run` field changed what an existing handle executed, including a
handle selected by rollback. The recorded generation name could remain the
old name while its run address had changed.

A bounded valid-pointer fixture at the base produced:

```text
Before descriptor mutation: b'identity'
Retained generation label: original-generation
After descriptor mutation: kernel 'original-generation' returned status -73
```

This uses an ordinary second callback returning `-73`, not an invalid-pointer
crash. A self-test could also change fields after the previous validation,
then return success and cause that changed descriptor to be published.

The [Python ctypes documentation](https://docs.python.org/3/library/ctypes.html#surprises)
describes aliasing through ctypes objects, while
[`from_buffer_copy`](https://docs.python.org/3/library/ctypes.html#ctypes._CData.from_buffer_copy)
constructs an independent data copy. The behavior is also directly reproduced
by the tests in this change.

## Change and contract

After checking the advertised version and minimum structure size, the loader
copies exactly the known V1 descriptor bytes into host-owned ctypes storage.
It validates that snapshot, copies its name bytes into separately retained
Python storage, and runs the captured self-test address. Before publication,
it checks that the exported V1 bytes and name contents are unchanged. A changed
field or in-place name edit rejects the candidate without changing the active
generation, epoch, rollback target or outstanding leases.

Once admitted, calls use the snapshot's function addresses and name. Later
exported-table edits do not redirect old leases or a restored rollback target.
The library reference still supplies the native-code lifetime. The ABI layout,
version, binary payload contract and existing shared execution slot are
unchanged. The extra descriptor copy is fixed-size; the name was already
copied for decoding in the previous implementation.

The plugin must supply a valid V1-sized readable descriptor and a valid
NUL-terminated name, and it must leave these stable through self-test.
Concurrent native mutation while the host is reading the descriptor violates
that contract. This change does not sandbox in-process native code, validate
arbitrary pointers, freeze the plugin's internal state or machine code, cap
its allocations, or replace the existing artifact-verification obligations.
It also does not claim immutable artifact loading between a verifier callback
and the operating system's library loader.

## Validation

```sh
PYTHONPATH=research python3 -B -m unittest \
  research.test_moana_kernel_loader \
  research.test_moana_kernel_loader_boundaries \
  research.test_moana_kernel_loader_concurrency \
  research.test_moana_kernel_loader_rollback \
  research.test_moana_kernel_loader_descriptor -v
python3 -B -OO research/test_moana_kernel_loader_descriptor.py -v
git diff --check
```

All **50 loader tests pass**, including seven new descriptor tests. The seven
new tests also pass with `-OO`; validation does not depend on assertions.
Tests cover every public descriptor field, a null replacement run address,
in-place name mutation during self-test, failure preserving the rollback
state, existing leases and restored calls.

Two new tests compile and load a small real C shared library with the same
C ABI as the Zig identity module. One fixture changes its exported run
address, overwrites and frees its original heap-allocated name, then confirms
the captured handle and subsequent rollback still execute the original copy
function and retain the original name. Another changes the run address from
inside its self-test and is rejected. These tests are skipped explicitly if
`cc` is unavailable; both executed and passed in this checkout.

No Zig numerical kernel or assembly was introduced because no measured
research CPU bottleneck justified one. The V1 C ABI layout is unchanged;
these local tests do not claim execution on Graviton or a live X24 worker.

## Next obligation

Preserve this descriptor contract when implementing future native research
modules. Artifact identity, trusted signatures, private fleet admission,
process resource controls, numerical parity and any certified arithmetic
remain separate prerequisites for deployment and proof-critical use.
