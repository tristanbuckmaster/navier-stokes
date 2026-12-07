# Moana Kernel (Zig) — safe runtime core

This is a user-space research runtime component, not an operating-system kernel. It does not patch privileged kernel memory or load arbitrary code.

## Implemented policy core

`src/core.zig` provides a pure, testable module lifecycle:

`active → quiescing → drained → candidate_loaded → verified → smoke_tested → switched → rollback_window → retired`

The current implementation:

- Tracks both active calls and outstanding task leases.
- Refuses to drain, retire or roll back while either count is nonzero.
- Validates plugin name/version, ABI, architecture, source Git revision, input/output schema versions and capability allowlist.
- Binds each manifest to a nonzero SHA-256 module digest and verifies the actual artifact bytes.
- Applies host-supplied CPU and memory ceilings rather than trusting plugin-declared budgets.
- Supports a deterministic-only policy for proof-critical modules.
- Limits each plugin to one concurrent job and at most one hour.

## Security boundary

SHA-256 verifies artifact identity, not publisher authenticity. The trusted control plane must still verify the signed manifest, signer/key epoch, worker identity, private-VPC route, task-manifest binding, fenced lease and fresh resource telemetry.

The Zig core is not a signature authority, worker scheduler or dynamic-library loader. A successful preflight check is not a dispatch token. Dynamic loading and fleet dispatch remain disabled until those external trust and integration layers exist and are independently tested.

## Toolchain

Pinned compiler: Zig 0.16.0 (`zig-version.txt`).

## Test

```sh
zig test moana/kernel/src/core.zig
zig fmt --check moana/kernel/src/core.zig
```

## Next stages

1. Implement a pinned Ed25519 trust-anchor verifier in the trusted control plane.
2. Bind signed, fenced leases to task ID, manifest digest, source revision, input digests, worker identity and resource budget.
3. Verify AWS private routes independently before admission.
4. Add a narrow versioned C ABI and actual load/swap/rollback integration tests.
5. Add Graviton ARM64 build and deterministic reference-equivalence benchmarks.
6. Convert measured Python hot paths to Zig only after profiling; use custom AArch64 assembly only if SIMD profiling justifies it.
