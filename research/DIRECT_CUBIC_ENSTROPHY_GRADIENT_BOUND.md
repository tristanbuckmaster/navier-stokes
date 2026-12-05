# Direct cubic-gradient bound from the enstrophy identity

**Date:** 2026-12-05  
**Status:** sharp pointwise algebraic estimate and conditional necessary profile inequality.  
**Scope:** a direct \(m=1\) consequence of the joint strain-vorticity bound; not a profile construction or blow-up theorem.

## 1. Sharp pointwise production inequality

Write the incompressible velocity gradient as
\[
G=\nabla W=S+K,\qquad
S=\tfrac12(G+G^{\mathsf T}),\qquad
K=\tfrac12(G-G^{\mathsf T}).
\]
Then \(\operatorname{tr}S=0\), \(|G|_F^2=|S|_F^2+|K|_F^2\), and
\[
|\Omega|^2=2|K|_F^2,\qquad \Omega=\nabla\times W.
\]
For \(\lambda=\lambda_{\max}(S)\), the trace-free matrix bound
\(\lambda_+\le\sqrt{2/3}|S|_F\) and the joint optimization give
\[
\boxed{
\Omega\cdot S\Omega
\le \lambda_+|\Omega|^2
\le \frac{4\sqrt2}{9}|G|_F^3.
}
\tag{1}
\]
The coefficient is sharp pointwise. For example, take
\(S=\operatorname{diag}(2,-1,-1)\) and choose \(K\) with axial vector
parallel to the first eigenvector and \(|K|_F^2=12\). Then
\(|S|_F^2=6\), \(|G|_F^2=18\), \(|\Omega|^2=24\), and
\(\Omega\cdot S\Omega=48\), so the ratio in (1) is exactly
\(48/18^{3/2}=4\sqrt2/9\).

## 2. Apply the averaged enstrophy identity

Assume a smooth, decaying, similarity-periodic profile for which all
integrations by parts are justified and
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\frac14B,\qquad
A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}.
\]
Integrating (1) over space and averaging over one similarity period gives
\[
\nu A+\frac14B
\le \frac{4\sqrt2}{9}\,
\overline{\int |G|_F^3}.
\]

## 3. Whole-space Sobolev interpolation

Let
\[
X_*=\max_s\|\nabla W(s)\|_2,\qquad
Y_*=\max_s\|\Delta W(s)\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Interpolation between \(L^2\) and \(L^6\), followed by the sharp
whole-space Sobolev inequality, yields
\[
\overline{\int |G|_F^3}
\le X_*^{3/2}\left(C_SY_*\right)^{3/2}.
\]
Consequently,
\[
\boxed{
\nu A+\frac14B
\le \frac{8\sqrt2}{3^{11/4}\pi}
(X_*Y_*)^{3/2},
}
\tag{2}
\]
or, equivalently,
\[
\boxed{
(X_*Y_*)^3
\ge \frac{3^{11/2}\pi^2}{128}
\left(\nu A+\frac14B\right)^2.
}
\tag{3}
\]
This retains the positive \(B/4\) contribution from the exact averaged
identity. It is therefore stronger than the corresponding estimate
obtained by retaining only the first strain-excess moment \(\nu A\).

## 4. Coefficient comparison and sharpness

The separate-factor estimate would use
\(2\sqrt{2/3}\) in place of \(4\sqrt2/9\). The exact ratio is
\[
\frac{4\sqrt2/9}{2\sqrt{2/3}}
=\frac{2}{3\sqrt3},
\qquad
\left(\frac{2}{3\sqrt3}\right)^2=\frac4{27}.
\]
Thus the joint strain-vorticity decomposition reduces the cubic
pointwise coefficient by the exact factor \(2/(3\sqrt3)\).

The pointwise coefficient is sharp, but equality in the integrated
Sobolev estimate would additionally require compatible equality in
the profile identity, spatial Sobolev inequality, interpolation, and
similarity-time suprema. No such global equality profile is asserted.

## 5. Limitations

- The estimate is conditional on the smoothness, decay, similarity periodicity, and averaged identity stated above.
- It constrains candidate profiles but does not construct one, prove stability, or establish dynamical accessibility.
- \(C_S\) is the whole-space \(\mathbb R^3\) Sobolev constant. A torus version needs the corresponding periodic Sobolev constant.
- The inequality does not replace the missing numerical certificate or the analytical profile construction in any claimed blow-up proof.

## 6. Reproducibility

Run:
\`\`\`sh
python3 -B research/check_direct_cubic_enstrophy_gradient_bound.py
\`\`\`
The checker verifies the exact algebraic constants and the pointwise
sharpness witness using rational arithmetic. It does not validate the
analytic profile hypotheses.
