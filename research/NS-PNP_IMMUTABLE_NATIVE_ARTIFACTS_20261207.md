# Moana native loading: approve and load the same sealed bytes

Date: 2026-12-07 UTC. Coordinated task:
`NS-PNP-IMMUTABLE-NATIVE-20261207-0557`.
Base: `65896446ec25d778421ef9de270e6608c2131f6b`.
Scope: research-runtime correctness and native-artifact identity. No
mathematical theorem, distributed dispatch, native performance speedup,
or deployed fleet runtime is claimed.

## Observed gap and relation to the existing adapter

`research/moana_kernel_loader.py` formerly asked a Boolean verifier to approve
a pathname, then passed that pathname to `ctypes.CDLL`. The file could change
between the two operations. An ABI check or checksum after loading is too late:
the dynamic loader can already have executed library constructors.

The base also contains the independently developed
`DigestVerifiedKernelManager` in `moana_kernel_artifacts.py` (commit
`10af657`). That adapter already authenticates an expected digest, copies
bytes into a unique private directory, verifies the capture, and bounds its
cache. Its documentation explicitly excludes a hostile same-UID writer
racing the final filesystem load. The present change preserves that useful
adapter and strengthens its default native path; it does not claim to have
introduced the earlier digest-capture mechanism.

## Implemented ordering

The default native path now performs these operations in order:

1. Require an explicit native-artifact verifier. A path-only Boolean approval
   cannot authorize default native loading.
2. Open the source nonblocking and check its descriptor is a nonempty regular
   file within the configured byte limit. A FIFO is rejected without waiting
   for a writer. No source bytes are read before these checks and reservation.
3. Reserve artifact count and bytes under one shared lock, before allocation.
   Read only the observed size in 64-KiB chunks and one extra byte to detect
   growth. Shrinkage, growth, read, write, and sealing failures reject the load.
4. Copy into a Linux memfd, compute its SHA-256, set owner read/execute mode,
   and apply `F_SEAL_WRITE`, `F_SEAL_GROW`, `F_SEAL_SHRINK`, and `F_SEAL_SEAL`.
   Verify those seals and the `/proc/self/fd/N` descriptor identity.
5. Give the verifier an immutable `NativeArtifactIdentity`: sealed path,
   exact SHA-256 and byte size, original source path/device/inode/mode/mtime,
   snapshot mode, and applied seal mask. The source metadata are provenance
   observations from before copying; they are not authenticity evidence.
6. Accept only the exact Boolean `True`, retain the sealed descriptor, and pass
   **the same sealed descriptor path** to the native loader. Then perform the
   existing ABI, function-pointer, name and self-test checks and publication.

There is no fallback to loading the mutable original file. Missing memfd
support, missing procfs, refused seals, unsupported platform, and exhausted
budget all reject before loading. A source may change during copying without
changing size; the verifier must authenticate the exact resulting sealed
digest, so original-path approval alone cannot validate such a capture.

For `DigestVerifiedKernelManager`, the existing authenticated digest callback
is unchanged. After its normal capture and recheck, the default ctypes path
creates the sealed snapshot and compares its SHA-256 **and size** against the
authenticated capture again before calling `CDLL`. A change before sealing
therefore rejects; a change after sealing cannot alter the loaded object.
Its older per-manager cache budgets remain unchanged. The base manager's new
private limit has a different name to avoid overwriting this subclass's limit.

## API migration and provenance

For direct native use, migrate from:

```python
manager = KernelManager(manifest_verifier=approve_path)
```

to an approval function that binds the actual selected artifact:

```python
def approve_native(identity):
    manifest = trusted_manifest_lookup(identity.source_path)
    return (identity.sha256 == manifest.module_sha256
            and identity.size_bytes == manifest.module_size_bytes)

manager = KernelManager(native_artifact_verifier=approve_native)
```

`trusted_manifest_lookup` is host-supplied pseudocode, not a new authority
implemented by this patch. It must validate the required signature, signer
policy and revocation state. A callback that merely hashes an untrusted file
and approves its own result supplies no publisher authentication.

The callback can independently read `identity.snapshot_path` if its checking
method needs bytes. Sealing occurs before that callback. Its result must be
exactly `True`; truthy numbers, dictionaries, strings and exceptions reject.

`KernelHandle.artifact_identity` and
`KernelManager.current_artifact_identity` expose the frozen selected-object
provenance. The digest adapter's `current_artifact` keeps its previous capture
fields and adds an `immutable_snapshot` object for default native loads.
`native_artifact_usage()` reports count, byte and retention totals without
disclosing paths or artifact contents.

Explicitly injected loaders preserve the old `manifest_verifier(path)`
interface for mock tests and trusted adapters. An injected callable can run
arbitrary Python and native code, so its behavior is outside the immutable
default-loader guarantee. Wrapping `CDLL` in a custom callable is not a way
to obtain that guarantee. The native-loader classification is captured at
import time and is not changed by later instrumentation of `ctypes.CDLL`.

