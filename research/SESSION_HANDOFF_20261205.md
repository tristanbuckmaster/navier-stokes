# Navier–Stokes research session handoff — 2026-12-05

## Mathematical progress

- Added a derivative-order trace to `INTERFACE_JUMP_AUDIT_STATUS.md`.
- Confirmed `PieceWeights.wtGrad` is exactly `‖fderiv ℝ f y‖` (`lean/CoerciveChallenge.lean:771`).
- `IsWeightValues` assigns `IsJoinedScalar 0` to epsilon/mu weights and `IsJoinedScalar 2` to strain/vorticity weights (`lean/CellLayerChallenge.lean`, `IsWeightValues`).
- The inspected cell-layer bounds use epsilon/mu weight derivatives through `wtGrad`, i.e. first derivatives. The second-derivative fields `convD`/`convZ` have separate global `ContDiff ℝ 2` assumptions in `ExtendedCoerciveChallenge.lean`.
- This narrows the interface-jump objection for auxiliary weights; it is not a proof of the blow-up theorem and does not replace the paper/certificate audit.

## Git state

- Commit `ed25aa9` adds the derivative-order analysis.
- Merged remote commit `6e91830` (independent verifier coverage audit) and pushed merge commit `af2c95b` to `origin/main` of `MatthewUtzig/navier-stokes`.
- The repository was clean and tracking `origin/main` after the push.

## Verification limitations

- `git diff --check` passed for the documentation change.
- `ns-cert-verifier` tests could not run: `pytest` and `python-flint` are absent from the x48 system Python. `unittest discover` failed at import because tests depend on pytest. No actual certificate bytes are present in the Navier–Stokes repository.
- Do not report the external certificate as verified. The verifier audit in `INDEPENDENT_VERIFIER_AUDIT.md` remains a static audit only.

## Fleet / Moana status

- x48 candidate `ip-10-75-48-125` is online and contains `/home/ubuntu/navier-stokes`, `/home/ubuntu/navier-stokes-upstream`, and `/home/ubuntu/ns-cert-verifier`.
- Online x24 candidates `ip-10-74-16-123` (64 vCPU), `ip-10-74-16-24` (96 vCPU), and `ip-10-74-16-152` (96 vCPU) were reachable.
- `ip-10-74-16-152` has the pinned Kūkülü wrapper, but `kukulu-fleet health` and `workers` fail because `/home/ubuntu/.config/kukulu-fleet/worker.json` is absent. The documented `~/.config/moana-fleet/worker.json` is also absent. The other two x24 candidates showed no Kūkülü/Moana worker config or wrapper.
- The Kūkülü pilot is hash-pinned and should not be bypassed with arbitrary compiler commands or guessed configuration. Restore/confirm the authorized worker configuration and coordinator role before submitting fleet jobs.
- One x24 host and the x48 hub showed unrelated high-CPU/background Git/Python processes during inspection. Do not kill or repurpose them without identifying their owners and task manifests.
- `gary-i8g48` identity/config inspection timed out; `mainpc` is intake-only and does not provide shell execution.

## Next work

1. Restore the correct Moana worker/coordinator configuration on the pinned x24 roster; confirm host identities before dispatch.
2. Obtain the real certificate, exact hash/serialization manifest, and verifier release artifacts.
3. Continue tracing each Appendix B hypothesis to the exact Lean predicate and certificate field.
4. Improve the independent verifier only with Arb-supported outward-rounded operations and tests; avoid unverified interval endpoint comparisons.
5. Run the Lean comparator/build on a properly admitted x24 worker, respecting Moana CPU admission and VPC-only artifact transfer.
6. Keep forced and unforced blow-up claims separate; no result in this handoff establishes an unforced singularity.


## Continuation update — 2026-12-05 07:55 UTC

### Mathematical and repository progress

