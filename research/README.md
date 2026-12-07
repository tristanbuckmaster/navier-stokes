

### 2026-12-07 degree-minus-one angular solenoidality correction

- `DSS_ANGULAR_SOLENOIDAL_CUBIC_ERRATUM_20261207.md` corrects the spherical divergence constraint for a homogeneous inverse-radius field: div_S B=-a, not zero when the radial component a is nonzero. It derives the corrected pressure mean, integrated energy identity and nonnegative cubic spectral budget; the l=1 equality case fails the full tangential equation. The stationary homogeneous-tail hypothesis is essential and is not automatic for a time-periodic DSS profile.
- Regression: `check_dss_angular_solenoidal_erratum_20261207.py`; exact-rational P1/P2, pressure, cubic-budget and l=1 residual checks. No angular PDE solution, profile certificate or blow-up theorem is claimed.