## Descriptor lifetime and bounded retention

The code never forcibly calls `dlclose`. In particular, losing a Python
`CDLL` reference or draining an application lease is not taken as proof that
the dynamic loader has forgotten a pathname. Closing an fd and later reusing
`/proc/self/fd/N` can otherwise make a new load refer to an old cached object.

Every descriptor handed to a loader is therefore retained until OS process
exit, including a candidate whose ABI or self-test subsequently fails. No
descriptor reclamation is assumed at subinterpreter teardown. This
is deliberate bounded retention, not an unbounded cleanup omission. Snapshots
rejected **before** any loader call close and release their reservation.
Post-load failures preserve the previous active generation and keep the new
alias pinned. Existing serialized-call, lease, activation-epoch and rollback
logic is retained.

Default per-object capture is 64 MiB and its configurable ceiling is 256 MiB.
The shared registry permits at most 64 live/reserved native objects and at
most 256 MiB of their sealed bytes. These totals include in-progress copies
and attempted loads. They are shared by ordinary script and package import
aliases and by threads in one Python interpreter. They are process-wide
only under the **single-interpreter process** premise. Separate interpreters
or processes require the host's resource admission; this patch does not
provide cross-process accounting.

When a cap is exhausted, further native loads fail. The runtime does not
restart itself, unload arbitrary libraries, or silently raise its allowance.
These limits bound captured object bytes, not mappings, dependency bytes,
native heap allocation, plugin threads, CPU usage, or mathematical search.
The existing scheduler and host limits remain necessary.

## Dynamic-loader boundary

The sealed object is the selected shared object, **not its transitive
dependency closure**. `DT_NEEDED`, loader search paths, preloads, system
libraries, and dependency constructors require their own trusted deployment
policy. Loading from a proc-fd alias also changes `$ORIGIN` behavior; a module
requiring siblings beside its original file can fail to load. The code does
not retry the original path or loosen verification in that case.

The implementation does not sandbox approved code, defend against arbitrary
Python already executing in the same interpreter, implement publisher
signature verification, or authorize workers. It is a research prototype
through the versioned C ABI. No X24 job, cross-node copy, or fleet rollout
was performed by these tests.

## Validation

```sh
python3 -B -m unittest discover -s research -p 'test_moana_kernel_*.py'
python3 -B -OO -m unittest discover -s research -p 'test_moana_kernel_*.py'
python3 -B research/test_moana_zig_abi.py
git diff --check
```

The initial targeted loader/artifact set had 74 passing tests. After rebasing
onto `a465e37848003796ec71ab22927437535fcc8db0`, the complete targeted set
has **81 passing tests**, both normally and under `-OO`. The seven additional
main-branch descriptor tests remain active. Their two real native fixtures
now authenticate the exact fixture digest, mutate the actual sealed loaded
generation, and use a compiled self-test mutation instead of preloading the
original path. Root and the independent Moana reviewer replayed this combined
behavior; exported-descriptor copying and immutable artifact loading compose.
The new tests compile three tiny C shared objects with the already installed
`/usr/bin/cc`; this runs actual constructors, `dlopen`, the existing ABI,
binary-buffer calls, successive generations, and rollback. Rejected digests
produce **no constructor marker file**. Replacing the original or captured
file after sealing still loads the approved module. Replacing capture bytes
before sealing rejects against the authenticated digest before construction.

Other cases cover write/grow/shrink denial by the kernel, FIFO/nonregular and
oversize rejection, source growth/shrinkage, sealing failure, verifier
exceptions, strict Boolean acceptance, preservation of the active module,
bounded concurrent reservations, and shared budgets across import aliases.

The existing Zig test adapter is migrated to inspect the sealed identity.
Its five opt-in tests were **skipped** here because no trusted `MOANA_ZIG`
compiler was configured and no Zig executable was available on PATH. The C
ABI replay is not represented as a new Zig build or an AArch64 execution.
No compiler was downloaded or installed. The target suite completes in less
than one second locally, so it provides no measured reason for an assembly
or numerical Python-to-Zig port.

## Source for the Linux ABI constants

Linux's [UAPI `fcntl.h`](https://github.com/torvalds/linux/blob/master/include/uapi/linux/fcntl.h)
defines the sealing operation numbers and masks. The installed Linux headers
agree: `F_ADD_SEALS=1033`, `F_GET_SEALS=1034`, and the four required masks
combine to 15. The local static Python build exposes `fcntl` but omits these
named constants, so the module uses the fixed Linux UAPI values after its
Linux check. Actual `F_GET_SEALS` returned 15 and attempted writes failed
with `EPERM`; unsupported kernel behavior rejects instead of falling back.
