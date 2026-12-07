# Audit: subleading DSS tail does not by itself bootstrap the leading time derivative

**Date:** 2026-12-07  
**Branch:** `research/gpt62-subleading-dss-elliptic-bootstrap-audit-20261207`  
**Status:** proof-gap correction; conditional identities only; no profile existence or blow-up claim.

## Executive finding

The argument in `DSS_SUBLEADING_TAIL_TO_LAPLACIAN_L2.md` contains a circular inference in its Step 3. After subtracting the cutoff leading tail (W_0=\chi r^{-1}A(s,\theta)), the profile equation has the form
\[
\partial_s V-\nu\Delta V+\mathcal F+\nabla q
=-\partial_sW_0+\mathcal G,
\]
where the stated assumptions put \(\mathcal F,\nabla q,\mathcal G\) in \(L^2\), but do not yet put \(\Delta V\) in \(L^2\). Rearrangement gives only
\[
\nu\Delta V-\partial_sW_0=H,\qquad H\in L^2
\tag{A}
\]
(up to an immaterial sign convention for \(H\)). It does **not** imply that either summand is separately in \(L^2\).

The original text says that the equation forces \(\partial_sW_0\in L^2\), then uses this to infer \(\partial_sA=0\), and finally concludes \(\Delta V\in L^2\). But (A) still contains the uncontrolled \(\Delta V\). This is not a valid bootstrap without an additional estimate or independent argument that controls one of the two terms.

This audit invalidates that inference as written. It does not produce a counterexample to the Navier–Stokes profile claim and does not refute the external blow-up construction.

## 1. What the hypotheses actually control

For \(r\ge 2R_0\), write
\[
W=W_0+V,\qquad W_0=r^{-1}A(s,\theta),\qquad
|V|+r|\nabla V|+|\partial_sV|\lesssim r^{-1-\delta},
\quad\delta>\tfrac12.
\]
The cutoff is divergence-free when \(A\) is tangential and the homogeneous field is divergence-free. The hypotheses imply
\[
V,\ \nabla V,\ \mathcal LV,\ \partial_sV\in L^2(\mathbb R^3)
\]
on compact similarity-time intervals. They also give \(\nabla W_0,\Delta W_0\in L^2\), and \(\mathcal LW_0\) is supported in the cutoff annulus.

They do **not** give \(\Delta V\in L^2\). A first-derivative bound does not control second derivatives without additional structure or elliptic estimates. In particular, differentiating the pointwise estimate for \(\nabla V\) is not legitimate.

The canonical-pressure estimate must also be stated with its exact hypotheses (global function spaces, gauge, and time uniformity); it cannot be silently used as a pointwise tail expansion.

## 2. Correct conditional implication

Collect every term in the subtracted equation other than \(\Delta V\) and \(\partial_sW_0\) into \(H\). Under the remaining integrability assumptions, the equation gives (A):
\[
\nu\Delta V-\partial_sW_0=H\in L^2.
\]

There are two valid closure routes:

**Route I — independent Laplacian control.** If one separately proves \(\Delta V\in L^2\), then (A) gives \(\partial_sW_0\in L^2\). Since
\[
\partial_sW_0=r^{-1}\partial_sA(s,\theta)\quad (r\ge2R_0),
\]
\[
\int_{2R_0}^\infty\int_{\mathbb S^2}
|\partial_sW_0|^2r^2\,d\theta\,dr
=\int_{\mathbb S^2}|\partial_sA|^2\,d\theta
\int_{2R_0}^\infty dr,
\]
so \(\partial_sA=0\) almost everywhere in \(s,\theta\), and by the available smoothness, pointwise.

**Route II — independent leading-coefficient stationarity.** If one proves \(\partial_sA=0\) by a separate asymptotic coefficient equation or a justified annular projection, then \(\partial_sW_0=0\), and (A) gives \(\Delta V\in L^2\).

Thus the two desired conclusions can close one another, but neither follows from the displayed \(L^2\) remainder alone.

## 3. What would make a genuine bootstrap possible?

At least one of the following must be supplied and proved:

1. A weighted elliptic estimate for \(\Delta V\), with constants uniform on expanding annuli, whose right-hand side does not contain the unknown \(\partial_sA/r\) term.
2. A coefficient-extraction argument from the full profile equation proving that the \(r^{-1}\) coefficient of \(\partial_sW\) vanishes. This requires control of the \(r^{-1}\) coefficient of \(\Delta V\) and \(\nabla q\); spatial \(C^1\)-type remainder decay alone is insufficient.
3. An independent weighted \(L^2\) or distributional estimate on \(\partial_sA/r\), derived from the profile equation with a justified pressure decomposition and all annular boundary terms controlled.
4. A direct theorem from the certificate construction giving \(\partial_sA=0\), or the stronger differentiated tail bounds needed to prove \(\Delta V\in L^2\).

For an annular projection proof, the test functions, normalization, pressure cancellation, cutoff commutators, and limits as the annulus radius tends to infinity must all be explicit. A formal comparison of powers of \(r\) is not enough when \(\Delta V\) has no controlled asymptotic expansion.

## 4. Exact integrability threshold retained

The condition \(\delta>\tfrac12\) remains the correct threshold for the elementary estimate
\[
\mathcal LV=O(r^{-1-\delta})\in L^2(\mathbb R^3),
\qquad
\int_{R_0}^\infty r^{-2\delta}\,dr<\infty.
\]
At \(\delta=\tfrac12\), this radial integral diverges logarithmically. This part of the earlier note is sound; it does not repair the \(\Delta V\)/\(\partial_sW_0\) circularity.

## 5. Consequence for the research programme

- Mark `DSS_SUBLEADING_TAIL_TO_LAPLACIAN_L2.md` as **conditional with an unclosed bootstrap step**, not as a proved consequence of its listed hypotheses.
- Do not use it to infer \(\Delta W\in L^2\), gradient-energy zero-slice rigidity, or any blow-up conclusion until one of the independent closure routes above is established.
- When auditing the Alpöge–Buckmaster candidate, look specifically for a certificate-level or analytic estimate controlling the leading similarity-time coefficient or the Laplacian of the remainder. Do not infer that either is present from a spatial \(C^1\) tail bound.
- Preserve the separate leading-tail stationarity results only when their own pressure and differentiated-asymptotic hypotheses are independently verified.

## 6. Verification checklist

- [x] Algebraically isolate the two uncontrolled terms in the subtracted equation.
- [x] Check the radial \(L^2\) threshold \(\delta>\tfrac12\).
- [x] Identify the exact circular inference.
- [ ] Derive an independent expanding-annulus estimate for \(\Delta V\), or for the leading coefficient of \(\partial_sW\).
- [ ] Verify the canonical pressure decomposition under the exact profile hypotheses.
- [ ] Compare the required bounds with the actual external certificate and paper statements.

**Conclusion:** the tail exponent still controls the drift remainder, but the profile equation at this stage controls only the combination \(\nu\Delta V-\partial_sW_0\). The missing independent estimate is a real proof obligation. No blow-up theorem is claimed.
