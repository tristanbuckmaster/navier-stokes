[Reading 81 lines from start (total: 81 lines, 0 remaining)]

# Navier–Stokes research checkpoint — 2026-12-07T01:10Z

## 1. Published mathematical work

The following pull requests were merged into `MatthewUtzig/navier-stokes` main during this research session:

| PR | Topic | Classification |
|---:|---|---|
| #1198 | Independent weak-DSS moving-tail/annular convolution audit | Conditional analytic audit |
| #1200 | Optimal finite-scale solenoidal detector radius retaining the tail remainder | Exact optimization lemma |
| #1202 | Lean weak-profile breakdown dependency-chain audit | Source audit |
| #1204 | Candidate zero-tail exclusion via the weak mild-solution/ESS route | Conditional bridge |
| #1205 | Solenoidal cutoff/Bogovskii energy audit | Alternative route; superseded for L2 propagation |
| #1208 | Global L2 propagation from the characteristic pullback | Conditional Bochner estimate |
| #1210 | Elimination of harmonic-gradient ambiguity via the L6+L2 Liouville property | Distributional lemma |
| #1212 | Independent audit of the public certificate verifier | Source audit |
| #1213 | Strengthened exact-rational DSS scaling and optimizer regressions | Regression tests |

The most useful mathematical chain is now:
[
V_\infty=0
\Rightarrow W(s_0)\in L^2
\Rightarrow F\in L^2_sL^2_y
\Rightarrow V(s_2)-V(s_1)=\int_{s_1}^{s_2}R(s)F(s,R(s)\cdot)\,ds
\Rightarrow \sup_s\|W(s)\|_2<\infty.
]
The integrated identity handles the solenoidal weak formulation modulo gradients: the residual is harmonic and lies in (L^6+L^2), hence vanishes by the mean-value Liouville estimate.

Interpolation then gives the scale-invariant physical (L^\infty_tL^3_x) bound. If the Lean mild realization is verified to be the suitable finite-energy solution with the corresponding (H^1) initial datum, ESS endpoint regularity contradicts nonzero DSS recurrence. The remaining obligations are the exact weak time trace, full forcing covariance, and the suitable-solution/matching theorem. No blow-up theorem is claimed yet.

## 2. Finite-scale detector optimization

For a detector signal with tail remainder (C_U R^{1-\beta}), the full error is
[
E(R)=C_U R^{1-\beta}+a\sqrt R+b/\sqrt R.
]
The unique optimal scale (R_*=x_*^2) satisfies
[
a x_*^{2\beta-1}-b x_*^{2\beta-3}
=2(\beta-1)C_U.
]
For (\beta=2), this is the unique positive root of (a x^3-bx-2C_U=0). Exact-rational regression scripts now check the scaling exponents, finite convolution inequality, and positive-root brackets.

## 3. External certificate verifier status

The public `JCMax1A1/ns-cert-verifier` source at `6a7d031` still has proof-critical concerns:
- float-based equality in `Iv.__eq__`;
- `min/max` selection over Arb product balls in `Iv.__mul__`;
- `arb(dj) != 0` rather than a zero-exclusion test;
- user-supplied `V_invertible` Boolean;
- partial B1–B3 coverage and missing interface-join checks.

The earlier constructor-collapse bug was fixed at `6a7d031`; it is not a current-main defect. Latest CI run `46947719828` fails because `.github/workflows/ci.yml` installs pytest but not python-flint: 7 failed, 18 passed, 1 skipped. The actual certificate remains unpublished. Follow-up findings were added to the existing upstream-bound PR #14 branch; that PR remains open.

## 4. Moana fleet and runtime status

Moana source already models an X48 coordinator and four X24 worker slots, with brokered private artifact transfer and fail-closed preflight. The full Moana test suite passed: **93 tests in 0.029 seconds**.

The live sample preflight is blocked:
- admitted workers: 0/4;
- dispatch authority: none;
- hub identity, region/AZ/VPC, heartbeat, clean workspace, pinned main SHA, CPU/memory reserve and private route attestations are missing;
- brokered S3/SQS private endpoint receipts and zero-egress attestations are missing;
- signed worker leases, operator approval and scheduler dispatch are not implemented.

Two X24 candidate machines were reachable for read-only inspection:
- `ip-10-75-48-97`: 64 cores, load about 8.8, 247 GiB RAM, root disk 7% used.
- `ip-10-74-16-72`: 96 cores, load about 9.6.

Neither reported a Zig toolchain or active Moana systemd service. The other two X24 worker identities were not authenticated in the current session. The X48 control-plane identity and route receipts remain unverified. No workers were dispatched, no AWS resources changed, and no direct cross-VPC transfer was attempted.

The short Python regression scripts were not CPU bottlenecks; no Zig rewrite or custom assembly was warranted. The Moana Kernel remains a user-space, versioned research-runtime/plugin design, not an operating-system kernel swap.

## 5. Next actions

1. Prove the weak-profile time-trace and integrated characteristic identity in the exact Lean representative.
2. Prove the physical mild realization is suitable finite-energy and matches the (H^1) initial datum.
3. Apply ESS to close the zero-tail branch; independently test the twist/period convention.
4. Obtain the actual certificate, its canonical serialization/file list, and the independent verifier; repair its interval arithmetic before accepting a PASS.
5. Keep Moana dispatch disabled until the X48 hub and all four X24 workers have authenticated identities, private-route/AZ/region attestations, resource reserves, clean pinned workspaces, signed leases and operator approval.
6. Only then delegate bounded proof/checker tasks through Moana; keep the hub control-plane-only and transfer artifacts through private endpoints.