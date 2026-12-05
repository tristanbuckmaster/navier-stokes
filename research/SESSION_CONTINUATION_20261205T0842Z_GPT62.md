# Research continuation — 2026-12-05 08:42 UTC

## Mathematical work
- Added `research/UNIFORM_ENSTROPHY_BARRIER_EXACT_CHECK.md` and `research/check_uniform_enstrophy_barrier.py`.
- The companion checks the weighted AM-GM inequality behind the uniform DSS enstrophy barrier on 900 exact-rational inputs, the derivative sign/unique optimizer on 30 cases, the Sobolev/strain constant algebra, and the similarity-time integrability exponent.
- Validation: `python3 -B research/check_uniform_enstrophy_barrier.py` passed. `git diff --check` passed for the new files.
- The checker explicitly does not verify a PDE profile, the analytical decay hypotheses, the missing numerical certificate, or a blow-up theorem.

## Git
- Committed and pushed only the two new files to origin branch `research/optimized-strain-excess-hierarchy-20261205`.
- Commit: `8ff5ae7` — `research: add exact checks for uniform enstrophy barrier`.
- Existing concurrent modifications and untracked research files were not staged, changed, or included in the commit.
- No merge to main was attempted because the branch has concurrent uncommitted research owned by other work.

## Fleet and Moana
- x48 hub `ip-10-75-48-125` is online; checkout `/home/ubuntu/navier-stokes`.
- x24 candidates currently reachable as `ip-10-74-16-152`, `ip-10-74-16-123`, and `ip-10-74-16-24`; canonical x24 role identities are not authenticated by this observation.
- `ip-10-74-16-152` has only `coordinator-ca.crt` under `~/.config/kukulu-fleet`; worker.json/token not present.
- `ip-10-74-16-123` and `ip-10-74-16-24` have no `~/.config/kukulu-fleet` directory.
- `lanai2` is online but is not established as one of the four canonical x24 compute workers and has no confirmed worker config.
- Earlier Moana readiness notes report four active leases against a two-job research cap. No fresh signed admission snapshot or private-VPC route proof was available in this pass.
- A Git pack/repack process was active on `ip-10-74-16-24`; no additional work was dispatched there.
- No x24 jobs, compiler jobs, cross-host transfers, or direct SSH/rsync copies were started. No credentials or identity mappings were fabricated.
- No available subagent-spawn tool was exposed; authenticated Moana/Kukulu remains the intended delegation mechanism.

## Runtime decisions
- No Python workload was observed saturating a CPU. No Python-to-Zig port, assembly, or kernel swap work is justified yet.
- No build was run; compiler invocations remain subject to the canonical MauiMake queue.
- This pass has not satisfied the requested one-hour work interval. Do not report it as complete.

## Next steps
1. Restore canonical signed Moana/Kukulu worker enrollment and identity mapping for all four x24 roles.
2. Verify VPC-only transfer path, resource/pressure admission, scratch persistence, active leases, and scheduler fencing before delegation.
3. Continue the unforced DSS profile audit: obtain the actual profile certificate and independent interval verifier, then reconcile paper, certificate, and Lean statements.
4. Expand the exact checker only where a concrete analytical inequality or certificate obligation is identified; do not mistake regression tests for proof.
