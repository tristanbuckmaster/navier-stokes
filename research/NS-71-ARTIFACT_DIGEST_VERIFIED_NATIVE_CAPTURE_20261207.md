# NS-71-ARTIFACT — digest-verified native artifact capture

Task: `NS-71-ARTIFACT`, coordinated with the master session.

Branch: `research/NS-71-ARTIFACT-digest-loader-20261207`.

Development dependency: NS-71-CALL-CAP, commit
`17721b10f4ff23430b70aaa151d7ac01f5c0bd73`.

Canonical main checked during integration preparation:
`f98eacb4d10efcfba31b397584fd0da6740f5bab`; its loader blob
`47ee0d00e44ae490ce5315f4323ce915075c9316` matches the tested dependency.

This is a software-correctness improvement to the Python/native bridge.
It supplies no mathematical theorem, numerical speedup, fleet admission or
Navier–Stokes blowup evidence.

## Reproduced replacement defect

Two tiny C libraries were compiled locally, returning markers 1 and 2. The
first was loaded from `plugin.so`; that source pathname was then atomically
replaced with the second library. A subsequent `ctypes.CDLL` at the same path
returned the old native handle and executed marker 1 even though the file's
SHA-256 had changed:

```text
artifact_bytes_changed: true
first_marker: 1
replacement_marker_expected: 2
replacement_marker_loaded: 1
same_native_handle: true
```

