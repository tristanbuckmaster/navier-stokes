# Research session handoff — 2026-12-05 08:18 UTC

## Scope
Continued the unforced 3D Navier–Stokes periodic-profile research on x48 host `ip-10-75-48-125`, checkout `/home/ubuntu/navier-stokes`.

## Mathematical improvements published
1. `469118c` — `research: correct superlevel mass probability bound`
   - Added an independent audit of the probability estimate derived from the strain-excess moment hierarchy.
   - Correct implication: if 0<=X<=1, P=mu{X>1-eta}, alpha=(1-eta)^q, and E[X^q]>=L, then P>=max(0,(L-alpha)/(1-alpha)).
   - Recorded the q=2 and q=3 exact examples r=9/10, eta=1/2: 11/15 and 23/35 respectively.
   - Added exact-rational regression tests.

2. `0be2419` — `research: optimize superlevel bound at second moment`
   - Proved the lower-bound function F(q) is non-increasing for all real q>=2:
     F'(q)=(1-r)*(-1+(1+bq)*a^q)/(1-a^q)^2 <= 0, where a=1-eta and b=-log(a).
   - Therefore q=2 gives the strongest lower bound for this particular superlevel-mass estimate; higher moments may still be useful for other conclusions.
   - Extended exact-rational regression coverage over several parameter values and integer q=3..32.

Both commits were pushed to:
`origin/research/strain-superlevel-mass-tight-mixture-20261205`
Repository: `https://github.com/MatthewUtzig/navier-stokes`

## Validation
- `python3 -B research/check_superlevel_mass_bound_correction.py`: passed.
- `git diff --check` on the added research files: passed.
- Commit and remote branch readback should be rechecked before merge into any integration branch.
- These are measure-theoretic conditional profile estimates. They do not construct a Navier–Stokes profile, prove the profile hypotheses, or establish finite-time blow-up.

## Fleet and coordination
- x48 host `ip-10-75-48-125`: ARM64, 64 CPUs; current load average at last sample about 32.6, with concurrent Git fetch/maintenance/pack processes and other research processes. Avoid heavy local workloads.
- Three x24 candidates reachable: `ip-10-74-16-123` (64 CPUs), `ip-10-74-16-24` (96 CPUs), and `ip-10-74-16-152` (96 CPUs). The fourth requested x24 worker was not identified online.
- No Moana CLI or Kukulu fleet wrapper/configuration was available in the x48 user's config paths during this check; the documented worker configuration was absent. Previous readiness note records `kukulu-moana-fleet health` failing with missing worker.json and no authenticated coordinator route.
- No authenticated Moana admission, scheduler lease, signed worker roster, or VPC-only transfer evidence was obtained. Therefore no jobs were dispatched, no Kukulu build was run, and no subagents were spawned. Do not bypass this gate with local parallel compute or direct cross-host copying.
- No Moana tracker status was changed because the canonical tracker/control-plane route was not authenticated in this session.

## Repository hygiene
The main checkout contains unrelated modified research files from concurrent work. Only the two files named above were staged and committed. Other modified files were left untouched. The active branch at publication was `research/strain-superlevel-mass-tight-mixture-20261205`.

## Next actions
1. Restore the documented authenticated Moana/Kukulu worker configuration and verify canonical identity for each x24 worker.
2. Obtain fresh signed health/worker snapshots, scheduler admission and private-VPC path evidence before any delegated compute.
3. Audit the underlying similarity-profile identity and all assumptions feeding the moment hierarchy; independently validate pressure, cutoff, decay, and initial-data matching terms.
4. Reconcile the independent correction note with the in-flight `PERIODIC_PROFILE_STRAIN_EXCESS_SUPERLEVEL_MASS.md` and its checker only after coordinating with its owner; that working file was deliberately not modified.
5. Recheck fork PR and upstream review status. Pushing to the fork is not an upstream merge.

## Time accounting
This interaction has not completed the requested one-hour continuous research window. Do not report one hour completed.
