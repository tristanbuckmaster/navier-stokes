# Moana Kernal: strict native-ABI admission boundaries

Task: `NS-MOANA-ABI-INPUT-20261207`  
Base: `127bee1870d65d5d2b6a7ab39c72e8c438470e2a`  
Evidence: tested software boundary correction; no mathematical blowup claim.

## Problem and change

The Python `KernelManager` prototype has a versioned C ABI intended for trusted
Zig kernels. Its configured buffer limit previously ran after `bytes(payload)`.
Python interprets an integer argument to `bytes` as an allocation length, and
custom coercion methods can execute before the limit is checked. The previous
`int(output_capacity)` also silently accepted booleans, strings and truncating
floats. Separately, an arbitrary truthy object returned by the host's signature
verifier was accepted as approval.

The corrected boundary accepts only exact built-in `bytes`, `bytearray` and
`memoryview` inputs. It exports a temporary view, checks its byte count and the
strict integer output capacity, then copies. An exported bytearray view pins
its size until the copy finishes. `memoryview.nbytes` measures byte size for
multi-byte and multidimensional views; `len(view)` would count only its outer
dimension. Noncontiguous views retain Python's logical byte-order conversion.
All exceptional paths release the temporary view and the active-kernel lease.
Exact immutable bytes are reused after validation, avoiding an extra input copy.

The manifest callback must be callable and must return the exact Boolean
`True`. A dictionary such as `{"approved": false}`, a nonzero integer, or a
truthy string cannot authorize loading. Exceptions are reported as
`KernelError`; a failed candidate leaves the previous generation active. A
callable verifier with false truthiness remains a valid callback.

## Validation

From `research/`:

```sh
python3 -B -m unittest test_moana_kernel_loader test_moana_kernel_loader_boundaries -v
```

22 tests passed. The eleven new boundary tests exercise pre-copy type rejection,
coercion traps, strict capacity types, multi-byte/multidimensional byte counts,
noncontiguous views, released views, temporary-buffer release, lease cleanup,
non-Boolean approval, verifier exceptions, and callable configuration. Existing
ABI-version, self-test, round-trip, rollback and draining-lease tests also pass.
`git diff --check` passed.

The output copy now uses `ctypes.string_at(storage, output_len)` after the
existing output-length check. This avoids constructing an intermediate Python
list with one element per output byte. Embedded NUL bytes and the exact reported
length are covered by a regression test.

A local x86_64 Python 3.12.16 allocation probe for a 1 MiB output measured
`tracemalloc` peaks of 9,437,217 bytes for the former list-slice conversion and
1,048,769 bytes for the direct byte copy. This is an allocation comparison on
the analysis host, not a Graviton benchmark or an end-to-end speedup claim.
Reproduce the measured path (the preallocated native buffer is outside tracing):

```python
import ctypes, tracemalloc
n = 1024 * 1024
buf = (ctypes.c_uint8 * n)()
for conversion in (lambda: bytes(buf[:n]),
                   lambda: ctypes.string_at(buf, n)):
    tracemalloc.start()
    result = conversion()
    print(len(result), tracemalloc.get_traced_memory()[1])
    tracemalloc.stop()
```

## Scope and remaining obligations

This change bounds each host-side buffer allocation. It does not bound native
allocations, native execution time, total simultaneous leases, or total process
memory. The native module remains trusted code. The host verifier is still
responsible for signature, immutable artifact digest, architecture and resource
policy; its Boolean hook is not itself a production signature implementation.
It does not close the path-replacement race in a mutable module pathname.
Content-addressed immutable modules remain required by the existing design.

No native module was built or dispatched for this change. No ARM benchmark,
Zig speedup, live X48 deployment, or X24 admission is claimed. The mathematical
objective remains unforced finite-energy Navier–Stokes blowup; this patch only
keeps malformed requests from defeating the research runtime's stated boundary.

## Primary implementation references

- Python 3.12 `bytes` constructor semantics:
  https://docs.python.org/3.12/library/stdtypes.html#bytes
- Python 3.12 `memoryview.nbytes`, `release`, and buffer-view semantics:
  https://docs.python.org/3.12/library/stdtypes.html#memoryview.nbytes
- Existing runtime contract:
  `research/MOANA_KERNEL_ZIG_HOTSWAP_ARCHITECTURE_20261205.md` at the base above.
