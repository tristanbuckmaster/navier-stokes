# Master research and integration status — 2026-12-05

**Snapshot time:** approximately 21:55 UTC. Refresh all live state before acting.

## Canonical repository

- Repository: MatthewUtzig/navier-stokes
- Integration branch: main.
- Last observed main SHA in this survey: 27baa64680198a16c2aa9d6745af0a8958739929 at approximately 21:22 UTC. This is historical, not a safe base SHA; query the live remote before branching.
- The canonical main tree did not contain AGENTS.md, research/MASTER_PROMPT.md, research/STATE_OF_RESEARCH_2026-12-05.md, or a task ledger at the time of the audit.
- Main was not protected during the audit. Use PR-based integration regardless.

## Recent proof-relevant PRs

- #480 merged: pressure-gauge elimination and every-sphere shell-law derivative remainder.
- #646 merged: DSS zero-trace ESS similarity-time convention audit.
- #491 open at audit: zero-trace ESS exclusion. It had a factor-of-two mismatch between the similarity-time variable in the energy ODE and physical reconstruction. A review comment also requested the explicit Fatou step upgrading the almost-every-phase L2 bound to every phase. Do not merge until corrected and independently checked.
- #459 open: pinned heterogeneous X24 roles and one-worker compute cap. A review comment requested a coordinator shared-memory admission gate.
- #465 open: four-X24 policy validator. Its template still treated four worker slots as compute and allowed global concurrency two, conflicting with #459's heterogeneous role map and one-worker cap. A review comment requested reconciliation.
- #490 open: private-route attestation and Moana Kernel runtime. Review comments requested shared-memory telemetry and signed lease binding to task manifest, code revision, input digests, resource budget, worker identity, and fencing epoch.

PR status is time-sensitive; inspect live GitHub state before relying on this list.

## Alpöge–Buckmaster certificate status

- Required certificate SHA-256 recorded by the independent verifier audit: 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5.
- The certificate was absent from the inspected canonical/upstream repository tree and no upstream GitHub release/tag was found in this audit.
- The external verifier repository is JCMax1A1/ns-cert-verifier. It contains Appendix B transcription and verifier code, but the required certificate artifact was not present in its inspected release state.
- Unresolved audit issues include interval endpoint comparison semantics, endpoint ordering, and full Appendix B predicate coverage.

## Moana and fleet status

- X48 is the designated integration hub.
- Reachable device hostnames/IPs are candidate endpoints only. Canonical X24 identity is not authenticated by hostname or IP; do not infer role mappings.
- Three candidate X24 endpoints returned root-disk utilization of 93%, 89%, and 85%, with I/O PSI avg10 of 4.81%, 5.45%, and 8.62%. Their worker services were inactive.
- Fresh X48 telemetry showed /dev/shm at 249 GiB used of 249 GiB total (zero free). The v97 resource gate blocked on shared_memory_full. The only process reported by fuser was a Node process; the allocation source was not established. No descriptors were closed, files deleted, or agent restarted.
- No worker dispatch was authorized. No cross-node file transfer was performed.
- No subagent-spawn tool was available in this session; no subagent delegation is claimed.

## Q5 mathematical work staged

- Sharp anisotropic R5 mass interpolation for all p>1, with ellipsoidal optimizer and p=2 exact constants.
- Sharp affine-covariant R5 interpolation using the full covariance determinant.
- Covariance-ellipsoid localized Lp floor: optimized ellipsoid parameter t=d/(p-1); for p=2, E_9 captures at least 4/9 of the mass and gives the exact localized coefficient 10/(6561 pi^2).
- Exact-rational constant regressions passed in the analysis Python environment. These are geometric inequalities, not PDE feedback closure.

## Certificate-verifier reference work staged

- An exact rational interval reference module, unit tests, and semantics note were staged. It rejects float endpoints, implicit interval equality/truthiness, ambiguous ordering, and division through zero.
- The float-collision regression uses distinct rationals 1/2^60 and 1/2^60+1/2^120 that have the same binary64 float.
- The module is a rational reference oracle only; it does not implement transcendental interval functions and does not repair the external verifier.

## Master governance work staged

- AGENTS.md, research/MASTER_PROMPT.md, research/MASTER_STATUS_2026-12-05.md, research/TASK_LEDGER.json, research/PROOF_DEPENDENCIES.json, and a PR template were staged on X48 scratch.
- These files are not yet confirmed in canonical main.
- GitHub publication of the Q5 note and interval reference was initiated, but the remote branch/PR results were not independently confirmed in this snapshot. Do not treat either as pushed or merged until verified.

