# Elimination of the harmonic pressure remainder by large-scale polynomial tests

**Date:** 2026-12-07  
**Status:** Analytic proof candidate derived from exact weak-profile bounds; de Rham/tempered-distribution details require Lean formalization and independent review.

The inspected WeakPeriodicSimilarityProfileExists predicate in lean/Breakdown/Defs.lean supplies for every phase s global bounds ||W(s)||_L6 <= C6 and ||G(s)||_L2 <= CG, G=grad W weakly, div W=0, and the projected weak similarity identity against compactly supported divergence-free space-time tests. The scalar P is the similarity period, not pressure.

For a compactly supported time test eta, define the spatial residual distribution

F_eta = time-test of [partial_s W + (1/2)W + (1/2)(y dot grad)W + div(W tensor W) - div G].

The projected weak identity says F_eta annihilates every compactly supported divergence-free spatial test. By distributional de Rham, F_eta=grad p_eta. Taking divergence gives Delta p_eta = partial_i partial_j integral eta W_i W_j ds. Define P_R,eta = R_i R_j integral eta W_i W_j ds. With the standard Riesz multiplier, Delta P_R,eta = -partial_i partial_j integral eta W_i W_j ds, so p_eta=-P_R,eta. Hence h_eta=F_eta+grad P_R,eta is both curl-free and divergence-free, and therefore componentwise harmonic.

The global L6 bound gives W_i W_j in L3 and P_R,eta in L3. F_eta is tempered: after time testing its terms are L6 fields, a polynomially weighted first derivative of an L6 field, a divergence of an L3 tensor, and a divergence of an L2 field. Thus h_eta is a tempered harmonic distribution, hence a harmonic polynomial componentwise. Since h_eta is curl-free, it is the gradient of a polynomial.

Suppose h_eta is nonzero of polynomial degree k>=0. Choose nonnegative chi in C_c-infinity equal to one on the unit ball and set phi_R(y)=h_eta(y) chi(y/R). Then <h_eta,phi_R>=integral |h_eta|^2 chi(y/R) >= c R^(2k+3) for large R.

The residual pairing is bounded by

C_eta [ ||W||_6 ||phi_R||_(6/5) + ||W||_6 ||y dot grad phi_R||_(6/5) + ||W||_6^2 ||grad phi_R||_(3/2) + ||G||_2 ||grad phi_R||_2 ].

Polynomial scaling gives the first two norms O(R^(k+5/2)), the L^(3/2) gradient norm O(R^(k+1)), and the L2 gradient norm O(R^(k+1/2)). The Riesz pressure term is O(R^(k+1)) by Holder. Thus |<h_eta,phi_R>| <= C_eta R^(k+5/2), contradicting cR^(2k+3), since 2k+3>k+5/2 for all k>=0. Therefore h_eta=0. Since eta is arbitrary, the harmonic-gradient remainder vanishes in space-time distributions and the full residual is exactly the canonical Riesz pressure gradient.

**Consequence:** subject to formalizing de Rham reconstruction, temperedness, the tempered-harmonic polynomial theorem, and the cutoff scaling, the exact global L-infinity-in-time L6 and L2 bounds in the weak-profile predicate remove the pressure-gauge ambiguity. This supplies the full local L2_s H^-2_y time-derivative bound; combined with local L2_s H1_y control, Aubin-Lions-Simon gives strong local L2 compactness.

A uniform fixed-cylinder nontriviality witness for an approximating sequence remains a separate obligation. Nontriviality of a single limiting weak profile is not automatically inherited by a Galerkin sequence.

**Outstanding:** formalize the de Rham and tempered-distribution steps, verify signs in Lean, formalize polynomial cutoff scaling, connect the estimate to the certificate-to-profile limit, and certify a uniform fixed-cylinder witness. No weak profile or blow-up theorem is established here.
