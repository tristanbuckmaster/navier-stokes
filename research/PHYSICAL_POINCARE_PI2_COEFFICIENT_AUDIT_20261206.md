# Physical Poincare coefficient audit: restore the torus eigenvalue factor

**Date:** 2026-12-06  
**Status:** exact coefficient correction and regression test; not a PDE theorem.  
**Parent:** moving-torus finite-time spectral-gap bookkeeping.

## Finding

For the unit three-torus with Fourier convention `exp(2 pi i n.z)`, the first nonzero eigenvalue of `-Delta` is `4 pi^2`, not `4`. Thus the mean-free Poincare inequality is

`||grad q||_2^2 >= 4 pi^2 ||q||_2^2`.

For the pullback with `ell(s)=L exp(s/2)`, the integrated mean-free dissipation exponent from `s0` to `s1=s0+T` is

`4 pi^2 nu L^(-2) T (exp(-s0)-exp(-s1))`.

Under `t(s)-t(s0)=T(exp(-s0)-exp(-s))`, this equals the physical-time exponent

`4 pi^2 nu L^(-2) (t(s1)-t(s0))`.

The predecessor bookkeeping script used `4 nu dt/L^2` in both coordinate expressions. Its equality test therefore passed while omitting the common factor `pi^2`. The time-coordinate identity was correct; the spectral coefficient was understated by `pi^2`.

## Exact-rational regression

`check_physical_poincare_pi2.py` encloses `pi^2` by rational bounds

`98696/10000 < pi^2 < 98697/10000`

and checks that the similarity and physical exponent enclosures agree for a rational test grid. The enclosure is derived from Machin's identity and alternating-series bounds for arctangent. A dedicated regression proves that the old coefficient is below the corrected lower enclosure by the missing `pi^2` factor.

## Scope and limitations

- This corrects coefficient bookkeeping only.
- It does not establish that an R^3 profile induces a periodic torus pullback.
- It does not prove a uniform late-similarity-time gap, because the instantaneous physical dissipation rate scales with `exp(-s)` in similarity time.
- It does not establish critical-space control, profile existence, finite-time blow-up, or regularity.
- The rational enclosure avoids binary floating-point evaluation of `pi`.

## Verification

Run:

`python3 research/check_physical_poincare_pi2.py`

Expected output: five PASS lines, followed by the explicit scope statement.
