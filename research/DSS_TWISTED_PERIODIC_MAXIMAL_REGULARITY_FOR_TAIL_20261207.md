# Twisted-periodic maximal regularity for the DSS tail remainder

**Date:** 2026-12-07
**Classification:** conditional L2 regularity theorem; not a profile construction or blow-up theorem.

## 1. Why this matters

The earlier subleading-tail audit could not infer a Laplacian bound by substituting the profile equation into a residual containing an uncontrolled time derivative of a leading coefficient. The log-radius transport construction gives a better leading field: W0=r^-1 V_infinity(log r-s/2,omega) satisfies the linear similarity transport equation exactly. Subtracting this W0 removes the problematic leading time derivative.

## 2. Setup

Assume a smooth DSS profile W satisfies the pointwise envelope and the log-radius tail established in the companion notes. Fix a smooth radial cutoff extension of W0 into the core, and write R=W-W0. Then
\[
|R|\lesssim r^{-3},\quad |\nabla R|\lesssim r^{-3},\quad |D^2R|\lesssim r^{-3}
\]
in the exterior; R is globally L2 over one similarity period. Let
\[
q=R_iR_j(W_iW_j),\qquad q_0=R_iR_j((W_0)_i(W_0)_j)
\]
be canonical whole-space pressure representatives. The cutoff convention is fixed throughout.

For q0, the source f0=W0⊗W0 satisfies |f0|=O(r^-2), |∇f0|=O(r^-3), and |D²f0|=O(r^-4). The same differentiated-kernel split gives |∇q0|=O(r^-3): the core |y|≤r/2 contributes O(r^-4) times ∫_{|y|≤r/2}|f0|=O(r), hence O(r^-3); the far region |y|>2r contributes O(r^-3); and in the near annulus around x the constant and linear Taylor terms cancel angularly, leaving D²f0=O(r^-4) against the degree -4 derivative kernel over a radius-O(r) region, again O(r^-3). The local distributional term is O(|∇f0(x)|)=O(r^-3).

The preceding pressure-gradient estimate gives
\[
|\nabla(q-q_0)|\lesssim r^{-4}.
\]
These estimates use the C^{1,1} angular/log-radius regularity of W0 inherited from the uniform C2 bound on F=rW.

## 3. Remainder equation

Define the similarity transport operator
\[
\mathcal L_s Z=\partial_sZ+\tfrac12(Z+y\cdot\nabla Z).
\]
By construction, L_s W0=0 outside the cutoff annulus. Subtracting the W0 equation from the profile equation gives
\[
\partial_sR-\nu\Delta R=H,
\]
where
\[
H=-\tfrac12(R+y\cdot\nabla R)
-[(W\cdot\nabla)W-(W_0\cdot\nabla)W_0]
-\nabla(q-q_0)
-[(W_0\cdot\nabla)W_0+\nabla q_0-\nu\Delta W_0]
-H_{\rm cut}.
\]
Here H_cut is supported in the fixed cutoff annulus and belongs to L2. Every term is in L2([0,P]×R3):

- R=O(r^-3) and y·∇R=O(r^-2), both square-integrable at infinity.
- The nonlinear difference is O(r^-4), since it is R·∇W0 + W0·∇R + R·∇R.
- ∇(q-q0)=O(r^-4).
- (W0·∇)W0, ∇q0, and ΔW0 are each O(r^-3).

Thus H∈L2 over one period.

## 4. Twisted-periodic maximal regularity lemma

Let U be the unitary action on vector fields induced by the DSS rotation,
\[
(UZ)(y)=QZ(Q^{-1}y),\qquad Q\in SO(3).
\]
The remainder obeys the twisted boundary condition R(s+P)=UR(s), and U commutes with Δ. Decompose the unitary action into angular modes. On each mode the time frequencies are Floquet-shifted values
\[
\omega_n=(2\pi n+\theta)/P,
\]
for some phase θ. After spatial Fourier transform, the operator ∂s-νΔ has multiplier iω_n+ν|ξ|². Hence
\[
\frac{|\omega_n|}{|i\omega_n+\nu|\xi|^2|}\le1,
\qquad
\frac{\nu|\xi|^2}{|i\omega_n+\nu|\xi|^2|}\le1.
\]
The standard L2 maximal-regularity estimate for the heat operator therefore holds with the twisted unitary boundary condition:
\[
\boxed{\|\partial_sR\|_{L^2_{s,y}}+\nu\|\Delta R\|_{L^2_{s,y}}
\le 2\|H\|_{L^2_{s,y}}.}
\]
Equivalently, D²R belongs to L2 over one similarity period. The estimate is independent of the rotation phase because the Floquet shift changes only the real frequency ω_n, not the multiplier inequality.

## 5. What this closes

This gives an independent L2 Laplacian/time-derivative estimate for the subleading remainder, using the transport-adapted leading tail. It does not substitute the profile equation into an expression containing an uncontrolled ∂sW0. It also does not assume pointwise decay of D²R beyond the available envelope.

The result is suitable for energy identities, weak compactness, and pressure-curl duality arguments involving R. It may support the next attempt to connect the smooth DSS tail to the weak-profile/certificate framework.

## 6. Remaining limitations

- The smooth-profile upgrade from the weak certificate statement is still required.
- The canonical pressure gauges and cutoff extension must be fixed consistently.
- L2 control of ΔR does not imply pointwise D²R=O(r^-4), nor does it identify the r^-4 pressure-gradient coefficient.
- No contradiction, profile existence, certificate replay, or physical-time blow-up is established.

## 7. Exact-rational regression scope

The companion checker verifies the heat multiplier inequalities for rational samples of ν>0, ω and |ξ|², and checks the radial L2 integrability exponents of all source terms. It is an algebraic regression, not a proof of the functional-analytic Floquet decomposition or the Navier–Stokes estimates.
