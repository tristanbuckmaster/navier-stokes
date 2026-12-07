# Co-rotating Floquet average for the degree-one DSS profile equation

**Date:** 2026-12-07  
**Parent:** `DSS_ROTATING_DEGREE_ONE_FLOQUET_MOMENTUM_TRACE_20261207_GPT62.md`  
**Status:** exact conditional identity for an orientation-preserving relative-periodic profile; no candidate profile or blow-up solution is constructed.

## 1. Setup

Assume the degree-one radial coefficient, nonlinear coefficient and pressure coefficient obey
[
 f(s+P,r)=Qf(s,r),quad n(s+P,r)=Qn(s,r),quad
 q_1(s+P,r)=Qq_1(s,r),
]
where (Qin SO(3)), (P>0), and the projected equation is
[
 partial_s f-
u L_1f+n+	frac12(rf)_r+partial_rq_1=0,
 qquad L_1f=f_{rr}+4r^{-1}f_r.
]
Choose a real skew-symmetric matrix (A) with (e^{PA}=Q). Such an (A) exists for every (Qin SO(3)); it is not available for a general orientation-reversing isometry.

Define the co-rotating coefficients
[
 widetilde f(s,r)=e^{-sA}f(s,r),quad
 widetilde n(s,r)=e^{-sA}n(s,r),quad
 widetilde q_1(s,r)=e^{-sA}q_1(s,r).
]
They are ordinarily (P)-periodic, since (e^{-(s+P)A}Q=e^{-sA}).

## 2. Exact co-rotating equation

Since (f=e^{sA}widetilde f) and (A) is independent of (r),
[
 e^{-sA}partial_s f=partial_swidetilde f+Awidetilde f,
 qquad e^{-sA}L_1f=L_1widetilde f.
]
Multiplying the projected equation by (e^{-sA}) therefore gives
[
 partial_swidetilde f+Awidetilde f-
u L_1widetilde f
 +widetilde n+	frac12(rwidetilde f)_r
 +partial_rwidetilde q_1=0.
]
Averaging over one period, the derivative of (widetilde f) vanishes. With
(langle hangle=P^{-1}int_0^P h(s,cdot),ds), the exact identity is
[
 oxed{
 (rlanglewidetilde fangle)'=
 2
u L_1langlewidetilde fangle
 -2ig(langlewidetilde nangle+
       partial_rlanglewidetilde q_1angleig)
 -2Alanglewidetilde fangle.}
 	ag{1}
]
The Floquet boundary defect has not disappeared: it is represented by the angular-generator term (-2Alanglewidetilde fangle). Omitting that term would incorrectly turn relative periodicity into ordinary periodicity.

## 3. Relation to the laboratory-frame one-period identity

Integrating the laboratory-frame equation over ([0,P]) gives
[
 (rar f)'=2
u L_1ar f
 -2(ar n+partial_rar q_1)-rac2P(Q-I)f(0,r).
 	ag{2}
]
Equations (1) and (2) are two different averages: (ar f) is the laboratory-frame average, while (langlewidetilde fangle) is the co-rotating average. They must not be equated.

The co-rotating form is useful because it makes the relative-periodic profile genuinely periodic in the transformed coefficient variables, while keeping the rotation generator explicit. It also avoids numerical subtraction of nearly equal endpoint values (Qf(0)-f(0)) when the rotation angle is small. It does not improve the asymptotic order of the rotation contribution.

## 4. Exact consequences for a fixed rotation

For a rotation through angle (	heta) about axis (e), (A v=(	heta/P)e\times v) for a chosen principal angle (	hetain[-pi,pi]) and oriented axis (with the usual ambiguity at (	heta=pi)). Thus
[
 |Av|=rac{|	heta|}{P}|v_perp|.
]
The co-rotating source term has size (2|	heta|P^{-1}|langlewidetilde fangle_perp|). The laboratory-frame boundary term instead has size
[
 rac{4}{P}|sin(	heta/2)|,|f(0,r)_perp|.
]
These are not pointwise interchangeable because the averages and phase values differ. For small nonzero (	heta), both have the same first-order angular scale, but their exact coefficients and fields are distinct.

If (	heta=0), take (A=0) and recover the ordinary-periodic identity. If (Q) has finite order (m), the profile is periodic after (mP); averaging over that superperiod is legitimate in the laboratory frame, but may project away transverse components. The one-period co-rotating identity retains those components through (A).

## 5. Proof obligations and scope

1. Extract the exact recurrence (Q) and period (P) from the profile theorem or certificate. Do not infer them from approximate numerical symmetry.
2. Establish the covariance of the pressure coefficient in the same gauge and frame as the velocity.
3. Use a real logarithm (Ainmathfrak{so}(3)) only when (Qin SO(3)). For (Qin O(3)\setminus SO(3)), use the fixed/moving-subspace decomposition instead; a reflection is not the exponential of a real skew-symmetric matrix.
4. Keep the transformed nonlinear term (widetilde n=e^{-sA}n); it is not generally the nonlinear term recomputed from a separately transformed full field unless the full coordinate transformation is specified.
5. Do not claim the source term or its tail is small without proving it from the candidate profile.

This is an exact finite-dimensional coefficient identity conditional on the projected PDE and recurrence. It is not a profile construction, certificate verification, or blow-up proof.

## 6. Next falsifiable task

For the actual candidate recurrence, determine whether (Qin SO(3)), extract its angle/axis, and compare the one-period laboratory and co-rotating source identities on the same candidate coefficient data. Check that the angular-generator term exactly accounts for the Floquet endpoint term. If the formal theorem permits orientation-reversing isometries, handle those separately using the general orthogonal fixed/moving decomposition.