- Merged PR #1 (`9b258493`): added an exact-rational compact-support interface-jump witness and regression script. The script verifies m=4,6,8 with Fraction arithmetic.
- Merged PR #2 (`ccf9ed7`): extended self-similar derivative/Lp scaling and critical-exponent bookkeeping.
- Merged PR #4 (`727a153`): proved that a nonzero periodic profile with positive critical-norm mass over one similarity period forces divergence of the terminal critical Serrin integral, without requiring a pointwise-in-s lower bound. The p=6, q=4 case is tied to the weak-profile conditions in `lean/Challenge.lean`.
- The shared research fork also now contains the periodic-profile enstrophy balance (merge `d33d76c`) and higher-derivative mixed-norm scaling/regression (merge `2191881`). These are conditional identities and diagnostics, not a completed blow-up proof.
- The canonical fork `main` was fast-forwarded to `2191881` during this continuation. The checkout `/home/ubuntu/navier-stokes-upstream` is the working repository; no upstream `tristanbuckmaster/navier-stokes` source files were changed.

### Validation actually run

On x48, each Python regression was run at low priority pinned to one CPU, followed by byte-compilation and `git diff --check`:

- `research/verify_interface_jump_witness.py` — passed for m=4,6,8.
- `research/check_critical_mixed_norm_scaling.py` — passed.
- `research/check_derivative_mixed_norm_scaling.py` — passed.
- `research/check_periodic_profile_enstrophy_balance.py` — passed for d=2,3,4.
- `research/verify_similarity_chain_rule.py` — passed three manufactured-profile cases.
- `python3 -m py_compile research/*.py` and `git diff --check` — passed.

No full Lean build or external Arb/FLINT certificate replay was run. The certificate is not present in the checkout.

### Fleet / Moana / Kernal

- The live topology audit is recorded in `research/FLEET_EXECUTION_STATUS_20261205.md`.
- x48 has no installed `moana-fleet`/`kukulu-fleet` command, wrapper, or user worker config. x24-01 and x24-02 lack worker config/wrappers. x24-original has pinned release files/wrappers but lacks the required worker configuration; no credentials were synthesized or copied.
- The prior Moana audit records a policy/enrollment mismatch and zero eligible workers. No Moana jobs, compiles, cross-host transfers, or worker process changes were attempted in this continuation. No AI subagent-spawn endpoint was exposed.
- Keep the Moana Kernal as a design roadmap. Exact-rational scripts have not shown a CPU bottleneck; no Zig port or custom assembly is justified. Preserve Python as the reference oracle and require a measured hot loop, deterministic parity tests, signed/hashed artifacts and rollback before any kernel promotion.

### Remaining blockers and next smallest task

1. Restore/confirm the exact authorized worker identity/config and align the enrolled worker policy with the coordinator policy; obtain a fresh authenticated admission snapshot before dispatch.
2. Continue the end-to-end certificate -> Appendix B -> Lean predicates -> profile -> solution audit when the actual certificate, manifest and verifier artifacts are available.
3. Extend the period-averaged profile identities only where the hypotheses and boundary terms are explicitly justified; keep numerical candidates separate from proofs.

This continuation did not run for a full hour. No claim of one-hour execution is made; the fleet admission blocker prevents the requested distributed session, and no background compute was left running.


## Continuation update — 2026-12-05 08:18 UTC

### Mathematical improvements merged to fork main

- PR #14 merged as `16637ca` (merge commit): made the cubic Frobenius contraction identity explicit and expanded exact-rational checks to 19,764 general 2x2/3x3 matrices.
- PR #19 merged as `144fc85` (merge commit; underlying commit `29710e5`): used incompressibility (`tr grad W = 0`) and the symmetric/skew decomposition to prove the sharp 3D matrix estimate `|C(A)| <= ||A||_F^3/sqrt(6)`. Equality is attained at `diag(2,-1,-1)`. This strengthens the periodic-profile necessary condition to `avg(sigma G) >= sqrt(6) * (nu avg(D) + avg(G)/4)` under the documented smoothness, decay and periodicity hypotheses.
- PR #18 was concurrently merged by another research branch as `6ba41bc`, adding the strain-superlevel layer-cake necessary bound and homogeneous-tail dilation coefficients.
- PR #22 merged the bridge from the layer-cake principal-strain cap to a global Frobenius-gradient essential-supremum cap. It remains conditional on a true global cap including tails.

