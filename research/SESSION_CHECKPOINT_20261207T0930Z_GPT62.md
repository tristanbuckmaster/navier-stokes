# Research checkpoint — 2026-12-07 09:30 UTC

## Scope and safety

- Objective remains unforced classical 3D Navier–Stokes from smooth divergence-free finite-energy data.
- Active research checkout: `/home/ubuntu/navier-stokes-upstream`.
- Active branch at checkpoint: `research/dss-toroidal-pressure-cutoff-20261207-gpt62`.
- This branch is a research child in the shared checkout; this session did not change or replace `research/MASTER_PROMPT.md`.
- Existing dirty README and unrelated untracked research artifacts were preserved. Only explicitly named files were staged/committed.
- No merge to main, PR creation, or upstream author-repository publication was performed.

## Mathematical increment

Added `DSS_AXISYMMETRIC_PRESSURE_MONOPOLE_QUADRUPOLE_20261207_GPT62.md` and its exact-rational regression checker.

For a smooth axisymmetric degree -1 divergence-free field
`U=r^-1(h e_r+f e_theta+g e_phi)`, with `mu=cos(theta)`, `s=sqrt(1-mu^2)`, and `h=(s f)'`, the source `div((U dot grad)U)=r^-4 B(mu)` has exact Legendre coefficients
`b0 = 1/2 int[-1,1] (h^2+s f h'+f^2+g^2) dmu`,
and
`b2 = 5/2 int[-1,1] [(h^2+s f h'+f^2+g^2)P2 - 3 mu((1-mu^2) f f' + mu g^2)] dmu`.
For `q=r^-2 sum Q_l P_l`, the pressure coefficients are `Q0=-b0/2` and `Q2=b2/4`. The l=1 source coefficient vanishes by the separate divergence-free homogeneous-tail identity; interior harmonic pressure and nonhomogeneous remainders remain separate.

Regression results on Lanai2 (auxiliary verification host, not an admitted X24):
- Pure swirl `g=s, f=h=0`: `b0=2/3`, `b2=-8/3`, `Q0=-1/3`, `Q2=-2/3`, reproducing `q=-r^-2 cos^2(theta)`.
- Smooth meridional family `F=(1-mu^2)(1+mu)`, `f=s(1+mu)`, `h=F'`, `g=0`: exact rational `b0=4/5`, `b2=40/7`.
- Divergence and pole endpoint constraints checked exactly.
- Command: `python3 /tmp/check_dss_axisymmetric_pressure_monopole_quadrupole_20261207.py`.
- Result: PASS.

## Git publication

- Commit: `768c7938af66bbdf81efdb698d69dbe5f0b01846`
- Message: `research: derive axisymmetric pressure l0 and l2 coefficients`
- Pushed to fork branch `research/dss-toroidal-pressure-cutoff-20261207-gpt62`.
- `git ls-remote` matched the pushed commit.
- The separate angular cutoff identity commit `fe84d64d` was also pushed. Subsequent source inspection found that its central angular identity duplicates the already existing `DSS_HOMOGENEOUS_PRESSURE_DIPOLE_UNIVERSAL_ANGULAR_FORM_20261207_GPT62.md`; do not count that as a novel mathematical result. The subsequent parity audit correctly records that homogeneity alone does not imply antipodal parity.

## Infrastructure / Moana decision

Fresh observations:
- X48: load around 49-54, root filesystem 93% used with about 6.9 GiB free; numerous long-running Git pack/prune/fetch operations. No new solver/build workload launched.
- Canonical X24 `ip-10-74-16-72`: root filesystem 100% used (earlier sample showed about 143 MiB free), load around 16-21, extensive concurrent Git activity. No writes or new compute launched there.
- Two other canonical X24 registrations were offline at the device-list snapshot.
- Lanai2 is an auxiliary host, not a substitute for a canonical X24 worker.
- Moana design and preflight remain fail-closed. No fresh signed worker identity, fenced lease, private-route/transfer-cost attestation, or trusted control-plane signature verification was obtained.
- No worker dispatch, bulk transfer, or subagent spawn was performed. This interface exposes no subagent-spawn action.
- The Moana Kernel remains a user-space plugin/runtime design; no arbitrary runtime code mutation or OS-kernel module was attempted.
- Python-to-Zig conversion was not justified: no measured Python hotspot was profiled, and current bottlenecks are concurrent Git operations and disk pressure.

## Current mathematical status

The axisymmetric pressure coefficients are exact identities for homogeneous tails, not a candidate-profile construction. They do not establish finite-energy initial data, a DSS solution, stability, or blow-up. The highest-value next task is to extract the full phase-dependent leading angular profile from an actual certificate/profile artifact and evaluate these coefficients before Floquet averaging. The Alpöge–Buckmaster certificate and independent Arb/FLINT verifier remain the key external artifacts to obtain and audit.

## Next actions

1. Preserve resource hold until X48 disk/load and X24 storage/CPU contention recover.
2. Reconcile the current axisymmetric formulas with the candidate's full leading profile, including all meridional/toroidal components and cross effects.
3. Continue the Alpöge–Buckmaster paper/Lean/certificate correspondence audit; do not equate a Lean weak-profile statement with the paper's quantitative blow-up rate.
4. Keep Moana dispatch disabled until signed identity, lease, route/cost and fresh resource evidence pass the pinned four-worker policy.
