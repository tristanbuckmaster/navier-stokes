# Exact small-divisor criterion for irrational-rotation DSS pressure-value regularity

Date: 2026-12-07. Evidence: R1 necessary-and-sufficient scalar multiplier criterion; R2 algebraic/high-precision regression.

## Setup

Let the spatial monodromy be a rotation about a fixed axis by angle `2 pi rho`, where `rho` is irrational. On spherical harmonics `Y_l^m`, `-l<=m<=l`, the Floquet frequencies are

`lambda_(n,m) = omega_1 (n + m rho)`, `omega_1=2 pi/P`.

Consider `Q''-(2l+1)Q'=-H`. The only exact zero frequency is `m=n=0`; compatibility forces its source coefficient to vanish and the constant gauge is fixed by setting `Q_(0,0)=0`.

For `l>=1`, define the finite-scale small divisor

`D_l(rho) = min_{1<=m<=l} ||m rho||_(R/Z)`,

where `||x||` is distance to the nearest integer. Since `rho` is irrational, `D_l>0`; also `D_l<=1/2`.

## Exact operator norm

For angular gain `sigma` (real), the exact scalar multiplier norm from `L2_F H^s` to `L2_F H^(s+sigma)` is

`C_sigma(rho) = max{ 1/[omega_1 sqrt(1+omega_1^2)], sup_(l>=1) (1+l(l+1))^(sigma/2) / [omega_1 D_l sqrt((2l+1)^2 + omega_1^2 D_l^2)] }`.

Reason: for fixed `(l,m)`, the pressure-value multiplier is strictly decreasing in `|lambda|`; the smallest nonzero frequency is `omega_1 ||m rho||`. The minimum over `1<=|m|<=l` is `omega_1 D_l`. The `m=0` nonzero temporal frequencies have minimum `omega_1`, which is no smaller because `D_l<=1/2`.

Since `D_l<=1/2` and `sqrt((2l+1)^2+omega_1^2 D_l^2)` is comparable to `l+1` with constants depending only on `omega_1`, finiteness is equivalent to

`sup_(l>=1) (1+l)^(sigma-1) / D_l(rho) < infinity`.

This is a necessary-and-sufficient arithmetic criterion, not merely a sufficient Diophantine estimate.

## Consequences

1. **No positive angular gain for any irrational rotation.** Dirichlet's pigeonhole theorem gives `D_l<=1/(l+1)`. Therefore `(1+l)^(sigma-1)/D_l >= c (1+l)^sigma`; this diverges for every `sigma>0`. Thus the pressure value resolvent cannot map `H^s` to `H^(s+sigma)` for any positive `sigma` under an irrational rotation.
2. **Zero-loss criterion.** For `sigma=0`, the norm is finite exactly when `inf_l l D_l(rho)>0`, which is the badly-approximable condition. This recovers the `tau=1` Diophantine endpoint in NS-53.
3. **Diophantine loss.** If `||m rho||>=c m^(-tau)` for all `m>=1`, then `D_l>=c l^(-tau)` and the criterion gives boundedness whenever `sigma<=1-tau`. For `tau>1`, this is a negative Sobolev shift.
4. **Liouville rotations.** If `rho` is Liouville, its small divisors beat every power along a subsequence, so no fixed finite negative angular shift is sufficient for this scalar pressure-value resolvent.

## Golden-ratio example

Take `rho=(sqrt(5)-1)/2`. Let `n` be a nearest integer to `m rho`; then `0<=n<=m`. The algebraic norm

`(m rho-n)(m rho'-n) = n^2 + mn - m^2`,

where `rho'=-(1+sqrt(5))/2`, is a nonzero integer. Also `|m rho'-n|=m(1+sqrt(5))/2+n < 3m`. Hence

`||m rho|| >= 1/(3m)`.

Together with Dirichlet's upper bound, this proves the golden ratio is badly approximable. Therefore its pressure-value resolvent is bounded `H^s -> H^s`, but has no positive angular gain.

## Relation to rational twists

NS-58 is genuinely different. For rational `rho=p/q`, exact invariant modes occur and must be removed by compatibility; all remaining frequencies have the fixed gap `omega_1/q`, restoring a full one-derivative gain. For irrational `rho`, there are no nontrivial exact resonances, but arbitrarily small nonzero frequencies force the small-divisor loss above.

## Validation and limitations

Run `python3 -B research/test_ns59_irrational_rotation_small_divisor.py`. The checker verifies the golden-ratio algebraic norm is nonzero for finite ranges, high-precision values of `D_l`, Dirichlet finite-scale behavior, and the predicted multiplier scaling. The all-scale conclusions follow from the analytic algebraic-norm and pigeonhole arguments, not from finite numerical samples.

This is an exact scalar Floquet-resolvent characterization. It does not show that an actual Navier–Stokes candidate has irrational monodromy, that its nonlinear source has the required Sobolev regularity, or that a DSS profile or blow-up solution exists.
