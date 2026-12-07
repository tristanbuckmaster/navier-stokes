# Moana Kernel: Zig research runtime and safe module swapping

**Scope:** user-space research coordinator and plugin supervisor. This is not a replacement Linux kernel and must not patch privileged kernel memory.

## 1. Runtime responsibilities

The X48-hosted Moana Kernel owns:
- worker admission and lease scheduling;
- task manifests and immutable input revisions;
- CPU/memory/wall-clock budgets;
- plugin/module registry;
- task checkpointing and result validation;
- commit aggregation and GitHub publication;
- module health checks, version pinning and rollback.

X24 workers execute leased tasks. They do not independently publish to GitHub or merge main.

## 2. Plugin model

Use a versioned, capability-limited plugin ABI. A plugin manifest should include:

- ABI version;
- plugin name and semantic version;
- SHA-256 of the module;
- target architecture (for example `aarch64-linux-gnu`);
- allowed capabilities;
- input and output schema versions;
- deterministic/reproducible flag;
- maximum CPU, memory and wall-clock budget;
- source Git commit and build recipe.

Preferred first implementation: Zig shared modules with a narrow C ABI. WASM can be added later if a portable sandbox is needed. Do not load arbitrary code from an unreviewed branch.

Illustrative ABI shape (design sketch, not compiled code):

```zig
pub const PluginDescriptor = extern struct {
    abi_version: u32,
    name: [*:0]const u8,
    version: [*:0]const u8,
    capabilities: u64,
    init: ?*const fn (host: *HostApi) callconv(.C) c_int,
    run: ?*const fn (ctx: *PluginContext, input: ByteSlice, output: *ByteBuffer) callconv(.C) c_int,
    deinit: ?*const fn (ctx: *PluginContext) callconv(.C) void,
};
```

The production ABI must be pinned to the repository's actual Zig compiler version and tested across plugin/host version mismatches before enabling dynamic loading.

## 3. Safe hot-swap state machine

A module swap is allowed only at a task boundary or explicit safe point:

1. `ACTIVE`: current module handles leased tasks.
2. `QUIESCING`: stop assigning new tasks to this module version.
3. `DRAINED`: wait for active calls and leases to finish.
4. `LOAD_CANDIDATE`: load the new module without removing the old one.
5. `VERIFY`: check signature/hash, ABI, architecture, capabilities and resource limits.
6. `SMOKE_TEST`: run deterministic test vectors and compare expected outputs.
7. `ATOMIC_SWITCH`: update the registry generation for new tasks.
8. `ROLLBACK_WINDOW`: retain the prior module until health checks pass.
9. `RETIRE`: unload the old module only after all references are gone.

Never unload or replace executable code while a task is using it. Every task records the exact plugin hash and version it used.

## 4. Isolation and security

- Run unprivileged.
- Use cgroup v2 CPUQuota and MemoryMax for each worker job.
- Use seccomp and a capability allowlist where available.
- Default-deny network access from numerical plugins.
- The coordinator/worker transport uses authenticated private-VPC endpoints only.
- For zero-transfer-cost admission, require the same VPC, region and Availability Zone, bidirectional direct private-IP routing, no cross-VPC, NAT/internet gateway, cross-AZ or cross-region hop, and a route/transfer-cost receipt declaring zero estimated egress cost per GB.
- The Python admission module only checks the receipt schema and digest shape. The trusted control plane must authenticate its signature and independently verify route tables, security groups, endpoint placement and billing assumptions before issuing a fenced lease.
- No public-IP fallback and no worker-side GitHub publishing.
- Verify plugin hash and source revision before loading.
- Preserve the previous known-good module for rollback.
- Keep mathematical inputs and outputs immutable and content-addressed.

## 5. Python/Zig interoperability

Python remains useful for:
- symbolic calculations;
- fast parameter sweeps;
- orchestration and data analysis;
- plotting and report generation.

Zig is appropriate for measured hot paths:
- spectral transforms;
- interval arithmetic kernels;
- repeated tensor contractions;
- high-volume residual evaluation;
- deterministic numerical primitives.

Expose these through a narrow C ABI or CPython extension. Benchmark the same input, precision and error contract before and after conversion. Preserve a Python reference implementation for independent cross-checking.

For Graviton ARM64, compile natively for the actual CPU and use Zig vector/SIMD facilities first. Add custom AArch64 assembly only if profiling identifies a stable bottleneck and scalar equivalence plus numerical tests pass.

## 6. Research-domain extensibility

The kernel should separate the scheduler/runtime from research plugins. Navier–Stokes is the initial domain. Later mathematics and physics modules can be registered without changing the scheduler, provided each module declares its ABI, capabilities, resource budget, reproducibility contract and data schema.

The kernel must never silently transfer assumptions, certificates or results between domains. Every plugin result remains tied to its exact input revision and proof status.


## 7. Implemented preflight boundary (NS-71)

The Zig policy core now represents active task leases separately from active calls. Both counts must be zero before the old module can enter `DRAINED`, be retired after the rollback window, or be rolled back. A lease can outlive an individual function call, so checking calls alone is insufficient to prove that no task still references the module.

The plugin manifest now carries a plugin name/version, ABI, target architecture, SHA-256 module digest, full 40- or 64-hex-character source Git revision, input/output schema versions, determinism flag, capabilities and resource budgets. The host supplies its CPU/memory ceilings; a plugin cannot raise them. The core verifies the artifact bytes against the manifest SHA-256.

**Security limitation:** the SHA-256 check establishes content identity, not publisher authenticity. The current Zig core does not verify Ed25519 signatures, worker identity, VPC routes or fenced leases. Those checks belong to the trusted control plane and must complete before a caller can authorize the `candidate_loaded → verified` transition. The pure Zig validator is not a dispatch token.

There is still no dynamic-library loader or live worker scheduler. Arbitrary plugin loading and X24 dispatch remain disabled until the signature/lease/route authority and end-to-end integration tests are implemented.
