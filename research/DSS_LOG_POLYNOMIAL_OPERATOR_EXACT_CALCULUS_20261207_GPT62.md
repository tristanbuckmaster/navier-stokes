# Exact polynomial calculus for the DSS degree-one radial source

**Date:** 2026-12-07
**Status:** exact algebraic lemma and finite exact-rational regression; conditional asymptotic tool only.

## 1. Correct radial operator

For the degree-one poloidal radial coefficient, set \(y=\log r\), \(D=\partial_y\), and
\[
f(r)=r^{-1-\delta}P(y),\qquad P\in\mathbb Q[y].
\]
The five-dimensional radial Laplacian is
\[
L_5=\partial_r^2+4r^{-1}\partial_r.
\]
Using the Euler factorization, one obtains
\[
\boxed{L_5f=r^{-3-\delta}(D-1-\delta)(D+2-\delta)P.}
\]
The similarity-drift term is
\[
\boxed{-\tfrac12(rf)'=\tfrac12r^{-1-\delta}(\delta-D)P.}
\]
These formulas are coefficientwise exact for every finite polynomial.

## 2. Exact triangular source recurrence

For a finite expansion \(f=\sum_\delta r^{-1-\delta}P_\delta(\log r)\), collect the source at radial power \(r^{-1-\sigma}\). The drift contribution comes from \(P_\sigma\); the viscous contribution comes from \(P_{\sigma-2}\). The coefficient is
\[
C_\sigma=\tfrac12(\sigma-D)P_\sigma
+\nu(D+1-\sigma)(D+4-\sigma)P_{\sigma-2}
-2\nu A\,\mathbf1_{\{\sigma=2\}}.
\]
Thus cancellation is equivalent to
\[
\boxed{(\sigma-D)P_\sigma
=-2\nu(D+1-\sigma)(D+4-\sigma)P_{\sigma-2}
+4\nu A\,\mathbf1_{\{\sigma=2\}}.}
\]
This supersedes the uncorrected derivative factors in the earlier parent note. In particular, at \(\delta=2\), \(L_5(r^{-3}P)=r^{-5}(P''-3P')\).

## 3. Inverting the coefficient operator

On polynomials of degree at most \(N\), \(D^{N+1}=0\). If \(\sigma\ne0\), the operator \(\sigma-D\) has the exact finite inverse
\[
(\sigma-D)^{-1}=\sum_{j=0}^{N}\frac{D^j}{\sigma^{j+1}}.
\]
At \(\sigma=0\), the equation \(-DP=Q\) is solvable on the unrestricted polynomial ring for every polynomial \(Q\), with
\[
P(y)=-\int_0^yQ(z)\,dz+c.
\]
The solution is unique after fixing the constant \(c\). If one artificially caps \(\deg P\le N\), compatibility requires the degree-\(N\) coefficient of \(Q\) to vanish. No such cap may be silently imposed on a formal asymptotic expansion.

## 4. Regression

The companion exact-rational checker verifies the operator factorization, drift term, coefficient collection and finite inverse across multiple exponents and polynomial degrees. The regression is algebraic; it does not validate an actual candidate profile or its asymptotic remainder.

## 5. Mathematical boundary

The recurrence only cancels the linear radial drift-viscosity source. The full DSS profile equation also contains nonlinear and pressure modes. A candidate can use this calculation only after its symmetry action, pressure gauge, asymptotic coefficients and differentiated remainders have been independently extracted. This note proves neither profile existence nor finite-time blow-up.
