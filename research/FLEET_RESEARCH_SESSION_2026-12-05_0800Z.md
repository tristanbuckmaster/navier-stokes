# Navier–Stokes fleet research session — 2026-12-05 08:00 UTC

## Mathematical result checked
The x24-152 branch `research/cutoff-profile-energy-identity-20261205` contains commit `dfac9bf` (`research: isolate leading similarity drift cancellation`) with:
- `research/SIMILARITY_DRIFT_FLUX_CANCELLATION.md`
- `research/check_similarity_drift_flux_cancellation.py`

Independent execution passed the exact-rational checker:
- quintic cutoff mass: 643/462
- dilation integral: -643/462
- volume coefficient: -643/1848
- dilation coefficient: +643/1848
- combined leading order-R coefficient: exactly 0

The existing cutoff-energy regression script also passed 2 unittest cases. This establishes an asymptotic bookkeeping identity under the stated uniform critical-tail assumptions; it does not construct a profile, prove blow-up, or disprove blow-up.

Generalization: for dimension d and homogeneous velocity tail r^(-alpha), with beta=d-2alpha>0 and sufficient uniform domination, D_R/E_R -> -beta and the combined similarity drift coefficient is (1-alpha)/2. Thus the leading cancellation is specific to the critical velocity exponent alpha=1. The beta=0 logarithmic endpoint is excluded.

## GitHub state
- The x24 branch is pushed and tracks origin.
- PR #13 is OPEN but reports MERGEABLE=CONFLICTING, no review decision, and no status checks. Do not merge until conflicts are resolved and CI/review are available.
- The x48 hub repository has independent related work on branch `research/periodic-profile-enstrophy-balance-20261205`; its README and two research files have pre-existing uncommitted edits. Those edits were not overwritten or staged.

## Fleet and Moana admission
- x48 hub: ip-10-75-48-125.
- Online x24 candidates: ip-10-74-16-123, ip-10-74-16-24, ip-10-74-16-152.
- ip-10-74-16-152 was already heavily loaded (load average approximately 34 on 96 vCPUs) with many concurrent Git fetch/prune operations; no new CPU-heavy job was dispatched there.
- ip-10-74-16-123 had no local Navier–Stokes Git checkout.
- ip-10-74-16-24 had a different AvenueCo repository checkout and was behind its remote; it was not repurposed.
- The prior Moana admission record documents an X48/X24 coordinator-policy digest mismatch, zero eligible workers, and `dispatch_authorized=false`. The current session did not obtain a fresh signed admission snapshot. Therefore no Moana jobs were enqueued and no worker capacity was claimed. Do not bypass this gate.
- No AI subagent-spawn endpoint was exposed. Moana worker dispatch remains the approved delegation route once a fresh coherent admission snapshot is available.

## Moana Kernal / Zig
No native Zig kernel or runtime swap was attempted. First establish a measurable bottleneck and exact Python oracle, then implement an independently tested Zig backend with overflow-checked exact rational arithmetic and byte-for-byte parity. CPU saturation alone is not evidence that a kernel rewrite is needed.

## Next steps
1. Resolve PR #13 conflicts, run CI, and request independent review before merge.
2. Reconcile X48 coordinator and three X24 worker policy identities; obtain a fresh authenticated capacity snapshot before dispatch.
3. Audit the subleading asymptotic and finite remainder of the full localized profile energy identity, including pressure and diffusion terms.
4. Continue exact rational and symbolic derivations on low-load admitted capacity only.
