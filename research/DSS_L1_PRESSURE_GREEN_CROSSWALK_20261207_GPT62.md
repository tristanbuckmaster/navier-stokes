# Crosswalk: l=1 pressure Green and finite-energy dipole work

Date: 2026-12-07

## Important novelty correction

The two adjacent notes

- `DSS_L1_CANONICAL_PRESSURE_GREEN_MOMENT_20261207_GPT62.md`
- `DSS_L1_FINITE_ENERGY_PRESSURE_DIPOLE_CANCELLATION_20261207_GPT62.md`

are useful standalone derivations and have exact-rational regression scripts, but their central mathematical claims are **not new to this repository**. They substantially overlap the earlier, more complete result:

- `NS-50_GLOBAL_FINITE_ENERGY_PRESSURE_DIPOLE_MATCHING_20261207.md`, especially Sections 2 and 4.

NS-50 already contains the canonical l=1 Green representation, global pressure dipole moment, the finite-energy zero-dipole theorem under weighted absolute integrability, and the finite-energy matching debt for a DSS core. It also records the stress-flux identity and limitations. Its source convention is (-\Delta p=F); the new scalar Green note uses \(\Delta q=h\), so their signs are opposite by definition.

The new notes should therefore be classified as **independent rederivation / regression consolidation**, not a new theorem or a new blow-up advance. Their value is the explicit derivative formula for the l=1 Green kernel and a short separate cutoff regression.

## Remaining genuinely open obligation

The unresolved step is still the one stated by NS-50: establish the actual profile's differentiated solenoidal source tail and weighted radial integrability, compute its partial core moment, and prove that the finite-energy outer transition pays the opposite moment. Finite energy alone gives \(W_iW_j\in L^1\); it does not establish the weighted source condition or a quantitative bound on the outer Green tail.

Do not count the two new derivations as independent evidence for the same lemma. Prefer NS-50 as the canonical repository reference until a strictly stronger estimate is proved.

## Verification

- `check_dss_l1_pressure_green_moment.py`: exact-rational coefficient check.
- `check_dss_l1_pressure_dipole_cancellation.py`: angular normalization and cutoff scaling check.
- `test_ns50_global_finite_energy_pressure_dipole.py`: existing repository regression for the stronger global matching theorem.
