# Research session handoff — 2026-12-05 08:10 UTC

## Scope and outcome

Continued the unforced 3D Navier–Stokes similarity-profile audit in the MatthewUtzig/navier-stokes fork. Three small, independently testable mathematical notes were merged into main. These are conditional identities/obstructions, not a blow-up construction or a solution of the Millennium problem.

## Merged mathematical improvements

1. **PR #17 — homogeneous-tail dilation coefficient**
   - Merge commit: d18404a64d284268e3642b344724a7a5943854f0
   - General dimension d, velocity tail W ~ r^(-alpha), d-2 alpha > 0:
     D_R/E_R -> -(d-2 alpha), and the combined localized similarity-drift coefficient is (1-alpha)/2.
   - Shows that the leading drift cancellation occurs at alpha=1, under the stated uniform asymptotic and domination hypotheses.
   - Exact-rational regression passed.

2. **PR #24 — logarithmic homogeneous-tail endpoint**
   - Merge commit: c7ca5937fcc74487d888a854fb16346895de2622
   - At alpha=d/2, E_R ~ (log R) integral |A|^2, while the annular dilation flux is O(1) with leading coefficient -integral |A|^2.
   - In d=3, the combined drift retains a -1/4 log(R) angular-mass term.
   - Exact-rational endpoint checks passed. The endpoint was kept separate from the power-tail formula.

3. **PR #29 — conditional remainder obstruction at the 3D logarithmic endpoint**
   - Merge commit: cc218def99f5b3495ddad7b34d3ef0009e47b4fe
   - Under the additional assumptions grad W=O(r^(-5/2)) and gauge-fixed q=O(r^(-3)), the viscous bulk term is integrable and the viscous, convection, and pressure cutoff boundary terms are bounded or decay.
   - The remaining -1/4 log(R) angular-mass term then forces A=0 for a smooth periodic profile in this tail class.
   - Exact-rational scaling checks passed.
   - Important: the derivative and pressure bounds are explicit hypotheses; they were not derived from the velocity asymptotic. This is not a general nonexistence theorem for all profiles.

## Verification completed

- check_homogeneous_tail_dilation_coefficients.py: PASS.
- check_logarithmic_tail_endpoint.py: PASS.
- check_log_endpoint_remainder_scales.py: PASS.
- Python bytecode compilation of the new scripts: PASS.
- git diff --check: PASS after normalizing Markdown whitespace.
- The GitHub PRs were mergeable and reported no CI checks; merges were explicitly confirmed through GitHub.
- No Lean build, interval-certificate verification, full PDE simulation, or independent reproduction of the Alpöge–Buckmaster certificate was performed.

## Fleet / Moana / Kūkülü status

- x48 endpoint gary-i8g48 is reachable; its reported OS hostname is ip-10-75-48-74.
- Online candidate endpoints inspected: ip-10-75-48-125, ip-10-74-16-152, ip-10-74-16-123, and ip-10-74-16-24; lanai2 was also reachable but is x86_64 with 16 CPUs. Do not infer the pinned logical worker identity from these IP aliases.
- The documented Moana runtime path /mnt/voltmp/moana-tracker-20261117/moana and the /mnt/voltmp mount were absent on all inspected x24 candidates and on x48.
- No authenticated moana-fleet or kukulu-fleet worker config was found. x24-152 and x24-125 had only a coordinator CA certificate under ~/.config/kukulu-fleet; that is not worker enrollment. x48 had only a local policy file, not an authenticated worker config.
- The x48 systemd query was blocked by D-Bus permission; no service state was inferred from that failed query.
- No fresh authenticated fleet health, eligible CPU offer, fenced scheduler lease, or Moana job receipt was obtained. Therefore no distributed compute job was dispatched.
- No VPC artifact transfer, compiler job, or high-CPU simulation was launched. Existing peer jobs/processes were left untouched.
- The inspected ~/kukulu checkout on x24-125 is a separate Zig-assisted decompiler/tracking project; its presence does not establish a Moana/Kūkülü fleet runtime.
- The x48 master-prompt worktree points at a separate AvenueCo/nat-navier-stokes-no-29 repository. The three mathematical PRs above were merged only into MatthewUtzig/navier-stokes; no cross-repository merge was attempted.
- No subagent dispatch was available through the connected remote-computer tool surface, so no new subagents are claimed.

