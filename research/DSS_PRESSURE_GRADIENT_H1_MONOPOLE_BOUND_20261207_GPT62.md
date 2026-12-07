# Angular H1 strengthening of the DSS pressure-monopole gradient bound

**Date:** 2026-12-07
**Status:** exact conditional inequality; certificate-compatibility filter only. It is not a profile-existence or blow-up result.

## Theorem

Suppose a scalar pressure has the differentiated homogeneous tail
\[
q(r,\omega)=r^{-2}B(\omega)+o(r^{-2}),\qquad
\nabla q=r^{-3}\big(-2B\,\omega+\nabla_{S^2}B\big)+o(r^{-3})
\]
uniformly on the sphere. Then
\[
\liminf_{r\to\infty}r^3\|\nabla q(r,\cdot)\|_{L^\infty(S^2)}
\ge \left(4\langle B^2\rangle+\langle|\nabla_{S^2}B|^2\rangle\right)^{1/2},
\]
where \(\langle F\rangle=(4\pi)^{-1}\int_{S^2}F\,d\omega\).

Writing \(b_0=\langle B\rangle\) and \(\operatorname{Var}(B)=\langle(B-b_0)^2\rangle\), the spherical Poincare inequality gives the stronger mean/variance-only bound
\[
\boxed{C_q\ge \sqrt{4b_0^2+6\operatorname{Var}(B)}}.
\]
Here \(C_q\) is any constant in \(|\nabla q|\le C_q(1+r)^{-3}\) for a tail where the differentiated asymptotics are uniform.

If the homogeneous degree -1 divergence-free velocity tail has tangential component \(A_T\), the monopole identity gives
\[
2|b_0|=\langle|A_T|^2\rangle,
\]
so in particular
\[
C_q\ge\sqrt{\langle|A_T|^2\rangle^2+6\operatorname{Var}(B)}.
\]
This strictly improves the monopole-only bound whenever the angular pressure coefficient is nonconstant.

## Proof

The radial and tangential components of the gradient are orthogonal, hence
\[
r^6|\nabla q|^2=4B^2+|\nabla_{S^2}B|^2+o(1)
\]
uniformly. The supremum dominates the normalized L2 norm, proving the first inequality. The degree-zero and mean-zero parts of B are orthogonal. The first nonzero eigenvalue of \(-\Delta_{S^2}\) is 2, so
\[
\langle|\nabla B|^2\rangle\ge2\operatorname{Var}(B).
\]
Therefore \(4\langle B^2\rangle+\langle|\nabla B|^2\rangle\ge4b_0^2+6\operatorname{Var}(B)\). Substitute the universal monopole identity for the final displayed bound.

## Limits and use

The result requires a uniform differentiated pressure-tail expansion; the basic \(O(r^{-1})\) velocity and \(O(r^{-2})\) gradient bounds do not imply it. It does not show that the unpublished Alpoge-Buckmaster certificate has a nonconstant B or violates its stated pressure-gradient constant. Once B and Cq are independently certified, this supplies a stronger necessary inequality than the monopole mean alone.
