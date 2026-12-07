# Moana Kernel pack: conditional DSS C2 pressure-tail bound

Date: 2026-12-07
Pack: `navier-stokes.dss-c2-pressure-tail@1.0.0`
Evidence: exact-rational scalar checker and 12 negative/positive tests; unsigned development, preflight-only.

## Mathematical input and consequence

Assume for (r\ge R_0\ge1), (\delta>0), and all phases in one log-radius period:
[
|\nabla^j W_0(s,r\omega)|\le K_j r^{-1-j},\qquad
|\nabla^j R(s,r\omega)|\le M_j r^{-1-\delta-j},\quad j=0,1,2.
]
For (W=W_0+R), the nonlinear difference is
[
D=(W\cdot\nabla)W-(W_0\cdot\nabla)W_0
=R\cdot\nabla W_0+W_0\cdot\nabla R+R\cdot\nabla R.
]
Differentiating each term and using (r^{-\delta}\le1) gives
[
|\nabla D|_F\le C_1r^{-4-\delta},qquad
C_1=2K_1M_1+K_2M_0+K_0M_2+M_1^2+M_0M_2.
]
Then (|\operatorname{div}D|\le\sqrt3|\nabla D|_F). The normalized degree-one spherical projection multiplies the supremum by at most 3, so
[
|h_a(s,r)|\le3\sqrt3 C_1r^{-4-\delta}
<\frac{21}{4}C_1r^{-4-\delta}.
]
The pack computes the exact rational (C_1), exponent (4+\delta), and the outward rational coefficient ((21/4)C_1).

## Trust and scope boundary

The pack validates canonical rational syntax, positivity of (\delta), (R_0\ge1), exact field sets, and evidence-hash syntax. It does not validate the supplied (K_j,M_j) as true profile bounds, the orthogonal relative-DSS recurrence, divergence-free/profile hypotheses, pressure source hypotheses, or a PDE residual. It always emits:
- `input_seminorm_bounds_independently_validated=false`
- `relative_dss_orthogonality_independently_validated=false`
- `profile_hypotheses_verified=false`
- `pde_residual_verified=false`
- `blowup_claim=false`

The manifest is unsigned-development, deterministic, one-thread/64 MiB/10-second/low-priority, and denies network, native build, and remote dispatch. The Zig accelerator is disabled: no measured hot loop justifies a port. The pack is not installed on any worker and does not enable Moana dispatch.

## Validation

- 12 focused tests passed in normal Python, `-O`, and `-OO`.
- Full Moana Kernel test suite: 190/190 passed in each of the three modes.
- `registry.py` reports manifest and artifact hashes valid, with `trusted=false`, `execution_allowed=false`, and `dispatch_authorized=false`.
- Synthetic self-test returns (C_1=339), coefficient upper (7119/4), exponent 5; explicitly example-only.

## Next mathematical dependency

The actual DSS candidate must still supply independently verified one-period (C^2) seminorm bounds (K_j,M_j) and exact orthogonal relative-periodicity. This pack only computes the consequence after those hypotheses are established.
