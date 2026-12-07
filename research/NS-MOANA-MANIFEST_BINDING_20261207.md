# Moana Kernel: bind pack staging to one manifest byte snapshot

- Task: `NS-MOANA-MANIFEST-BINDING-20261207-0610`, coordinated with the master chat.
- Base: `85373c911de6fbb10792f95026923fd7cfb31323`.
- Scope: `moana-kernel/registry.py` and the metadata-only M1 `runtime.py`.
- Evidence: deterministic infrastructure regression; no PDE or blowup claim.

## Reproduced inconsistency

The previous `stage_pack` sequence first invoked `validate_pack(root)`, which
read manifest A and checked A's artifact table. It then reopened
`manifest.json`, parsed manifest B, and passed B's bytes to the host signature
verifier. No check bound the first validation to the second read.

A deterministic interleaving replaced the manifest immediately after
`validate_pack` returned. A and B were separate synthetic signed snapshots;
the test host verifier was configured to accept B's exact bytes. B declared
an entrypoint hash that did not match the files still present from A.
The original runtime nevertheless produced:

```json
{
  "staged": "staged",
  "staged_manifest_matches_replacement": true,
  "replacement_artifacts_valid": false,
  "replacement_errors": ["SHA-256 mismatch for artifact: verify.py"]
}
```

The signature callback was an exact-byte test double. This demonstrates a
validation/version mismatch, not forged cryptography or code execution.
M1 does not import the entrypoint or load a native library.

## Correction and invariant

Staging now reads the manifest safely exactly once. It parses those immutable
bytes for runtime metadata and passes the same bytes to the new
`validate_pack_bytes(root, raw)` registry function. Registry validation still
checks the complete schema and every declared artifact hash using the
existing safe file operations. The compatibility API `validate_pack(root)`
performs its safe read and delegates to that same byte-snapshot validator.

The runtime then supplies the same byte string to its required host signature
verifier and computes `manifest_sha256` from that string. The callback receives
a defensive copy of the parsed object: callback normalization or mutation
cannot rewrite the resource profile, pack identity or artifact table from
which the runtime stages its generation.

The invariant is that the manifest version used for schema checks, declared
artifact identifiers, signature verification, stored resource limits and
the generation digest is one immutable byte value. A filesystem replacement
between those operations cannot introduce another manifest version.

## Regression cases

Eight focused regressions cover:

1. A replacement manifest trusted by the test verifier cannot be staged under
   the original manifest's validation.
2. If the host trusts the original bytes, changing the path after validation
   leaves the staged digest, pack ID and memory contract tied to those bytes.
3. The staging path opens `manifest.json` once.
4. Unsafe manifest reads still produce an admission error.
5. Signature callback mutations cannot enlarge signed CPU/memory limits or
   replace pack identity; an oversized task lease remains rejected.
6. Artifact mutation before its hash check is rejected before trust is called.
7. The byte validator reports its exact digest and still denies execution,
   cryptographic trust and remote dispatch.
8. Duplicate-key JSON, malformed UTF-8, text input and mutable byte buffers
   cannot become valid immutable manifest snapshots.

Reproduction commands from the repository root:

```sh
python3 -B -m unittest discover -s moana-kernel/tests -p 'test_runtime*.py' -v
python3 -B -m unittest discover -s moana-kernel/tests -p 'test_registry.py'
python3 -B -m unittest discover -s moana-kernel/tests -p 'test_manifest_symlink.py'
```

The runtime suite contains 29 tests including these eight, the lifecycle
tests and aggregate-resource tests. All 29 passed in normal, `-O` and `-OO`
modes. The eight registry tests and five symlink tests also passed, for 42
distinct targeted tests, and `git diff --check` passed. The master records
validation of the exact reviewed publication head.

## Limits and next implementation obligation

This fixes manifest-version substitution during metadata staging. It does
not claim an atomic snapshot of every file in a mutable pack directory.
Artifacts may change after hashing; the host may change mounts; a malicious
host signature verifier remains outside the runtime's trust boundary.

M1 still prohibits pack entrypoint execution, network use, native builds and
remote dispatch. Any Python-to-Zig loader must pin and authenticate the exact
immutable artifact snapshot against the trusted manifest before native loading
or constructors execute. A check after loading is insufficient. A staging
receipt alone cannot establish runtime
equivalence or authorize a hot swap. No worker was dispatched, no production
pack was modified and no new native backend was enabled by this task.

The existing lease drain/rollback, aggregate resource budgets, roster,
private-route and fenced fleet-admission requirements remain unchanged.
