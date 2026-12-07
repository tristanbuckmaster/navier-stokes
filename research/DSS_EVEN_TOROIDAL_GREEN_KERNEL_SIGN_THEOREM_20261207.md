# Even-degree toroidal Green-kernel sign theorem

**Date:** 2026-12-07  
**Classification:** conditional theorem for the projected radial ODE; not a profile construction or a Navier–Stokes blow-up result.

## 1. Mode equation

For an even degree \(\ell\geq2\), put \(\lambda_\ell=\ell(\ell+1)\). The period-averaged toroidal coefficient obeys
[
a_\ell''+(2/r-r/2)a_\ell'-(1/2+\lambda_\ell/r^2)a_\ell=n_\ell(r).
]
The Sturm–Liouville weight is \(p(r)=r^2e^{-r^2/4}>0\). The regular homogeneous solution is
[
y_\ell(r)=r^\ell M((\ell+1)/2,\ell+3/2,r^2/4).
]
Both Kummer parameters are positive, so its power series has strictly positive coefficients and \(y_\ell(r)>0\) for \(r>0\).

If the regular-origin solution has a degree-minus-one tail
\(a_\ell(r)=C_\infty r^{-1}+o(r^{-1})\), the Lagrange identity gives
[
C_\infty=-\frac{2}{C_\ell}
\int_0^\infty r^2e^{-r^2/4}y_\ell(r)n_\ell(r)\,dr,
\quad
C_\ell=2^{\ell+2}\frac{\Gamma(\ell+3/2)}{\Gamma((\ell+1)/2)}>0,
]
provided the source integral converges and the stated boundary limits hold.

## 2. General sign consequence

For every even \(\ell\geq2\), a nontrivial source of one sign forces a nonzero tail coefficient of the opposite sign. Thus zero tail requires weighted sign cancellation, not merely angular symmetry.

For an \(O(r^{-3})\) source, the Kummer asymptotic
\(y_\ell(r)=O(e^{r^2/4}r^{-2})\) gives an \(O(r^{-3})\) matching integrand at infinity. A smooth source at the origin is locally integrable because \(y_\ell(r)=O(r^\ell)\).

## 3. Finite exterior polynomial for even degree

For even \(\ell\), the exterior homogeneous solution with leading coefficient one is
[
f_\ell(r)=\sum_{k=0}^{\ell/2}c_kr^{-(2k+1)},\quad
c_0=1,\quad
c_k=\frac{\ell(\ell+1)-(2k-1)(2k-2)}{k}c_{k-1}.
]
The recurrence terminates because its next numerator is
\(\ell(\ell+1)-(\ell+1)\ell=0\). Comparing the Wronskian at zero and infinity gives
\[
C_\ell=2(2\ell+1)c_{\ell/2}.
\]
The companion exact-rational regression checks this identity for every even \(\ell\) from 2 through 38, and verifies positivity of the first 64 Kummer coefficients at each degree.

## 4. Research implication

This theorem supplies a reusable mode-by-mode test for a candidate DSS profile. For each symmetry-allowed even toroidal degree, compute the complete period-averaged nonlinear source. If any such source is sign-definite and nontrivial, its corresponding degree-minus-one tail cannot vanish. If the construction requires that tail to vanish, it must exhibit an explicit cancellation or a stronger condition that excludes the sign-definite case.

The theorem does not establish a sign for any actual nonlinear source. All cross-mode interactions, twisted-period transformations, and the actual certificate data remain to be included before applying it to a proposed profile.