## Resource observations

At the inspection point, x48 load average was about 52 on 192 CPUs; the x24 candidates also had active peer work and nontrivial load. No additional compute was added. The exact-rational checks were lightweight, so Python-to-Zig conversion was not warranted.

## Moana Kernel

No Moana Kernel implementation or deployment was attempted. It remains a future modular compute/runtime concept, subordinate to the Navier–Stokes objective. It should not be coupled to scheduler internals or deployed until the authenticated Moana runtime, worker identities, and resource-admission contracts are restored.

## Time accounting

This execution block began at approximately 07:57 UTC and this handoff was prepared at 08:10 UTC. The requested one-hour work duration was not completed. This note is the durable handoff for the next session.

## Next steps

1. Restore the approved Moana runtime and signed worker configuration through the authoritative control plane; do not synthesize worker credentials or schemas.
2. Resolve the four x24 logical identities against the pinned fleet roster and verify fresh authenticated health, capacity, queue, scratch, pressure, and lease state.
3. Resume certificate reconstruction and independent proof audit as the highest-priority blow-up research, keeping forced and unforced problems separate.
4. Extend the profile-tail obstruction only after proving the required derivative and pressure asymptotics from the profile equation or a validated certificate.
5. Keep the x48 coordinator as the hub and use VPC-only pinned artifact transport after admission is genuinely authorized.


---

## Continuation update — 2026-12-05 (X48 hub session)

### New mathematical improvement: weak annular tail selection

Added PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md and its exact-rational regression checker.

For an exact unforced 3D profile satisfying the backward similarity equation and closing after one similarity period up to a fixed orthogonal map, assume a uniform homogeneous leading tail
\[
W(s,r\theta)=r^{-\alpha}A(s,\theta)+o(r^{-\alpha}),\qquad \alpha>0.
\]
Rescale on annuli by \(W_R(s,z)=R^\alpha W(s,Rz)\) and test the momentum equation against divergence-free curl test fields. Pressure vanishes exactly; diffusion is lower by \(R^{-2}\); convection is lower by \(R^{-1-\alpha}\). No derivative or pressure tail estimate is needed. The limiting equation is
\[
\partial_s(\nabla\times V)+\frac{1-\alpha}{2}(\nabla\times V)=0.
\]

Consequences:
- for alpha != 1, periodicity up to an orthogonal isometry forces the leading tail to be curl-free;
- harmonic-potential classification shows nonzero curl-free tails can occur only at alpha=2,3,4,...;
- at alpha=1, the leading coefficient is independent of similarity time;
- in particular, a nonzero uniform homogeneous alpha=3/2 tail is impossible.

This strengthens the previous logarithmic-endpoint energy obstruction: the new result removes its additional grad-W=O(r^-5/2) and q=O(r^-3) assumptions for an exact uniform homogeneous leading tail. It does not exclude logarithmically modulated tails with zero rescaled limit or asymptotics without a uniform homogeneous leading term. It is a conditional profile-tail theorem, not a profile construction or blow-up proof.

### Validation

- check_periodic_homogeneous_tail_selection.py — PASS (exact-rational rescaling exponents, alpha=3/2 harmonic obstruction, and harmonic-potential exceptional exponents).
- check_homogeneous_tail_dilation_coefficients.py — PASS.
- check_log_endpoint_remainder_scales.py — PASS.
- git diff --check — PASS.
- No Lean build, certificate replay, or PDE simulation was performed.

### Moana / fleet / Moana Kernel

- X48 gary-i8g48 (OS hostname ip-10-75-48-74) is the coordination hub; low-priority work only.
- X24-123 is the best observed compute candidate, but has no authenticated Moana/Kukulu worker admission. X24-24 is limited to light work; X24-152 and X24-125 remain paused due high load and D-state counts.
- X48 local Moana policy exists, but moana-fleet is missing. The advisory record is invalid_capture, candidate_workers=[], dispatch_authorized=false, lease_acquired=false, job_submitted=false. The policy requires a mounted /mnt/voltmp scratch root and live authenticated scheduler/lease evidence.
- The installed fleet policy forbids bypass through direct SSH or guessed worker configuration. No worker dispatch, VPC artifact transfer, compiler job, or subagent spawn was attempted.
- MOANA_KERNEL_DESIGN.md records a safe modular scientific-runtime design. It is a design specification, not an implemented or deployed kernel. The OS kernel will not be hot-patched; runtime backends will be versioned, signed, benchmarked and rollbackable.
- Exact-rational checks were not CPU-bound; Python-to-Zig or assembly conversion was not warranted.

