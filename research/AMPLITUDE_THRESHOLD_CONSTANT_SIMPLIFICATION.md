# Explicit amplitude threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** conditional necessary estimate; not a blow-up construction.

## 1. Exact one-variable minimization

At a period maximum of \(X(s)=\|\nabla W(s)\|_2\), the enstrophy
identity and the sharp trace-free matrix estimate give, with
\(r=Y_*/X_*>0\),

\[
X_*\geq \frac{\sqrt6}{C_{GN}^3}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]

The derivative of the expression in parentheses vanishes exactly when

\[
r^2=\frac{3}{4\nu}.
\]

Its second derivative is positive there, and the expression diverges at
both endpoints, so this is its unique global minimum. Substitution gives

\[
\boxed{
X_*\geq \frac{\sqrt6}{C_{GN}^3}
\left(\frac{4\nu}{3}\right)^{3/4}.
}
\]

The factor \(\sqrt6\) is the improvement from the sharp pointwise
trace-free matrix inequality
\(|\operatorname{tr}(A^TA^2)|\leq \|A\|_F^3/\sqrt6\).

## 2. Explicit admissible Gagliardo–Nirenberg constant

Talenti's sharp scalar Sobolev inequality on \(\mathbb R^3\) is

\[
\|f\|_6\leq C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]

For a matrix-valued field \(F\), the Kato inequality
\(|\nabla |F||\leq|\nabla F|\) extends this same bound to
\(\|F\|_6\leq C_S\|\nabla F\|_2\). Interpolation gives

\[
\|F\|_3\leq C_S^{1/2}\|F\|_2^{1/2}\|\nabla F\|_2^{1/2}.
\]

Taking \(F=\nabla W\) shows that \(C_{GN}=C_S^{1/2}\) is an admissible
choice. In particular,

\[
C_{GN}^3=C_S^{3/2}=\frac{2}{3^{3/4}\pi}.
\]

Substituting this explicit constant into the previous inequality yields

\[
\begin{aligned}
X_*
&\geq \frac{\sqrt6\,3^{3/4}\pi}{2}
       \left(\frac{4\nu}{3}\right)^{3/4}\\
&=2\sqrt3\,\pi\,\nu^{3/4}.
\end{aligned}
\]

Thus every nonzero smooth, decaying, periodic profile satisfying the
stated hypotheses must obey the fully explicit necessary condition

\[
\boxed{
\max_s\|\nabla W(s)\|_2\geq 2\sqrt3\,\pi\,\nu^{3/4}.
}
\]

For unit viscosity the lower bound is approximately \(10.8828\).

## 3. Scope and limitations

- The scalar Sobolev constant is sharp; the induced matrix-valued
  Gagliardo–Nirenberg constant is an admissible bound, not claimed optimal.
- The estimate is conditional on smoothness, periodicity, decay, and the
  profile enstrophy identity.
- A profile below the threshold is excluded under these hypotheses.
  A profile above the threshold is not thereby shown to exist.
- This does not establish smooth-data blow-up or verify the Alpöge–Buckmaster
  numerical certificate.

## References

- G. Talenti, "Best constant in Sobolev inequality", Ann. Mat. Pura Appl.
  110 (1976), 353–372:
  https://www.impan.pl/shop/publication/transaction/download/product/35573
- See also PERIODIC_PROFILE_AMPLITUDE_THRESHOLD.md for the full matrix
  decomposition and period-maximum argument.
