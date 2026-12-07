# NS-71 — Moana Kernel lease-aware swaps and content-addressed plugins

**Base:** `63f22892811b632061967b7cc0b343a3f5086d46`  
**Branch:** `research/NS-71-moana-kernel-lease-aware-swap-20261207`  
**Scope:** runtime safety invariants; this is not a Navier–Stokes theorem.

## Problem

The prior Zig state machine gated drain/retire/rollback on active function calls only. A task lease can outlive a call, so a module could be retired while a leased task still references it. The prior manifest also omitted artifact identity, source revision and schema versions.

## Change

1. Add an explicit active-lease count to advance and rollback operations.
2. Require zero active calls and zero active leases before drain, retirement or rollback.
3. Extend the plugin manifest with name/version, SHA-256 artifact digest, full Git revision, input/output schema versions and determinism metadata.
4. Verify the artifact bytes with Zig's SHA-256 implementation.
5. Validate host ABI, architecture, capabilities and host-supplied CPU/memory ceilings.
6. Preserve a one-job-per-plugin and one-hour wall-clock limit.

## Mathematical/operational invariant

Let (C) be the number of active calls and (L) the number of outstanding task leases. The old module may be retired or replaced only at a state transition satisfying

[
C=0 quad\text{and}\quad L=0.
]

The previous implementation enforced only (C=0). The new state machine enforces both conditions for `quiescing → drained`, `rollback_window → retired`, and rollback.

For an artifact byte string (B) and manifest digest (h), the content-integrity predicate is

[
\operatorname{SHA256}(B)=h.
]

This proves byte identity relative to the manifest, not publisher authenticity.

## Validation

- Zig compiler: 0.16.0.
- `zig test moana/kernel/src/core.zig`: 4/4 tests passed in Debug, ReleaseSafe and ReleaseFast.
- `python3 -m unittest discover -s moana/tests -v`: 110/110 tests passed.
- `python3 -m json.tool research/TASK_LEDGER.json`: passed.
- `zig fmt --check moana/kernel/src/core.zig`: passed.
- `git diff --check`: passed.

Tests cover active-call and active-lease drain gates, rollback gates, manifest identity/ABI/architecture/schema/capability/budget checks, deterministic policy, and SHA-256 match/mismatch.

## Limitations

- No Ed25519 signature verification is implemented in the Zig core.
- No signed worker identity or fenced lease is issued.
- No AWS route-table/security-group verification is implemented here.
- No dynamic library loader or live scheduler is enabled.
- No X24 jobs were dispatched by this change.
- This is an infrastructure safety improvement, not evidence for Navier–Stokes blowup.

## Next steps

Implement and independently test the trusted control-plane signature verifier and lease/route binding. Keep worker dispatch fail-closed until that work and the live resource admission checks are complete.
