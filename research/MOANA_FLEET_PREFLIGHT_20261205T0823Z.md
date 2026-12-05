# Navier–Stokes fleet preflight — 2026-12-05 08:23 UTC

## Hub and repository
- Designated x48 hub confirmed from the existing fleet handoff: `ip-10-75-48-125`, ARM64, 64 CPUs reported.
- Active repository: `/home/ubuntu/navier-stokes`.
- Origin: `MatthewUtzig/navier-stokes`; upstream: `tristanbuckmaster/navier-stokes`.
- Current research branch: `research/optimized-strain-excess-hierarchy-20261205`.
- Two improvements from this work block were pushed to origin: `be8c371` (cap-free derivation clarification for the quadratic moment closure) and `8a39923` (cubic moment/Sobolev closure).

## Worker candidates observed online
| Host alias | Architecture | CPUs reported in prior host inventory | Current load average | Admission |
|---|---:|---:|---:|---|
| `ip-10-74-16-152` | ARM64 | 96 | ~34.8 | Not admitted |
| `ip-10-74-16-123` | ARM64 | 64 | ~1.2 | Not admitted |
| `ip-10-74-16-24` | ARM64 | 96 | ~10.0 | Not admitted |

The canonical x24 spare names/roles were not proved from the current aliases. The fourth requested x24 worker was not positively identified. `lanai2` is online but x86-64 and is not established as a designated x24 compute worker.

## Moana/Kūkulu gate
- Existing inspection on `ip-10-74-16-152` found Moana release files and Kukulu wrappers but no `~/.config/kukulu-fleet/worker.json`; the config directory contained only a coordinator CA certificate.
- No worker config was found on `ip-10-74-16-123` or `ip-10-74-16-24`.
- The x48 hub did not expose a verified coordinator/worker admission configuration during this check.
- No current signed worker-admission snapshot, authenticated lease, persistent scratch mount, or validated VPC-only transfer route was established.
- No subagent-spawn action is exposed in the available remote tool catalogue.
- No worker job was dispatched and no cross-host data transfer was attempted. This avoids bypassing Moana/Kūkulu admission and avoids assuming private-network routing without evidence.

## Research work and tests
- Clarified the optimized quadratic strain-excess moment derivation using a truncated threshold integral. This avoids an unnecessary global strain-cap hypothesis.
- Added the cubic strain-excess moment lower bound
  `avg ∫ (lambda_max(S)-1/4)_+^3 |Omega|^2 >= nu^3 A^3/B^2`
  and closed it with L5 Sobolev interpolation to obtain a necessary profile constraint involving `X_*^(1/2) Y_*^(9/2)`.
- Passed:
  - `python3 research/check_cubic_strain_moment_closure.py`
  - `python3 research/check_sobolev_strain_moment_closure.py`
  - `python3 research/check_periodic_profile_strain_excess_moment_hierarchy.py`
  - `git diff --check`
- Both research commits were pushed to the feature branch; they were not merged into the upstream repository's default branch.

## Safety and next steps
1. Keep x48 as the research hub.
2. Restore authenticated Moana coordinator state and provision worker configs through the documented signed enrollment flow.
3. Recheck host identity, resource pressure, scratch mount, queue agreement, and VPC-only route evidence before synchronization or numerical dispatch.
4. Keep current parallel edits in other research files untouched.
5. Next mathematical target: derive a general cap-free q-moment/Sobolev closure family and compare whether any member improves the q=2/q=3 necessary constraints for the profile class.
