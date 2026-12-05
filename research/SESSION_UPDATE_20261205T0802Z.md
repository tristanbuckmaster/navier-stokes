# Session update — 2026-12-05 08:02 UTC

## Mathematical work
- Added an exact-rational audit of the quintic radial cutoff used in the localized self-similar energy identity. The transition interval contributes 181/462, but the unit plateau contributes an additional 1; therefore integral chi^2 = 643/462. Integration by parts gives integral rho (chi^2)' = -643/462, with no factor of two.
- Added a second conditional result: for a uniform critical tail W(s,r theta)=r^-1 A(s,theta)+o(r^-1), the leading truncated energy coefficient and dilation-flux coefficient are equal and opposite. Thus the two order-R drift terms in the localized identity cancel at leading order. The next-order remainder, pressure, convection and diffusion still require analysis.
- Added exact standard-library Fraction checkers for both results.

## Validation and publication
- Ran all tracked research/check_*.py scripts in this branch: all passed.
- Python byte-compilation passed for all tracked check scripts.
- Pushed the branch to the MatthewUtzig fork; latest published branch head at this update: 6fc062dba6698e6ccad291d7a1c548458ed13c00.
- Upstream PR #11 is open: https://github.com/tristanbuckmaster/navier-stokes/pull/11. GitHub reports no CI checks and mergeability UNKNOWN; no upstream merge claimed.

## Fleet / execution constraints
- Four candidate x24 hosts are online and ARM64: ip-10-74-16-152 (96 vCPU), ip-10-75-48-125 (64), ip-10-74-16-123 (64), ip-10-74-16-24 (96). The X48 hub candidate gary-i8g48 is ARM64, 192 vCPU.
- Moana/Kukulu wrappers are installed on X48 and ip-10-74-16-152 only. The required ~/.config/kukulu-fleet/worker.json is absent on both; the other three x24 candidates have no wrapper/config. The X48 Moana health/status calls timed out. Do not synthesize worker identity, token, policy pins or credentials.
- X48 local Moana policy requests one CPU slot, one job, 8 GiB memory, 900 s wall time and requires /mnt/voltmp scratch; this is a conservative admission profile, not authorization to dispatch without valid coordinator/worker enrollment.
- No Moana jobs or Kukulu builds were submitted; no direct build bypassed Kukulu. Existing processes and uncommitted work from other agents were left untouched.

## Next decisive steps
1. Restore/enroll the documented Moana worker configuration through the canonical x24 coordinator/control plane.
2. Have Kukulu/Moana admit bounded jobs on the four x24 hosts over the private VPC, keeping X48 as the hub and avoiding cross-AZ/public egress.
3. Continue auditing the self-similar profile theorem, with emphasis on next-order cutoff flux and the initial-data/finite-energy hypotheses.
4. Recheck PR #11 after independent review/CI; do not equate an open PR with an upstream merge.
