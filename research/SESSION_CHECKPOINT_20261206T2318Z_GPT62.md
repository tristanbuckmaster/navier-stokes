# Navier–Stokes continuation checkpoint — 2026-12-06 23:18 UTC

## Governing objective

The primary objective remains an unforced finite-time singularity for classical 3D Navier–Stokes from smooth divergence-free finite-energy initial data. Forced constructions, weak-solution nonuniqueness, and modified equations remain separate categories.

## Mathematical progress in this session

### 1. Corrected the moving-torus Poincaré coefficient

Merged PR #1129: https://github.com/MatthewUtzig/navier-stokes/pull/1129

The unit three-torus with Fourier convention exp(2 pi i n.z) has first nonzero eigenvalue 4 pi^2, not 4. The predecessor physical-time bookkeeping used the correct similarity/physical time-coordinate identity but omitted the common pi^2 factor from both exponent expressions, so its equality regression passed despite an understated spectral exponent.

Added an exact-rational checker. It derives 98696/10000 < pi^2 < 98697/10000 from Machin's identity and alternating arctangent bounds, then checks the corrected exponent enclosures and a regression for the missing factor.

### 2. Added an exact shear-mode negative control

Merged PR #1133: https://github.com/MatthewUtzig/navier-stokes/pull/1133

On the unit torus, q(s,z)=A(s) sin(2 pi z_2)e_1 is mean-free and divergence-free, has vanishing nonlinear self-advection, and saturates the first nonzero Poincaré eigenvalue. Its amplitude solves the exact linear ODE in the moving-cell pullback.

After physical renormalization, the remaining future heat exponent from any finite similarity time is finite. The renormalized shear amplitude therefore has a strictly positive limiting factor for nonzero data. This demonstrates that the fixed-cell spectral gap alone cannot force physical L2 decay to zero over the finite remaining physical interval.

This is an exact diagnostic, not a DSS profile, not a blow-up construction, and not a counterexample to the Alpöge–Buckmaster profile theorem.

### 3. Reconciled the external unforced claim

The current authors' repository README still states that the certificate and interval-arithmetic verifier are not included and that the patched Lean package had not been rebuilt in the published snapshot. The Lean README explicitly says Theorem 1.1's profile-to-blow-up implication gives strong H1 tracking and the two-sided gradient blow-up rate, while the formal certificate-to-profile theorem stops at a weak profile and omits the paper's smoothness/proximity conclusion from its formal statement file.

The local audit also confirms that the Alpöge–Buckmaster profile is a whole-space decaying profile, not a field spatially periodic on a moving torus. Fixed-cell spatial-periodicity obstructions therefore do not refute that construction.

The decisive external bottleneck remains obtaining the certificate bytes and verifier, reproducing the stated hash and all interval inequalities, rebuilding the patched Lean package, and reconciling the paper/Lean proof chain.

## Moana and compute status

- Ran the Moana admission, worker identity, contracts, kernel loader, reservation gate, resource governor, and four-X24 static contract test scripts on one online ARM64 research node. 143 individual tests/checks reported PASS across the suites.
- The four-X24 contract remains all-or-nothing and fail-closed. It requires four pinned worker identities, verified private routing, current resource snapshots and signed leases.
- The current connected-device inventory does not establish the canonical X48 plus four-X24 roster. The documented X48 coordinator is not currently confirmed online; the two reachable ARM64 hosts are not authenticated as the canonical worker identities. A separate larger ARM host is not substituted for X48 without identity evidence.
- No Moana dispatch or cross-VPC artifact transfer was attempted. No subagent-spawn action is available through the connected Remote Desktop Commander interface.
- One candidate host had several concurrent Git operations near one CPU each and a Python process below one full core, but aggregate host load remained well below total CPU capacity. No Python-to-Zig rewrite or assembly optimization was justified. The inspected host lacked pytest, Zig and AWS CLI.
- No existing worktree or dirty main branch was reset, cleaned, merged or overwritten.

## Next priorities

1. Acquire and independently verify the Alpöge–Buckmaster certificate and Appendix B verifier.
2. Rebuild the patched Lean package from a clean, pinned checkout and audit statement comparators.
3. Continue whole-space DSS profile analysis, critical L3 tail alternatives, pressure reconstruction and profile smoothness/proximity obligations. Do not apply moving-torus no-go lemmas to the whole-space profile without a proved bridge.
4. Continue independent unforced Q5/vorticity and recursive-vortex work, preserving invalidated estimates and exact assumptions.
5. Restore authenticated X48/X24 identities and route evidence before enabling any Moana distributed wave.
6. Keep the Moana Kernel as a versioned application runtime with task-boundary module loading; do not hot-swap executable code under active tasks.

## Session duration

This checkpoint records the work completed in this interaction; it does not claim that the requested one-hour continuous research interval has been completed.
