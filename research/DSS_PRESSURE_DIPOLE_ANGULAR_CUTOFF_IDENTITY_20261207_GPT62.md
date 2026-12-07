# Exact angular formula for the DSS pressure dipole cutoff annulus

Date: 2026-12-07
Status: exact conditional identity; yields cancellation of the leading homogeneous tail for an even angular stress. It does not construct a DSS profile or prove blow-up.

## Statement

Let \(A:S^2\to\mathbb R^{3\times3}\) be bounded, measurable, and symmetric, and set
\[
T_{ij}(x)=|x|^{-2}A_{ij}(x/|x|).
\]
Let \(\chi:[0,\infty)\to\mathbb R\) be smooth, equal to one near zero and zero for sufficiently large radius, and let
\[
p_{R,k}(x)=x_k\chi(|x|/R).
\]
The annular Hessian functional is independent of the detailed radial cutoff:
\[
\boxed{
\int_{\mathbb R^3}T_{ij}(x)\,\partial_i\partial_jp_{R,k}(x)\,dx
=
\int_{S^2}\left[-2(A(\omega)\omega)_k
+\omega_k\{2\omega\cdot A(\omega)\omega-\operatorname{tr}A(\omega)\}\right]d\omega .
}
\]
Here the integral is understood over the annulus on which the derivatives of the cutoff are supported. The right side has no dependence on \(R\) or on the shape of \(\chi\).

If \(A(-\omega)=A(\omega)\), then the integrand on the right is odd under \(\omega\mapsto-\omega\), so the functional is exactly zero.

More generally, if
\[
T(x)=|x|^{-2}A(x/|x|)+E(x),\qquad
\sup_{R\le |x|\le 2R}|x|^2|E(x)|\to0,
\]
then the leading even angular tensor contributes zero and the remainder's annular functional is \(o(1)\), since \(|D^2p_{R,k}|\lesssim R^{-1}\) and the annulus has volume \(O(R^3)\).

## Derivation

Write \(r=|x|\), \(\omega=x/r\), and \(\chi_R(r)=\chi(r/R)\). Direct differentiation gives
\[
\partial_i\partial_j(x_k\chi_R)=
\delta_{ik}\chi_R'\omega_j+
\delta_{jk}\chi_R'\omega_i+
\omega_k r\chi_R''\omega_i\omega_j+
\omega_k\chi_R'(\delta_{ij}-\omega_i\omega_j).
\]
Using symmetry of \(A\), the contraction with \(A_{ij}\) is
\[
\chi_R'\left(2(A\omega)_k+\omega_k(\operatorname{tr}A-a)\right)
+r\chi_R''\omega_k a,
\qquad a=\omega\cdot A\omega.
\]
The factor \(r^{-2}\) in \(T\) cancels the radial Jacobian \(r^2\,dr\,d\omega\). Define
\[
B_k=2(A\omega)_k+\omega_k(\operatorname{tr}A-a),\qquad C_k=\omega_k a.
\]
The radial integral is
\[
B_k\int_0^\infty\chi_R'(r)dr+
C_k\int_0^\infty r\chi_R''(r)dr.
\]
Since \(\chi_R\) falls from one to zero, the first integral is \(-1\). Integration by parts gives the second integral as \(+1\). The result is \(-B_k+C_k\), which is the boxed angular formula.

If \(A\) is even, then \(A\omega\) is odd, \(\omega\cdot A\omega\) is even, and \(\omega_k\) is odd. Thus every term in the boxed integrand is odd.

## Navier–Stokes application

For a degree \(-1\) leading velocity
\[
U(x)=r^{-1}V(\omega),
\]
the quadratic stress has \(A(\omega)=V(\omega)\otimes V(\omega)\). **Positive radial homogeneity alone does not imply antipodal oddness of \(V\)**. Therefore the leading dipole functional is cutoff-independent, but need not vanish for a general angular field.

If the candidate additionally satisfies the antipodal condition \(V(-\omega)=-V(\omega)\), then \(A\) is even and the leading dipole functional vanishes exactly. The homogeneous pure-swirl model below has this extra symmetry. More generally, the displayed angular formula is an explicit necessary calculation: evaluate it for the actual \(V\), without assuming parity.

This improves the earlier borderline estimate: pointwise \(T=O(r^{-2})\) alone only yields an \(O(1)\) bound, but the exact angular structure of the homogeneous leading term reduces the annulus functional to a cutoff-independent angular coefficient. If the full stress has a uniform little-o remainder on expanding annuli, that remainder also vanishes in the limit. Thus the leading homogeneous tail has a well-defined dipole cutoff contribution, which is zero only when its angular coefficient cancels.

This is a dipole statement only. It does not cancel the monopole or quadrupole, does not control pressure harmonic contributions, and does not establish the required uniform angular expansion for an actual profile. A rotating DSS profile must satisfy the expansion uniformly in similarity phase (or in the co-rotating frame), and all cross terms must be included in \(A\).

## Proof obligations for an actual profile

1. Establish a uniform expansion of the *full* quadratic stress, not just one velocity component.
2. Verify the leading velocity is genuinely homogeneous of degree \(-1\) and the remainder is uniformly little-o on the cutoff annuli.
3. Retain all rotating-Floquet phase and endpoint terms when integrating in similarity time.
4. Treat monopole/quadrupole pressure modes and interior harmonic pressure separately.
5. Do not infer finite energy or classical blow-up from this far-field cancellation.

## Regression

Run `python3 research/check_dss_pressure_dipole_angular_identity_20261207.py`. The checker uses exact symbolic algebra to verify the Hessian contraction and antipodal parity for a general symmetric angular tensor, plus the homogeneous pure-swirl model.
