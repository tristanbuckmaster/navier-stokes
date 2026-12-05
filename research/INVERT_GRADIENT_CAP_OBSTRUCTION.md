# Inverting the gradient-cap strain-excess obstruction

**Date:** 2026-12-05  
**Status:** necessary condition and scalar inversion tool; not sufficient for profile existence.

For the established second-moment lower bound at \(c=1/4\),
\[
\frac{\nu^2A^2}{B}
\le C_S^3\alpha(c,Q_*)X_*Y_*^3,
\qquad
C_S=\frac{2^{2/3}}{\sqrt3\pi^{2/3}},
\]
where \(Q_*\) is a certified global upper bound for
\(|\nabla W|_F^2\), define the dimensionless required ratio
\[
\rho=\frac{\nu^2A^2}{B\,C_S^3X_*Y_*^3}.
\]
The assumptions require \(A,B,X_*,Y_*>0\).

For fixed \(c>0\), the normalized sharp envelope
\[
\alpha(c,Q)=\frac{\Phi_c(Q)}{Q^2}
\]
is continuous, zero for \(Q\le3c^2/2\), strictly increasing above that
cutoff, and tends to \(1/3\) from below as \(Q\to\infty\). Thus:

- If \(\rho\ge1/3\), no finite global gradient cap can satisfy this necessary inequality. Under the stated profile hypotheses, this rules out the candidate profile.
- If \(0<\rho<1/3\), there is a unique \(Q_{\min}>3c^2/2\) such that
  \(\alpha(c,Q_{\min})=\rho\). Every admissible candidate must satisfy
  \(Q_*\ge Q_{\min}\).
- This is only a lower bound on the profile's peak gradient. Satisfying it does not construct a profile or establish blow-up.

The scalar inversion uses the rationalized formula
\[
\alpha(c,Q)=
\frac{2(D+3c)(2Q-3c^2)^3}{Q^2(D+9c)^3},
\qquad D=\sqrt{9c^2+48Q},
\]
and bisection on the unique monotone branch. This makes a certificate's
global gradient enclosure directly comparable with the analytic necessary
threshold. For the current enstrophy argument set \(c=1/4\); do not vary
the moment threshold without an independently proved lower bound at that
same threshold.

Run research/check_invert_gradient_cap_obstruction.py. The script tests
monotonicity, inversion residuals, the zero cutoff, and the \(\rho\ge1/3\)
impossibility branch for representative dimensionless inputs.