### Git state and time accounting

- Working from a fresh shallow, blob-filtered clone of MatthewUtzig/navier-stokes on X48.
- Branch: research/periodic-homogeneous-tail-selection-20261205.
- Base commit at clone: a5a168e1a9d4a769e80ae3bb6d31d8d594e7df0f.
- The mathematical note, checker, research index, and this handoff update are local and require review, commit, push, and PR merge.
- This execution block has not yet completed the requested one-hour duration. No unattended compute was left running.

### Next tasks

1. Review the weak annular limit proof independently, especially the test-field scaling and harmonic-gradient classification.
2. Add the exact-rational rescaling regression to the normal research test set and run the full lightweight suite.
3. Publish the branch and merge the documentation/math lemma after review.
4. Extend the tail classification to approximate profiles only with a certified rescaled residual bound.
5. Obtain the actual Alpöge–Buckmaster numerical certificate and reconcile its Appendix B conditions with Lean and the external verifier.
6. Restore the authenticated Moana/Kūkülü runtime and worker identities before any X24 dispatch.


---

## Continuation update — 2026-12-05 (X48, approximately 08:40 UTC)

### Mathematical improvement: residual-qualified DSS tail selection

Independently rechecked the weak-annular rescaling argument in PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md. The normalization is consistent: the diffusion term is R^-2, convection is R^(-1-alpha), pressure vanishes against curl test fields, and the similarity drift yields the curl ODE with coefficient (1-alpha)/2. The orthogonal monodromy and spherical-harmonic classification give the stated alpha=1 and alpha=ell+2 exceptions; in particular, alpha=3/2 has no nonzero homogeneous harmonic-gradient limit.

Added a precise extension for approximate profiles. If the profile equation has residual Rcal and W_R=R^alpha W(s,Rz), the minimal hypothesis is vanishing of the residual pairing against every compactly supported divergence-free curl test, equivalently curl_z(Rcal_R) -> 0 in distributions on compact annuli. A sufficient Lp condition is

  R^(alpha-3/p) ||Rcal||_{Lp((0,S) x R K)} -> 0.

A pointwise tail Rcal=O(r^-beta) with beta>alpha gives margin R^(alpha-beta); beta=alpha is borderline and gives no decay. The exact-rational checker now verifies this exponent independently of p, including p=infinity via 1/p=0. This is useful for auditing approximate numerical profiles, but no current certificate has been shown to satisfy the condition.

### Validation

- The extended check_periodic_homogeneous_tail_selection.py passed under normal Python, -O and -OO.
- Python bytecode compilation passed.
- git diff --check passed.
- Current SHA-256 values:
  - PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md: 3e992004bc2719115778097566f4385184c056be68efb46d490a80c7b8f89c9d
  - check_periodic_homogeneous_tail_selection.py: 5a2ef073e134af9be99a1783e52f0698f157738ed309c7b7f9fafddc29facc2e
- No numerical profile, Lean theorem, external certificate, or blow-up claim was verified by this extension.

### Repository / execution state