### Validation

- `research/check_weighted_strain_threshold.py`: 19,764 general matrices and 5,103 trace-free 3x3 matrices passed exact-rational checks, including sharpness equality.
- `research/check_periodic_profile_enstrophy_balance.py`: exact-rational drift coefficients passed for d=2,3,4.
- `research/check_vorticity_profile_balance.py`: exact-rational curl/transport coefficient checks passed.
- `research/check_strain_superlevel_layercake.py`: exact threshold-excess, layer-cake and superlevel-mass checks passed.
- `research/check_homogeneous_tail_dilation_coefficients.py`: exact-rational tail coefficients and endpoint rejection passed.
- Python byte-compilation and `git diff --check` passed for the changed artifacts.
- No profile existence, stability, certificate replay, or unforced blow-up theorem has been established.

### Fleet and execution status

- Active x48 research hub: `ip-10-75-48-125`, checkout `/home/ubuntu/navier-stokes-upstream`, fork `MatthewUtzig/navier-stokes`, upstream `tristanbuckmaster/navier-stokes`.
- The three currently reachable x24 candidates are `ip-10-74-16-123`, `ip-10-74-16-24`, and `ip-10-74-16-152`. Their canonical pinned worker identities are not proven by these aliases. A fourth x24 compute worker is not presently identified among the reachable devices.
- `ip-10-74-16-123` was relatively lightly loaded (load average ~1.3) but has no Moana worker config or Kūkülü wrapper. `ip-10-74-16-24` was moderately loaded (load ~3.3) and running a high-CPU Git prune. `ip-10-74-16-152` was heavily loaded (load ~34) with concurrent Git fetch/index-pack/prune activity; Kūkülü wrapper exists but health/workers both fail because `~/.config/kukulu-fleet/worker.json` is missing. All three lack `~/.config/moana-fleet/worker.json`.
- No jobs were submitted, no credentials/configuration were invented, and no existing processes were killed. No verified Moana coordinator endpoint, worker admission snapshot, or subagent-spawn endpoint is available. No cross-host artifact transfer was attempted.
- Kūkülü pilot remains hash-pinned; do not bypass its allowlist. No Zig conversion is justified for the exact-rational Python checks, which are not the measured CPU bottleneck. Treat Moana Kernal as a future modular research-runtime design, not a self-modifying OS kernel.

### Next research steps

1. Obtain the actual numerical profile certificate, canonical serialization/hash manifest and verifier artifacts; reproduce outward-rounded Arb/FLINT bounds.
2. Independently derive and verify the discretely self-similar profile equations and the transition from approximate profile to exact solution.
3. Use the new sharp trace-free cubic bound and layer-cake superlevel estimate to construct certificate-ready observables, with rigorous spatial-tail enclosures.
4. Restore authorized Moana worker enrollment and prove the pinned x24 identities before any distributed work.

This continuation did not run for a full hour. No claim of one-hour execution is made. No unattended research process was left running.


### Post-merge continuation — 2026-12-05 08:20 UTC

- PR #22 merged as `52685c3`; the gradient-cap bridge is now in fork main.
- A concurrent PR #24 was merged as `c7ca593`, adding the logarithmic homogeneous-tail endpoint audit. Its exact-rational regression `research/check_logarithmic_tail_endpoint.py` passed for dimensions 1–4 and the annular coefficient check.
- The session log itself was pushed to fork main in commit `a7dadeb`. Latest fork main at this check: `a7dadeb`.


### Concurrent research merge — 2026-12-05 08:22 UTC

- Concurrent PR #23 merged upstream-to-fork as `ff7a81e`, adding `SHARP_STRAIN_SUPERLEVEL_MASS_BOUND.md` and its exact-rational checker. `research/check_sharp_strain_superlevel_mass.py` passed: sharp first-moment tail inequality and exact two-point extremizers.
- A concurrent update raced with the handoff push; it was reconciled by fetching `fork/main`, merging the remote commit, and pushing merge commit `c9661b7`. No force push was used. Fork main is synchronized at `c9661b7`; the local tree is clean.
