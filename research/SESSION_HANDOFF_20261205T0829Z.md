# Research handoff — 2026-12-05 08:29 UTC

## Hub and repository
- Working checkout: /home/ubuntu/navier-stokes on ip-10-75-48-125 (ARM64, 64 CPUs).
- Branch: research/optimized-strain-excess-hierarchy-20261205.
- Fork remote: https://github.com/MatthewUtzig/navier-stokes
- Latest published commit: 0bae330 — research: formalize similarity tracking blowup criterion.
- The commit is present on origin at the branch tip.
- Upstream is a separate remote; no upstream merge is claimed.
- The checkout has unrelated concurrent modifications. Do not stage them or reset the worktree.

## Mathematical work published this cycle
1. Existing real-order strain-excess moment hierarchy and continuous-order Sobolev closure were checked:
   - python3 -B research/check_real_order_strain_excess_hierarchy.py passed.
   - The hierarchy is a necessary conditional profile constraint, not a profile construction.
2. Added research/SELF_SIMILAR_TRACKING_BLOWUP_LEMMA.md:
   - Exact similarity scaling identities.
   - Conditional lemma: recurrent nondegenerate profile plus C1-local tracking error tending to zero forces physical gradient blow-up.
   - Distinguishes a sparse-time gradient blow-up argument from the stronger whole-period estimate needed for BKM integral divergence.
   - Records the missing proof obligations for the Alpoge–Buckmaster localization/tracking step.
   - Explains why the tau^(-1/4) global L2-gradient rate is compatible with finite dissipation.
3. Added research/check_self_similar_tracking_scaling.py.
   - python3 -B research/check_self_similar_tracking_scaling.py passed.
   - git diff --check passed for the committed files.
4. Commit 0bae330 was pushed to the fork branch.

## Fleet / Moana admission
- x48 hub candidate ip-10-75-48-125 is reachable, but the live checkout host's canonical fleet role needs reconciliation against the gary-i8g48 registration.
- Reachable ARM64 candidates: ip-10-74-16-123 (64 CPUs), ip-10-74-16-24 (96 CPUs), ip-10-74-16-152 (96 CPUs).
- ip-10-74-16-152 has only coordinator-ca.crt under ~/.config/kukulu-fleet; no worker.json.
- ip-10-74-16-123 and ip-10-74-16-24 have no ~/.config/kukulu-fleet worker configuration.
- lanai2 is x86_64 and not established as a designated x24 worker.
- Canonical x24-01, x24-02, and x24-i8g registrations appear offline in the live inventory.
- No authenticated worker admission, signed roster, scheduler lease, or VPC-only transfer proof was obtained. No worker jobs or cross-host synchronization were launched.
- The x48 candidate load average was about 39 on 64 reported CPUs, with multiple active Git/gh processes. Avoid heavy additional computation until the concurrent activity subsides.
- No subagent-spawn tool is exposed; authenticated Moana/Kukulu admission remains the only supported delegation path.

## Next mathematical tasks
1. Audit the exact localization/perturbation estimates in the unforced discretely self-similar proof against the C1(K) tracking requirement in SELF_SIMILAR_TRACKING_BLOWUP_LEMMA.md.
2. Identify whether the paper proves the needed norm through a Sobolev embedding; do not infer W^{1,infinity} from H2 in 3D.
3. Reconcile the continuous-order strain-excess closure with the underlying averaged enstrophy identity, especially all normalization and periodic-average constants.
4. Determine whether the hierarchy yields any dimensionless obstruction after using divergence-free Fourier identities relating grad-curl, Hessian, and Laplacian norms.
5. Keep all conclusions conditional until the missing numerical certificate and proof dependencies are available.

## Time accounting
This tool session has not yet completed a continuous one-hour research block. Do not report that one hour was completed.
