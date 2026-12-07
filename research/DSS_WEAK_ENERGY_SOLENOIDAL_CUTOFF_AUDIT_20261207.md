# Solenoidal cutoff audit for the weak-DSS (L^2) energy bridge

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_ZERO_TAIL_EXCLUSION_VIA_WEAK_MILD_ROUTE_20261207.md`  
**Status:** correction and technical estimate plan; not a completed weak energy proof.

## 1. Essential correction

The weak-profile equation is tested only against compactly supported divergence-free vector fields. The naive test (chi_R W) is not divergence-free:
[
\nabla\cdot(\chi_R W)=\nabla\chi_R\cdot W.
]
Therefore one cannot insert (chi_R W) directly into the weak formulation and simply discard the pressure. The energy bridge must use either a reconstructed pressure with a proved boundary estimate, or a divergence correction. The latter is the cleaner route.

## 2. Bogovskii correction

Choose radial (chi_R) with (chi_R=1) on (B_R), (chi_R=0) outside (B_{2R}), and (|\nabla^j\chi_R|\le C_jR^{-j}). Let
[
g_R=\nabla\chi_R\cdot W.
]
Since (W) is divergence-free and (chi_R W) is compactly supported, (int g_R=0). On the annulus (A_R=B_{2R}\setminus\overline{B_R}), take a Bogovskii right inverse (mathcal B_R) with
[
\nabla\cdotmathcal B_R g_R=g_R,qquad
\|\mathcal B_Rg_R\|_2\le CR\|g_R\|_2,qquad
\|\nablamathcal B_Rg_R\|_2\le C\|g_R\|_2.
]
Then
[
\varphi_R=\chi_R W-\mathcal B_Rg_R
]
is compactly supported and divergence-free. Moreover,
[
\|g_R\|_2\le CR^{-1}\|W\|_{L^2(A_R)},quad
\|\mathcal B_Rg_R\|_2\le C\|W\|_{L^2(A_R)},quad
\|\nabla\mathcal B_Rg_R\|_2\le CR^{-1}\|W\|_{L^2(A_R)}.
]
Thus the correction itself tends to zero in (L^2) as (R\to\infty), and its gradient is smaller by another factor (R^{-1}).

## 3. The drift term is the delicate term

For the uncorrected cutoff, integration by parts gives
[
\int (y\cdot\nabla W)\cdot(\chi_R W)
=-\frac32\int\chi_R|W|^2
-\frac12\int(y\cdot\nabla\chi_R)|W|^2.
]
The last term tends to zero because (|y\cdot\nabla\chi_R|\le C) and (W\in L^2).

For the correction, do not estimate (y\nabla W) directly against (mathcal B_Rg_R), which loses a factor (R). Instead integrate by parts:
[
\int(y\cdot\nabla W)\cdot(\mathcal B_Rg_R)
=-\int W\cdot\big(3\mathcal B_Rg_R+y\cdot\nabla(\mathcal B_Rg_R)\big).
]
The correction is supported on (A_R), and
[
\|y\cdot\nabla(\mathcal B_Rg_R)\|_{L^2(A_R)}
\le CR\|\nabla\mathcal B_Rg_R\|_2
\le C\|W\|_{L^2(A_R)}.
]
Consequently the correction contribution is bounded by (C\|W\|_{L^2(A_R)}^2\to0). This is the key scale cancellation needed for the drift term.

## 4. Remaining limit checks

- Time-mollify (W) on a compact similarity-time interval before using (arphi_R), then pass the mollification parameter to zero using the local time derivative supplied by the weak equation.
- Verify the Bogovskii correction is measurable in time and its time derivative is not needed (the test may be frozen at a.e. time only after a valid time-regularization argument).
- The viscous term converges using (
abla W\in L^2) and the correction gradient estimate.
- The nonlinear term is controlled using ((W\cdot\nabla)W\in L^2), obtained from (W\in L^6), (
abla W\in L^2\cap L^6) a.e., and the (L^2_sL^2_y) Hessian bound. The self-interaction with (W) cancels by divergence-free integration by parts.
- Pressure vanishes against (arphi_R), but only after the corrected test has been shown to lie in the admissible solenoidal test class.

If these limits are justified, the global (L^2) energy inequality (2) in the parent note follows. Until then, the energy propagation and the resulting ESS bridge remain conditional.
