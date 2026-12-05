# Joint strain–vorticity inequality and improved Sobolev closure

**Date:** 2026-12-05  
**Status:** sharp pointwise algebraic inequality; conditional necessary bound for smooth, decaying similarity-periodic profiles.  
**Scope:** improves the coefficient in the continuous strain-excess Sobolev closure. It is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Algebraic decomposition

At each point write
\[
G=\nabla W=S+K,\qquad
S=\frac{G+G^{\mathsf T}}2,\qquad
K=\frac{G-G^{\mathsf T}}2.
\]
Incompressibility gives \(\operatorname{tr}S=0\). Symmetric and skew-symmetric matrices are Frobenius-orthogonal, and in three dimensions
\[
|G|_F^2=|S|_F^2+|K|_F^2,\qquad
|\Omega|^2=2|K|_F^2,\qquad \Omega=\nabla\times W.
\]
For a trace-free symmetric \(3\times3\) matrix, its largest eigenvalue \(\lambda=\lambda_{\max}(S)\) obeys
\[
\lambda_+^2\le \frac23|S|_F^2.
\]
Indeed, if \(\lambda>0\), the other two eigenvalues sum to \(-\lambda\), so their squared sum is at least \(\lambda^2/2\).

## 2. Sharp joint pointwise bound

For every real \(m>0\),
\[
(\lambda-\tfrac14)_+^m|\Omega|^2
\le \lambda_+^m|\Omega|^2
\le C_m |G|_F^{m+2},
\]
where
\[
\boxed{
C_m=\frac4{m+2}
\left(\frac{2m}{3(m+2)}\right)^{m/2}.
}
\]
To prove this, set \(t=|S|_F^2/(|S|_F^2+|K|_F^2)\). The preceding identities give
\[
\frac{\lambda_+^m|\Omega|^2}{|G|_F^{m+2}}
\le 2\left(\frac23\right)^{m/2}t^{m/2}(1-t).
\]
The right side has its unique interior maximum at \(t=m/(m+2)\), yielding \(C_m\).

The constant is sharp as a pointwise matrix inequality. Equality requires, up to rotation and scale, the eigenvalues of \(S\) to be \((\sigma,-\sigma/2,-\sigma/2)\), with \(|K|_F^2/|S|_F^2=2/m\). This is algebraic sharpness at a point; it does not assert that a global profile attains equality.

The earlier separate estimates \(\lambda_+^2\le(2/3)|S|_F^2\) and \(|\Omega|^2\le2|G|_F^2\) give the larger coefficient
\[
C_m^{\rm sep}=2(2/3)^{m/2}.
\]
The exact improvement factor is
\[
\frac{C_m}{C_m^{\rm sep}}
=\frac2{m+2}\left(\frac m{m+2}\right)^{m/2}<1.
\]

For reference:
| \(m\) | Joint coefficient \(C_m\) | Old coefficient | New/old |
|---:|---:|---:|---:|
| 2 | \(1/3\) | \(4/3\) | \(1/4\) |
| 3 | \(8\sqrt{10}/125\) | \(2(2/3)^{3/2}\) | \((2/5)(3/5)^{3/2}\) |
| 4 | \(32/243\) | \(8/9\) | \(4/27\) |

## 3. Improved continuous Sobolev closure

Assume the smooth, decaying, similarity-periodic profile hypotheses that justify
\[
\overline{\int \Omega\cdot S\Omega}
=\nu A+\frac14B,\qquad
A=\overline{\|\nabla\Omega\|_2^2}>0,\quad
B=\overline{\|\Omega\|_2^2}>0.
\]
Rayleigh's inequality and Jensen's inequality give, for \(m\ge1\),
\[
\overline{\int(\lambda-\tfrac14)_+^m|\Omega|^2}
\ge \frac{(\nu A)^m}{B^{m-1}}.
\]
Combining this with the sharp pointwise estimate gives
\[
\frac{(\nu A)^m}{B^{m-1}}
\le C_m\,\overline{\|\nabla W\|_{m+2}^{m+2}}.
\]

For \(2\le m\le4\), set
\[
\theta=\frac{4-m}{2(m+2)},\qquad
\frac1{m+2}=\frac\theta2+\frac{1-\theta}{6}.
\]
Interpolation and the sharp scalar Sobolev inequality in \(\mathbb R^3\),
\[
\|\nabla W\|_6\le C_S\|\Delta W\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
therefore imply
\[
\boxed{
\frac{(\nu A)^m}{B^{m-1}}
\le C_m C_S^{3m/2}
X_*^{(4-m)/2}Y_*^{3m/2},
\quad 2\le m\le4,
}
\]
where \(X_*=\max_s\|\nabla W(s)\|_2\) and \(Y_*=\max_s\|\Delta W(s)\|_2\).

The endpoint improvements are explicit:
\[
\frac{(\nu A)^2}{B}
\le \frac13 C_S^3X_*Y_*^3
=\frac{4}{9\sqrt3\,\pi^2}X_*Y_*^3,
\]
and
\[
\frac{(\nu A)^4}{B^3}
\le \frac{32}{243}C_S^6Y_*^6
=\frac{512}{6561\,\pi^4}Y_*^6.
\]
Relative to the separate-factor estimate, these improve the quadratic endpoint coefficient by a factor \(4\) and the quartic endpoint coefficient by a factor \(27/4\).

## 4. Interpretation and limitations

- This is a sharper necessary constraint on the same smooth whole-space profile class; it does not establish that such a profile exists.
- The pointwise constant is sharp, but the spatial and similarity-time integrations need not attain pointwise equality.
- The conclusion remains conditional on decay, smoothness, similarity periodicity, the averaged enstrophy identity, and all integrations by parts.
- The displayed \(C_S\) is the whole-space \(\mathbb R^3\) constant. A periodic-domain result requires the appropriate mean-zero periodic Sobolev constant and a separate treatment of its low-frequency modes.
- No finite-grid maximum or numerical approximation substitutes for a global analytic bound.

## 5. Reproducibility

Run:
\`\`\`sh
python3 -B research/check_joint_strain_vorticity_sobolev_closure.py
\`\`\`
The companion checker uses exact rational arithmetic on squared constants and rational test values. It checks the algebraic maximizer and interpolation exponents; it does not validate the PDE profile hypotheses or a numerical certificate.
