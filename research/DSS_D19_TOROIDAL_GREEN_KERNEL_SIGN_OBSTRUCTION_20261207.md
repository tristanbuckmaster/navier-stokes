# D19 toroidal Green-kernel positivity and sign obstruction

**Date:** 2026-12-07  
**Classification:** exact conditional ODE consequence; no profile or blow-up solution is constructed.

## 1. Projected equation

For the period-averaged degree-38 toroidal coefficient (a(r)), the projected profile equation is
[
a''+(2/r-r/2)a'-(1/2+1482/r^2)a=n(r).
]
With (p(r)=r^2e^{-r^2/4}), this is
[
(pa')'-p(1/2+1482/r^2)a=pn.
]
A homogeneous solution regular at the origin is
[
y_{38}(r)=r^{38}M(39/2,79/2,r^2/4).
]
The Kummer series is
[
M(A,B,z)=sum_{k=0}^{infty}
\frac{(A)_k}{(B)_k}\frac{z^k}{k!}.
]
Since (A=39/2>0), (B=79/2>0), and (z\geq0), every coefficient is positive and (y_{38}(r)>0) for all (r>0).

Under smooth-origin and (a(r)=C_\infty r^{-1}+o(r^{-1})) tail hypotheses, the Lagrange identity gives
[
C_\infty=-\frac{2}{C_{38}}\int_0^\infty
r^2e^{-r^2/4}y_{38}(r)n(r)\,dr,
\qquad C_{38}>0.
]

## 2. Sign-definite source obstruction

Assume the matching integral is absolutely convergent. Its weight (r^2e^{-r^2/4}y_{38}(r)) is strictly positive on ((0,\infty)). Therefore:

- If (n\geq0) almost everywhere and is nonzero on a set of positive measure, then (C_\infty<0).
- If (n\leq0) almost everywhere and is nonzero on a set of positive measure, then (C_\infty>0).
- Consequently, (C_\infty=0) requires genuine signed cancellation of the weighted source (or (n=0) almost everywhere).

This gives a falsifiable sufficient condition ruling out vanishing of the terminal toroidal coefficient. It does **not** assert that the actual Navier–Stokes source is sign-definite.

## 3. Tail integrability

If (n(r)=O(r^{-3})), then (y_{38}(r)=O(e^{r^2/4}r^{-2})), so the matching integrand is (O(r^{-3})) at infinity. Near zero, (y_{38}(r)=O(r^{38})), and regularity of (n) gives local integrability. These bounds justify convergence under the stated hypotheses, but do not determine the sign or value of the source integral.

## 4. Exact normalization

For even (ell=38), the exterior homogeneous solution has
[
f_{38}(r)=\sum_{k=0}^{19}c_kr^{-(2k+1)},\quad c_0=1,\quad
c_k=\frac{1482-(2k-1)(2k-2)}{k}c_{k-1}.
]
The Wronskian normalization is
[
C_{38}=2^{40}\frac{\Gamma(39.5)}{\Gamma(19.5)}
=154c_{19}>0.
]
The companion checker verifies this identity with exact rational products.

## 5. Decisive next computation

For the actual candidate profile, compute or outward-rounded interval-bound the period-averaged full nonlinear toroidal source (n_{38}(r)), including every angular mode pair and the correct twisted-period convention. Evaluate
[
J_{38}=\int_0^\infty r^2e^{-r^2/4}y_{38}(r)n_{38}(r)\,dr.
]
A nonzero sign-definite source proves (J_{38}\ne0) without numerical integration. Otherwise a rigorous interval enclosure is required; a floating-point value close to zero is insufficient.

**Limitations:** the candidate certificate is not evaluated here; no sign condition for its actual source is established; no exact DSS profile or blow-up theorem is produced.