## Immediate priorities

1. Resolve X48 shared-memory exhaustion without deleting unknown state or restarting the remote agent without authorization.
2. Reconcile #459, #465, and #490 before any Moana dispatch.
3. Keep all compute dispatch fail-closed until signed identity, private route, fenced task lease, manifest binding, and fresh resource gates pass.
4. Resolve #491's time-coordinate mismatch and explicit phase-uniformity step.
5. Obtain the actual Appendix B certificate and complete the independent verifier audit.
6. Validate and publish the staged Q5 interpolation and interval-reference contributions through reviewed PRs.
7. Publish the master task ledger and proof dependency graph so future branch chats have one canonical coordination source.


## Late Q5 addendum — 2026-12-05, after 21:55 UTC

- Added the general covariance evolution identity for \(\partial_t f+\nabla\cdot(Uf)=\nu\Delta f+R\), including the centroid and unnormalized covariance equations.
- Derived the affine determinant clock \((\log\det S)'=2\operatorname{tr}B+2\nu M\operatorname{tr}(S^{-1})+\operatorname{tr}(S^{-1}R_2)\).
- For the Q5 power equation, retained the lifted drift divergence and the negative-semidefinite gradient sink in \(R_2\). The exact lifted equation must be checked before substituting the p=4 moment identity.
- Exact-rational diagonal affine sanity check staged. Pure trace-free affine inviscid strain preserves covariance determinant; diffusion increases it. This confirms the static affine interpolation floor alone does not produce blow-up.
- New note: Q5_COVARIANCE_EVOLUTION_IDENTITY_R5_20261205.md and checker: check_q5_covariance_evolution_identity.py. Scratch publication only; GitHub status unconfirmed.


## DSS proof-audit addendum — 2026-12-05

- Added the exact type-I similarity-time conversion for s=-log(T-t) versus eta=-1/2 log(T-t), including derivative, measure, and period factors.
- Derived the standard self-similar Navier-Stokes profile equation under the s convention and its eta form.
- Proved an a.e.-to-every-phase liminf lemma under a common equicontinuity modulus, and supplied a continuous counterexample showing Fatou/a.e. convergence alone is insufficient.
- This directly addresses the open review issues in PR #491, but the actual branch's time variable and the required uniform energy modulus must still be mapped and verified.
- New files: DSS_SIMILARITY_TIME_PHASE_UNIFORMITY_LEMMA_20261205.md and check_dss_similarity_time_phase_lemma.py. Scratch publication only; GitHub status unconfirmed.


## 2026-12-06 addendum — NS-10-S6 heat-response / drift-commutator audit

- Branch: `research/NS-10-S6-heat-only-bilinear-lorentz-20261206`, based on `7b77c19d472188dca38f654af437dbdaba33b313`.
- Added `research/NS-10-S6-heat-only-bilinear-lorentz-20261206.md` with a global-time Lorentz (L^1_tL^{5,1}_x) estimate for the zero-drift 5D heat model, exact concentration/viscosity scaling, and the derivative-transfer commutator for nonzero drift.
- Added `research/check_ns10_s6_heat_only_bilinear_lorentz.py`; its exact-rational exponent and scaling regression tests pass. The tests check exponent arithmetic, not the analytic heat-kernel inequalities.
- Mathematical status remains R1/model-level. The estimate is not a bound for the full drift-coupled NS trajectory and does not establish blowup.
- Next proof obligation: a same-trajectory, scale-critical estimate for the (\partial_zV\)-gradient commutator (or a closed direct (L^2)-source bootstrap) under the actual axisymmetric constraints.
- Moana: a read-only five-machine strict-four-X24 advisory could not obtain a coherent authenticated snapshot; the capture failed because the Kukulu worker configuration was absent. No worker dispatch, cross-VPC payload transfer, scheduler modification, or subagent delegation was performed. The connected tools expose no authenticated subagent-spawn endpoint.
- Fleet: X48 remains the research hub. The two online 96-vCPU hosts remain candidates only; the two other online devices are not X24 workers. No compute admission was inferred from hostnames or CPU counts.
- X48 load/pressure snapshot did not indicate 100% CPU saturation; this subtask is analytic and its exact-rational tests are negligible. No Python-to-Zig port was warranted.


## 2026-12-06 addendum — NS-10-S6-G explicit Gaussian heat-response benchmark

- Fresh-mainline branch: `research/NS-10-S6-gaussian-benchmark-mainline-20261206`, based on `d06308fb74fef11d58c80ac92d2e5d1272deb3c3`; PR #946. The old PR #906 branch was 48 commits behind/diverged after the main history update and was not merged.
- Added the exact 5D Gaussian heat identity and explicit representation for the zero-drift response with `Phi_G(x)=exp(-|x|^2/2)`, `A(s)=1+2s`, and `B(s,tau)=1+4tau-2s`.
- Fixed the Lorentz convention explicitly: `||g||_(5,1)=integral_0^infty t^(1/5) g*(t) dt/t`. Splitting at `t0=||g||_1/||g||_infty` proves the coefficient `25/4`; the Gaussian derivative has `L^1` norm `2 pi^2` and `L^infinity` norm `sqrt(2/e)`.
- Derived `||H_G(tau)||_(5,1) <= (C_G/3)(1+2tau)^(-5/2)` and `integral_0^infty ||H_G(tau)||_(5,1) dtau <= C_G/9 <= (25/36)(2 pi^2)^(1/5)(2/e)^(2/5)`. The integrand is strictly negative for `x_5>0`, so the model response is nonzero without sign cancellation.
- Updated the proof-dependency graph with a Q4 axisymmetric-swirl route. The Gaussian node is an auxiliary zero-drift benchmark; the full drift shear commutator, same-trajectory critical source control, and actual unforced blow-up remain unproved.
- Validation on X48: `git diff --check` passed; the targeted exact-rational Python regression suite passed all 5 tests after rebasing on the fresh mainline. No build or heavy numerical job was run.
- Evidence classification: R1 analytic heat-model benchmark only. This does not prove a bound for the full drift-coupled Navier-Stokes trajectory and does not establish finite-time blow-up.

## 2026-12-06 master-chat integration addendum

- NS-10-S9 is being integrated on current `main` base `3b7ed3652d4fa71b8d9338d08570d2568666f235` as `research/NS-10-S9-mainline-20261206`. Its R1 result is an axisymmetric-compatible obstruction to divergence-only pointwise control of the lifted derivative-transfer commutator. Six exact-rational/scaling tests pass in normal, `-O`, and `-OO` modes.
- The earlier PR #969 was not merged: its tree differed from current `main` by 67 paths, including unrelated deletions in research and Moana files. The replacement branch intentionally carries only the S9 note, checker, task-ledger entry, README entry, and Q4 dependency node/edges.
- Current fleet admission remains HOLD: only two connected 96-vCPU X24 candidates match the expected worker size; both need storage/runtime reconciliation, the other connected candidates are 64-vCPU and/or in a separate VPC, and the live Moana advisory returned `invalid_capture`. No worker dispatch or cross-VPC payload transfer was performed.
- Mainline replacement PR #1008 is open from `research/NS-10-S9-mainline-20261206`; exact head `aeea751b1cddf9b47768a6704a3276636e3ad62f`. The oversized PR #969 remains unmerged and is superseded.


## 2026-12-06 addendum — NS-10 critical scaling and fleet safety

Canonical repository: MatthewUtzig/navier-stokes. Fresh remote main at branch creation: 7813cc6a6f59b237058f2d4eca770ae9791e4200.

### Mathematical improvement NS-10-S10

Created NS-10-S10-critical-scaling-drift-onset-20261206.md and its exact-rational regression checker. The S6 alpha=3/2 concentration family is subcritical in physical L3 (O(epsilon^(1/2))) and hence small-data globally regular for sufficiently small epsilon at fixed viscosity. The critical alpha=2 family preserves L3 and H^(1/2), has energy O(epsilon), and its zero-drift heat response and initial meridional-drift impulse are concentration-invariant. The exact initial acceleration identity is partial_t u_mer(0)=P[(u_theta^2/r)e_r]. The first-order impulse is explicitly not a bound on the actual drift at diffusive time.

Seven exact-rational regression tests passed in normal, optimized, and -OO Python modes. The task ledger, Q4 dependency graph, claim status, proof gaps, research index, and bibliography were updated.

### Merged Q4 work reconciled

- PR #866 (NS-10-S5) merged at a44011b158f8108c2e63bfd3e06d8a7cf617d38f on 2026-12-06 07:07:38 UTC.
- PR #946 (NS-10-S6-G) merged at 38adf89cdbf6f95399c077a09848924b0c90adf8 on 2026-12-06 10:55:11 UTC.
- PR #1008 (NS-10-S9) merged at fe95796cda7360a0c26055c523b8f2eb9a1f5d17 on 2026-12-06 11:34:59 UTC.

### Remaining Q4 proof gap

The next target is a same-trajectory, critical-scale estimate for the actual lifted drift commutator (partial_z V) dot grad_5(xi^2), with viscosity or PDE-specific cancellation. No unforced blow-up theorem has been proved by this work.

### Fleet admission status

X48 is the coordinator. The four connected X24 hosts were inspected read-only. At the check time, X24-1 had severe I/O pressure and a nearly full home filesystem; X24-2 and X24-3 had exhausted root/shared-memory capacity; X24-4 had active CPU-intensive research. Existing jobs were left untouched. Current Moana PR review also records different VPC identifiers for the X48 and X24 groups and lacks a signed private-route attestation. No worker job or cross-host artifact transfer was dispatched. Moana admission remains fail-closed pending signed worker identity, role, fenced lease, private-route attestation, and fresh mount-specific resource telemetry.

## 2026-12-06 15:02 UTC — NS-10-S10 mainline publication

- Reconciled the S10 checkpoint onto fresh canonical main `89cec206559694371a638bc6f4315a3e28ea7d07` in isolated worktree `ns10-s10-mainline-20261206`, preserving newer D19 and NS-07 entries.
- PR #1072: https://github.com/MatthewUtzig/navier-stokes/pull/1072
- Initial exact head: `90488d4128e1250dd291d7ddf5162b71d99e40d7`; task ledger records the PR and R1 evidence level.
- Seven exact-rational scaling tests pass in normal, `-O`, and `-OO` Python modes; JSON validation and `git diff --check` pass. GitHub reported no configured checks and no reviews at this snapshot.
- Result remains R1: exact scaling and initial-acceleration identity only. The first-order impulse is not a full-trajectory drift estimate and no blow-up theorem follows.


## 2026-12-06 16:59 UTC — NS-28 Appendix B coefficient-jet join refinement

- Fresh canonical base: a5d95efe152c6efb5731e7856187fe027caf2499; isolated branch: research/NS-28-appendix-b-halfspace-jet-joins-20261206.
- Added the conditional exact half-space coefficient-jet theorem and a
  reference checker that compares upper/lower coefficient polynomials on
  their common-refined sigma partition. The exact identities are
  J0=c0+-c0-, J1=c1++c1-, and J2=c2+-c2-.
- The B.20 D-term fixture recovers J1=1/2 and the surface coefficient
  1/(2 rho). Different partitions are handled without same-index cell
  comparison. Binary64-colliding rational values remain distinguishable.
- Validation: 17 exact-rational unit tests pass; Python byte-compilation and
  git diff --check pass.
- Evidence: R1 conditional analytic criterion/checker only. No actual
  Appendix B certificate, physical sigma map, within-side spline join
  verification, external interval replay, exact profile, or blow-up theorem
  is established.


## 2026-12-06 — NS-07-S20/S21 compact-core BKM refinement

- Fresh canonical base for NS-07-S21: c15cb89cc20d7618ccb4b98a3847ac020bae3b77.
- NS-07-S20 / PR #1100 merged at eab88dd387ab4faa05c7fa307f464e41b25089d0 (submitted head 435fb8fc403c1c8274690d51cc315fce63379c44). The exact radial tail integral and optimized core radius strictly improve the previous fixed-radius BKM coefficient for every beta>0.
- The S20 high-beta optimizer has the equivalent closed form F_opt=beta*(1-r_*)^4, now present on current main.
- NS-07-S21 proves that ||grad(U-W)||_2 -> 0 removes the fixed 1/2 loss asymptotically: for each fixed admissible R, liminf_{s->infinity} ||curl U(s)||_{L2(B_R)} >= m*sqrt(1-beta*(1-r^3)).
- After similarity scaling and radius optimization, the conditional liminf coefficient in (T-t)||omega(t)||_infinity is 2*c_S20. For every epsilon>0, the corresponding (1-epsilon) lower bound holds eventually; no convergence rate is assumed.
- New artifact: research/NS-07-S21_ASYMPTOTIC_BKM_TRACKING_LIMIT_20261206.md; checker: research/check_ns07_s21_asymptotic_bkm_tracking.py. The checker uses explicit exceptions, so checks remain active under python -O and python -OO.
- Evidence is R1 conditional analytic refinement. The DSS profile, same-trajectory strong-H1 tracking, stable-manifold persistence, and exact finite-energy solution remain unproved. No unconditional blow-up theorem follows.
- Immediate mathematical bottleneck: prove the same-trajectory strong-H1 tracking estimate from the unforced PDE, or replace it with a weaker solution-to-profile transfer theorem retaining the local vorticity lower bound.


- PR #1112 opened for NS-07-S21: https://github.com/MatthewUtzig/navier-stokes/pull/1112. Submitted mathematical commit: 5ab44b3aa5bb5a3d693570b0137d6ff3dee0491a. The task ledger records the PR and submission head; merge is pending independent review and repository policy.

## 2026-12-07 — NS-11-S1 sharp p365 mass–moment normalizer

- Canonical base: `6baf0b100d4dc862594da583395d2d6f18fa8fc7`; isolated branch: `research/NS-11-S1-q5-sharp-mass-moment-20261207`.
- Independently reviewed the X48 deposit `20261206T2355Z-q5-p365-sharp-moment-lp-gpt62`. Its package checksums and parent-note hashes verify. The proof's beta-integral moments, equality profile, convex KKT slack and global optimality were checked.
- Added `NS-11-S1_SHARP_P365_MASS_MOMENT_NORMALIZER_20261207.md` and `check_ns11_s1_q5_p365_sharp_mass_moment_20261207.py`. For n=5,p=365, alpha=1/364, c_R=255/182, Q exponent 910, M exponent 1275. The sharp coefficient is approximately 2.220908730233e-396 versus 4.30636897824e-647 for the previous half-mass Chebyshev/Hölder receiver; the cube-root multiplier coefficient improves by about 3.72225816290e83.
- Validation on X48 in an isolated shallow clone: the structural exact-rational checker and constant diagnostics pass in normal, `-O`, and `-OO` Python modes; JSON parsing and `git diff --check` pass. These checks do not replay the PDE or certify the same-trajectory OSL/Fisher receipts.
- Evidence: R1 sharp variational inequality. The Q5 p=365 application is conditional; initial-data/source hashes and final observer selection are not yet reconciled with the canonical IVP. The earlier Gaussian-core normalizer may be stronger if its same-trajectory Gaussian lower envelope is proved.
- Next Q5 obligations: reconcile the p365 observer and source pins; obtain same-trajectory Q and peak bounds; close the pointwise/weighted relative-Fisher receiver; then return to the signed pressure-curl action, six source caps and one complete Picone witness.
- A separate 23:56 lifted-strain OSL package is a title/claim-level duplicate candidate for the earlier 01:27 lifted-OSL/physical-strain package. It is not promoted by this task; independent proof comparison remains pending.
- No X24 dispatch, Moana runtime change, or subagent delegation occurred. Fleet admission and authenticated worker roles remain unverified; this task used only a small single-core analytic regression on X48.

- PR #1174 opened against canonical main from NS-11-S1 branch; initial reviewed head: `8e60b4c6e2d7db6b9d3d17ea5a5fe3f523af0cc7`. Merge is pending exact-head review and GitHub checks.

- PR #1174 was reconciled with canonical main `8cec3e5cac7d31c6ed80e2dd1c852d2835b6a7ee` in the isolated branch after a README-only conflict; all intervening DSS mainline commits were preserved. No force-push was used.

- PR #1174 was advanced to canonical main `28ecb23fd50ac6907e618e167bfb9feb18ba297d` in the isolated branch; intervening DSS additions were preserved.

- PR #1174 branch reconciled with canonical main `f329850d075a309848a6649e08cbec4d0b9f5b8a`; the latest DSS source/checker additions were preserved without editing them.

- PR #1174 branch reconciled with canonical main `aa1e7dfeb09e981007bef7b6414462d104341d2c`; latest exact-rational DSS checker fixes were preserved without edits.

- PR #1174 branch reconciled with canonical main `8c18a710aa3d06d2c591f43331341d8b9ed475ff`; preserved Q5 quartic-moment Riccati/global-weight no-go (#1163) and the DSS ladder additions without modifying them.


## 2026-12-07 03:58 UTC — NS-13-S1 p-bit interval reference hardening

- Initial base: `d3215e16aa6828b27b3a7471fcf498bb1d1ccb16`; synchronized with current main `ff3839d9591b6266e43d6e86e0d63a87de94eb2d`; isolated worktree: `/srv/x48/scratch/ns13-s1-20261207`; branch: `research/NS-13-S1-pbit-interval-reference-hardening-20261207`.
- Extended `research/exact_rational_interval.py` with strict-integer p-significant-bit dyadic rounding, floor/ceiling enclosure, ties-to-even nearest rounding, integer-square-root lower/upper bounds, outward interval enclosure, and exact-rational midpoint-radius `RationalBall` encoding with add/multiply helpers. Float and boolean endpoints are rejected.
- Proved the enclosure inequalities directly from floor/ceiling and the dyadic quantum. For square roots, the integer-square-root construction gives (nq\le\sqrt{x}<(n+1)q). For a midpoint-radius ball, (r=\operatorname{ru}_p(\max(m-\ell,u-m))) implies ([m-r,m+r]\supseteq[\ell,u]).
- Fixed a test-discovery defect: `unittest.main()` was previously placed before the Arb-adapter and matrix test classes, so direct script execution ran only 12 tests while module discovery ran 25. The guard now follows every test class; the expanded suite contains 34 tests and direct/module invocation agree.
- Added `NS-13-S1_PBIT_DYADIC_ROUNDING_20261207.md`, updated the interval-kernel note and research index, and claimed NS-13-S1 in the task ledger.
- Validation: normal, `-O`, `-OO`, and module-discovery test runs each report 34 passing tests; byte-compilation and the binary64-collision probe pass. These are reference-arithmetic checks, not an Arb differential replay.
- Evidence: R1. The code is not bit-for-bit Arb/FLINT, does not replay Appendix B, and does not establish a DSS profile or Navier–Stokes blow-up. NS-01 remains blocked pending public certificate bytes and a pinned verifier/toolchain.
- PR #977 (parent NS-13) remains a separate open, DIRTY, unreviewed branch with a parallel implementation; it was not merged or rewritten. This follow-up extends the canonical mainline `exact_rational_interval.py` instead.
- Fleet: X48 used for small single-core analytic tests only. No X24 dispatch or cross-host transfer: the connected inventory still does not authenticate the four pinned worker identities/roles. No subagent was spawned because no actual delegation tool is exposed; Moana/Kūkülü live admission remains fail-closed.

- PR #1449 opened against current main for NS-13-S1; exact reviewed head at creation: `12c12e91500e4ff1279886d6a75a09d32731556e`. The branch was synchronized with main `ff3839d9591b6266e43d6e86e0d63a87de94eb2d` without force-pushing. Merge remains pending exact-head gate/checks.

## 2026-12-07 — NS-13-S2 Arb endpoint-order and zero-exclusion hardening

- Base: `46d9228346a602ae710140950bcc5fce87e4e619`; isolated branch: `research/NS-13-S2-arb-endpoint-order-zero-20261207`.
- Added a fail-closed universal endpoint-order check for Arb balls: for lower-endpoint enclosure `L=[l_-,l_+]` and upper-endpoint enclosure `U=[u_-,u_+]`, require `l_+ <= u_-`. The returned exact rational hull is `[l_-,u_+]`.
- Added strict zero exclusion (the complete hull must lie strictly above or below zero) and exact endpoint-pair equality that returns true only when all four Arb endpoint balls are singleton exact values. Identical non-point enclosures do not establish equality.
- Added deterministic exact-dyadic fake-Arb regressions, including touching/overlapping endpoint enclosures, zero-containing intervals, uncertain but positive intervals, and the binary64 collision at (1+2^{-100}).
- Validation: 39 tests pass in normal, `-O`, and `-OO` modes; byte-compilation, JSON parsing and `git diff --check` pass. python-flint is not installed on X48, so no live Arb differential test is claimed. This reference-kernel work does not patch the external verifier, replay the missing Appendix B certificate, or establish a Navier–Stokes profile or blow-up.

## 2026-12-07 addendum — NS-11-RICCATI-AUDIT-01

- Fresh-mainline audit branch: `research/NS-11-RICCATI-AUDIT-01-mainline-20261207`, based on `1a20f0ae12073d84f805e3367ea30b0b51ba29b9`.
- Reconciles the earlier closed, unmerged PR #1583, whose master review found the scalar Riccati/Picone derivation consistent but required a task-ledger entry and proof-dependency node.
- Makes \(S_+\geq0\) and \(D_-\geq0\) explicit in the signed-source receiver and records that sharpness is for the scalar envelope relaxation, not the monotone integrating-factor class.
- Adds exact-rational edge-case regressions. Evidence remains R1 conditional analysis / R2 algebraic regression; the same-trajectory source estimate, p=365 deficit provenance, smooth finite-energy reconstruction, and actual unforced blow-up remain open.
- Fleet admission remains fail-closed: no authenticated four-worker roster, signed private-route attestation, or worker configuration was available; no X24 compute was dispatched.