The [Linux dlopen manual](https://www.man7.org/linux/man-pages/man3/dlopen.3.html)
describes native handle reuse and reference counting. A new Python `CDLL`
object is not proof that new executable bytes were loaded. Separately, a
Boolean verification result for a mutable source pathname does not bind the
subsequent load to the bytes that were authenticated.

## New adapter and trust contract

`research/moana_kernel_artifacts.py` adds `DigestVerifiedKernelManager`.
The existing `KernelManager` remains the legacy path-verifier API for existing
callers and fixtures; this patch does not retrofit byte provenance into that
API. New applications requiring artifact identity can select the adapter.

The host supplies `digest_verifier(absolute_source_path)`. It must authenticate
the intended artifact using the host's trust policy and return its exact
lowercase SHA-256 string. Booleans, malformed strings and verifier failures
are rejected. Simply hashing whatever happens to occupy the source path is
**not** authentication. This adapter does not implement signature verification
or distribute trust anchors.

Within the inherited single native-operation slot the adapter:

1. Obtains the authenticated digest from the host verifier.
2. Opens the source with `O_NOFOLLOW`, `O_NONBLOCK` and `O_CLOEXEC`, rejects
   nonregular files, and copies bounded chunks. `O_NONBLOCK` prevents a FIFO
   from hanging before its file type can be rejected. The byte counter remains
   authoritative if an earlier file-size observation becomes stale.
3. Hashes the captured bytes and requires equality with the authenticated
   digest before invoking the native loader.
4. Writes each new digest into its own private, uniquely named directory.
   The pending file is created exclusively; after digest verification it is
   made read-only and published by an atomic, non-overwriting hard link to
   `<sha256>.so`. Published artifact files are never rewritten by the adapter.
5. Loads the captured pathname, checks the existing ABI/self-test, and lets the
   base manager publish the generation. Different digests have different
   native load paths even when they originated at the same source pathname.

For a captured byte sequence B and authenticated digest h, the pre-load content
check is SHA256(B)=h. The loaded library path names that captured copy rather
than the mutable source. The copy is checked again before native loading to
detect accidental cache changes. A native loader override, when supplied for
tests or embedding, is trusted host code and must load the provided path.

## Budgets, metadata and lifetime

Defaults are 16 MiB per artifact, 64 MiB aggregate captured bytes and eight
distinct artifacts per manager. Configuration rejects nonintegers/Booleans,
nonpositive bounds, byte budgets above 256 MiB and counts above 64. Pending
captures count against the remaining aggregate byte budget. Cached digests
may be reused after the requested source bytes pass their digest check; they
do not create duplicate artifact files.

`current_artifact` returns a copy of the active source/capture path, digest and
byte-count receipt. `artifact_count` and `artifact_bytes` report the retained
cache. The source path in a receipt identifies that artifact's original
capture, including when identical bytes are later requested through an alias.

The cache retains authenticated artifacts for the manager's lifetime,
including candidates that later fail ABI or self-test checks. This deliberately
avoids pretending that a failed native initialization unloads a library.
Budget exhaustion rejects new captures; there is no automatic unsafe unload
or eviction. Every CDLL object also retains its artifact owner so a handle
that outlives its manager keeps the captured file available. Once no manager
or handle retains an artifact, its finalizer cleans up its private directory.
Capture/digest/publication failures clean up their pending directories and
preserve any previously active generation. Abrupt process termination can
leave temporary files; normal reference cleanup is not crash recovery.

The single operation gate covers source verification/capture, library loading,
ABI entry, self-test and publication. Ordinary calls and retained old handles
share that gate. The native ABI and numerical payload contract are unchanged.

## Interface use

The caller must provide the real trusted verifier and choose an admitted
local staging directory when embedding this adapter:

```python
from moana_kernel_artifacts import DigestVerifiedKernelManager

manager = DigestVerifiedKernelManager(
    digest_verifier=verify_signed_manifest_and_return_sha256,
    staging_parent=admitted_private_scratch,
    max_artifact_bytes=16 * 1024 * 1024,
    max_total_bytes=64 * 1024 * 1024,
    max_artifacts=8,
)
manager.swap(source_plugin_path)
result = manager.run(input_bytes, output_capacity=output_limit)
artifact_receipt = manager.current_artifact
```

The verifier, directory, source and buffers in this example are host-supplied
values, not built-in admission authorities. Busy operations raise the existing
`KernelBusyError`; the host scheduler decides when to retry.

## Validation and limits

```sh
PYTHONPATH=research OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
python3 -B -W error::ResourceWarning -m unittest \
  research.test_moana_kernel_artifacts \
  research.test_moana_kernel_loader \
  research.test_moana_kernel_loader_boundaries \
  research.test_moana_kernel_loader_concurrency -q
git diff 17721b10f4ff23430b70aaa151d7ac01f5c0bd73 HEAD --check
```

All **44 tests** passed. Fifteen new tests include two real native ABI tests:
marker 1 switches to marker 2 from the same original source path while an old
leased handle still returns marker 1; replacing the source at native-load time
does not change the captured marker. Other cases cover strict digest receipts,
source mutation, symlinks/FIFOs/directories/empty files, byte/count limits,
growth after a stale stat, exclusive-publication failure cleanup, descriptor
closure when wrapping an opened destination fails, snapshot
permissions, retained lifetimes, cached digest reuse and gate contention.

Validation platform: Linux x86_64, glibc 2.41, CPython 3.12.16 and Debian C
compiler 14.2.0. Native fixture tests skip on hosts lacking Linux or `cc`.
No Zig compiler or ARM hardware benchmark was run; the fixtures test the
existing version-1 C ABI used by the Python/Zig bridge.

This is a read-only-copy policy, not Linux file sealing or a hostile-same-UID
security boundary. A process with the same credentials can chmod or replace
private files; that threat requires additional isolation/seals. Parent path
components are not independently authenticated. Artifact hashing does not
authenticate native dependencies or prevent their constructors from running.
In particular, copying changes `$ORIGIN`: plugins depending on files adjacent
to the original library need a separately verified dependency/package design;
there is no fallback to the mutable source directory. OS resource isolation,
signer policy, dependency authenticity, worker identity, private routes and
fenced scheduler leases remain external requirements. No fleet deployment,
X24 dispatch or automatic native-code trust is enabled by this change.
