# Moana Kernal: execute the actual Zig ABI fixture

Task: **NS-MOANA-ZIG-ABI-VALIDATION-20261207**, coordinated by root.

Date: 2026-12-07 UTC. Evidence: independently replayed software ABI regression on Linux x86_64;
AArch64 cross-compilation and ELF inspection only. This is infrastructure
validation, not a numerical Navier–Stokes result.

## Result

The existing `moana_kernel_identity.zig` now has an opt-in test which compiles
the actual Zig source and loads the native target through `KernelManager`.
It checks binary payloads including NUL bytes, empty buffers, mutable and
noncontiguous views, native capacity errors, host allocation limits, default
verification rejection, missing and incorrect expected digests, and replacement
of an active native generation while an older lease remains usable.

The two simultaneously loaded copies expose distinct API addresses. The old
generation remains retained until its lease closes. This exercises the real
Python/ctypes/Zig boundary rather than substituting a Python fake for the ABI.
It does not establish thread safety for arbitrary native modules or provide
an operating-system sandbox. The fixture verifier authenticates only artifacts
just compiled inside its private temporary directory; it is not a production
signature scheme or a solution to artifact path replacement races.

## Reproduce

Use a trusted Zig **0.17.1** compiler on Linux x86_64 or AArch64:

```bash
cd research
MOANA_ZIG=/absolute/path/to/zig python3 -B -m unittest test_moana_zig_abi -v
```

Without `MOANA_ZIG`, the five native tests are explicitly skipped. The test
does not install or download a compiler. A mismatched version fails, rather
than silently changing the compiler contract. Each build uses `-j1`, `-O safe`,
private local/global caches, and a 90-second subprocess timeout. This bounds
compiler job parallelism; it is not an AWS resource admission or an absolute
host CPU/memory guarantee.

The effective build command for each target is:

```text
zig build-lib research/moana_kernel_identity.zig -dynamic -O safe -j1
  -target TARGET -fstrip --cache-dir TEMP/local-cache
  --global-cache-dir TEMP/global-cache -femit-bin=TEMP/identity-TARGET.so
```

Targets are `x86_64-linux-gnu` and `aarch64-linux-gnu`. ELF64/little-endian,
shared-object type, and machine IDs 62/183 are checked for both. Only the
host-compatible target is loaded and executed. The native structures have
sizes 32 bytes (`KernelV1`) and 48 bytes (`KernelContextV1`) in these 64-bit
fixtures, and the module-reported API size/version must match the host.

## Session receipt

The compiler was obtained from the [official Zig download index](https://ziglang.org/download/index.json)
and [0.17.1 archive](https://ziglang.org/download/0.17.1/zig-x86_64-linux-0.17.1.tar.xz).
The downloaded archive size was 57,411,036 bytes and its SHA-256 was checked
against that index before extraction:

```text
3581863e3cbcfd0fce0efc682ce7e9e93da96668a977791d356a26d2a7e9b17a
```

Source SHA-256:

```text
f540d37ef062f1ffb031bb7eb87e3aff0839ca1ac0879228abd2adf7afb33bce
```

Initial standalone safe builds produced the following session artifacts:

| Target | Bytes | SHA-256 |
| --- | ---: | --- |
| x86_64-linux-gnu | 203472 | `2bd3a6666900ff94c7f4827fe80193f20e22311d88e7a87d92824a05f280dcde` |
| aarch64-linux-gnu | 209592 | `28b9732fe711e6bb942fd1254e8ccfe9659c735544cc9da547189bc03dd0166a` |

These are provenance receipts for those builds, not universal reproducible
binary hashes across paths/toolchains. The test performs fresh builds and
derives their expected digests locally. The complete five-test replay passed
in 20.681 seconds, including compilation, on the local Linux x86_64 host.
No compiler, shared library, or build cache is committed.

## Research and deployment boundary

This validates an existing identity module; it does not accelerate a PDE
solver or exact rational research code. The observed remote overload in this
session involved Git/promisor activity and I/O pressure, not an identified
Python numerical hotspot. Consequently no numerical Python-to-Zig speedup,
ARM execution, custom assembly gain, live fleet deployment, or cross-VPC
transfer is claimed. The Moana admission and signed route/worker requirements
still apply before running on Graviton workers. The mathematical research
remains in exact Python arithmetic until profiling identifies a suitable
stable kernel with an independently checkable numerical contract.