- Working tree: /srv/x48/scratch/navier-stokes-main-hub-20261205.
- Repository: MatthewUtzig/navier-stokes, a supplementary audit fork containing the Alpoge-Buckmaster paper and Lean package. The primary Q5 repository remains AvenueCo/nat-navier-stokes-no-29.
- Branch: research/periodic-homogeneous-tail-selection-20261205, based on a5a168e1a9d4a769e80ae3bb6d31d8d594e7df0f.
- Initial theorem/note commit: d3c0c02; residual-criterion commit: 1c52061 (already pushed to PR #110).
- The README and this handoff contain a small follow-up update and remain local/uncommitted at this point.
- X48 has 192 CPUs; current I/O PSI avg10 is around 5% and full avg10 around 4%. Exact-rational tests are pinned to one CPU at low priority.
- X24-01 and X24-02 are 96-vCPU m8gd.24xlarge in the same VPC/subnet. X24-03 candidate is r8gd.16xlarge/64 vCPU, not the expected 96-vCPU profile. The separate i4g.16xlarge/64-vCPU host is in a different VPC. X24-01 currently has high I/O PSI; no dispatch is authorized.
- No authenticated Moana runtime/worker enrollment or subagent-spawn endpoint is available. No job or VPC payload transfer was launched.

### Next steps

1. Rerun the extended exact-rational checker in normal, -O and -OO modes, compile it, and run diff checks.
2. Review the residual scaling and theorem statement independently, pin source hashes, commit and push the supplementary note, then create and merge a PR if GitHub reports it mergeable and all review gates pass.
3. Return to the primary AvenueCo Q5 branch for a separate same-trajectory source-sign improvement; do not conflate this profile-tail obstruction with the Q5 actual-solution route.
4. Keep the Moana admission hold until the four canonical X24 identities, signed worker configs, runtime and fresh fenced scheduler health are restored.


## Continuation update — 2026-12-05 (approximate-profile residual criterion)

- Extended `PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md` with a precise residual condition for approximate DSS profiles. For `R_R(s,z)=R^alpha R(s,Rz)`, the minimal condition used by the curl-test argument is `curl_z R_R -> 0` distributionally on each compact annulus in space-time.
- A sufficient scale-invariant norm condition is `R^(alpha-3/p) ||R||_{L^p((0,S) x R K)} -> 0`; a uniform pointwise residual `O(r^-beta)` gives margin `R^(alpha-beta)`, so beta>alpha suffices and beta=alpha is not enough.
- Independently checked the scaling and the weak-annular proof structure. Exact-rational checker now passes the residual exponents for p=1,2,3,infinity and several alpha values.
- Validation: `check_periodic_homogeneous_tail_selection.py`, `check_homogeneous_tail_dilation_coefficients.py`, and `check_log_endpoint_remainder_scales.py` all PASS on X48 under `nice -n 19 ionice -c3`.
- Commit `1c52061e36ee6dbc8844cef71897d902e5fcecd0` pushed to `research/periodic-homogeneous-tail-selection-20261205`; it updates the existing PR #110. PR review still pending; no merge claimed yet.
- Moana remains fail-closed: no authenticated eligible X24 worker, no worker dispatch, no VPC artifact transfer, and no subagent-spawn endpoint exposed. Existing peer processes were preserved. The Moana Kernel document is a design proposal, not a deployed runtime. Python-to-Zig/ARM64 conversion is not justified by the tiny exact-rational workload or current I/O pressure.
- This work block has not yet reached the requested one-hour duration. Continue logging actual elapsed time; do not claim completion prematurely.


## Continuation update — 2026-12-05 (global zero-flux refinement)

- Strengthened the harmonic-gradient tail classification using the global divergence-free condition. For every R, the flux of W_R through the unit sphere is exactly zero; uniform annular convergence passes this to V. The alpha=2, ell=0 mode is the radial monopole grad(c/r), whose flux is -4 pi c, so its coefficient vanishes. The nonzero uniform homogeneous tail exceptions are now alpha=1 or alpha=3,4,5,... . Hence every 0<alpha<3, alpha!=1 leading homogeneous tail is excluded under the stated global smoothness and divergence-free assumptions.
- Extended the exact-rational checker to cover the 2<alpha<3 spectral gap and the alpha=2 monopole flux coefficient. The checker passed normal Python, -O and -OO; bytecode compilation and git diff --check passed.
- Latest SHA-256: PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md cfa5b0fff844a0ae4898779c8915f06c9b3c5fc455b78aac7e45620d447f31e7; checker cad13e4c87bd023dc01de3497284b9b302c883763261fc3ff927c44c06e47396; README 8ac74337848257dc60081a6efd47010ea287146ce0eca30ef2f26e44a4d683b3.
- The theorem remains conditional on an exact smooth unforced DSS profile, exact orthogonal period closure, and a uniform homogeneous leading tail. It neither constructs such a profile nor verifies the Alpöge–Buckmaster certificate or proves blow-up.
- This refinement is staged as a follow-up update to the existing MatthewUtzig/navier-stokes PR #110; merge is not yet claimed.
