# Navier–Stokes research session — 2026-12-05 08:24 UTC

## Scope and control plane
- Continued on the X48 research hub ip-10-75-48-125 at /home/ubuntu/navier-stokes.
- Current branch: research/optimized-strain-excess-hierarchy-20261205.
- Origin: https://github.com/MatthewUtzig/navier-stokes; upstream: https://github.com/tristanbuckmaster/navier-stokes.
- The working tree contained multiple modified research files and untracked files from concurrent work. Those files were not staged, overwritten, or cleaned.

## Mathematical improvement published
- Commit c50e9b3 — research: sharpen real-order strain moment closure.
- Added research/SHARP_SYMMETRIC_SKEW_REAL_ORDER_CLOSURE.md and research/check_sharp_symmetric_skew_real_order_closure.py.
- Starting from trace-free strain S, skew part K, and s=|S|_F^2, k=|K|_F^2, t=s+k=|grad W|_F^2, optimize s^a k at s/t=a/(a+1), where a=(q+1)/2.
- Improved pointwise factor: C_q=4/(q+3) [2(q+1)/(3(q+3))]^((q+1)/2).
- This sharpens the generic real-order moment closure constant without changing the profile hypotheses or exponents. It remains a conditional necessary profile estimate, not a profile construction or blow-up theorem.
- The q=3 endpoint gives C_3=32/243, with the X_* factor removed; combined with the sharp Sobolev constant this gives 512/(6561 pi^4) Y_*^6 on the right.
- Validation: the new checker passed; git diff --check passed for the two added files.
- Push succeeded to origin/research/optimized-strain-excess-hierarchy-20261205. This is a fork feature-branch push, not a merge into upstream main.

## Fleet state and resource discipline
- Online and verified by current Desktop Commander inventory: X48 ip-10-75-48-125; three ARM64 X24 candidates ip-10-74-16-123, ip-10-74-16-24, ip-10-74-16-152.
- Fourth designated X24 worker was not positively identified. Do not treat lanai2, mainpc, or another host as a worker without canonical identity confirmation.
- Current sampled loads (load average; CPUs): X24 10.74.16.123 1.37/64; X24 10.74.16.24 12.07/96; X24 10.74.16.152 34.94/96; X48 10.75.48.125 36.51/64.
- X24-24 and X24-152 and X48 showed concurrent Git/Python work. No new CPU-heavy run was started.
- Moana/Kukulu commands were not on PATH on X48; expected shared tracker path /mnt/voltmp/moana-tracker-20261117/moana was absent in the inspected X24 session. Prior fleet readiness note documents missing authenticated worker config and inactive services.
- No fresh signed Moana worker roster/admission, fenced scheduler lease, verified scratch mount, or VPC-only transfer evidence was available. No jobs were dispatched and no cross-host copy/SSH/rsync was attempted.
- No subagent-spawn action exists in the currently exposed tool catalogue. Do not emulate subagents with unleased background processes.

## Moana Kernal
- Do not edit or replace a hash-pinned Moana runtime or install runtime code while the authenticated coordinator/worker state is unavailable.
- The current safe next step is a read-only identity/protocol reconciliation on the canonical coordinator, followed by authenticated provisioning and signed admission. Runtime changes should be versioned, reversible, source-pinned and tested before deployment.
- Zig/Python interop or Graviton assembly is not justified by current measurements: this mathematical checker completed quickly and no research process was shown saturating CPU. Keep Python as the iteration layer; port only measured hot kernels with equivalence tests.

## Next mathematical target
- Continue auditing the self-similar profile identity chain, pressure/cutoff/decay terms and the external certificate dependency.
- For the new q-moment family, compare the optimized C_q profile constraints across q and determine whether any order yields a genuinely stronger exclusion for a validated candidate certificate.
- Keep the original unforced PDE target distinct from forced or averaged models.

## Time accounting
This session has not completed the requested one-hour continuous research interval. Do not report an hour completed.
