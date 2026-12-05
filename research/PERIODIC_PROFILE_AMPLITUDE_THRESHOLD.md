# Explicit peak-enstrophy threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** explicit conditional analytic lower bound for the formal polynomial-tail profile class; not an existence or blow-up theorem.
**Scope:** smooth unforced 3D Navier–Stokes profiles on \(\mathbb R^3\).

## 1. Hypotheses and pointwise identity

Let \(W(s,y)\) solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Suppose that for some period \(P>0\) and orthogonal map \(Q\),
\[
W(s+P,y)=QW(s,Q^{-1}y),
\]
and, uniformly in \(s\),
\[
|\nabla^jW(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
These are the stronger polynomial bounds recorded for the formal PeriodicSimilarityProfileExists hypothesis in lean/README.md.

Set
\[
X(s)=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\Delta W(s)\|_2,\qquad
G(s)=X(s)^2.
\]
The cutoff argument in PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md
proves that \(G\in C^1\), and that the pointwise identity
\[
\frac12G'(s)+\nu Y(s)^2+N(W(s))+\frac14X(s)^2=0
\]
holds for every \(s\), where
\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]
In particular, this pointwise identity is justified under the polynomial tails above; it is not being inferred merely from its period average. The similarity-periodicity makes \(G\) periodic, so it attains a maximum.

## 2. Stretching estimate with the sharp Sobolev constant

Use the row-velocity convention \(A_{ik}=\partial_k W_i\) for the \(3\times3\) matrix field \(A=\nabla W\). Pointwise, the cubic integrand is
\[
\partial_jW_k\,\partial_kW_i\,\partial_jW_i
=\sum_{j,k} A_{kj}(A^{\mathsf T}A)_{jk}
=\langle A^{\mathsf T},A^{\mathsf T}A\rangle_F.
\]
Therefore, by Cauchy--Schwarz and submultiplicativity,
\[
|\langle A^{\mathsf T},A^{\mathsf T}A\rangle_F|
\le \|A\|_F\|A^{\mathsf T}A\|_F
\le \|A\|_F\|A\|_{\mathrm{op}}\|A\|_F
\le \|A\|_F^3.
\]
Integrating gives \(|N(W)|\le\int_{\mathbb R^3}|A|^3\,dy=\|A\|_3^3\).

The sharp scalar Sobolev inequality in \(\mathbb R^3\) is
\[
\|f\|_6\le C_S\|\nabla f\|_2,
\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
For a matrix field \(A\), Kato's inequality
\(|\nabla|A||\le|\nabla A|\) gives the same constant:
\[
\|A\|_6\le C_S\|\nabla A\|_2.
\]
Interpolating \(L^2\) and \(L^6\),
\[
\|A\|_3^3
\le \|A\|_2^{3/2}\|A\|_6^{3/2}
\le C_S^{3/2}\|A\|_2^{3/2}\|\nabla A\|_2^{3/2}.
\]
Plancherel gives \(\|\nabla A\|_2=\|\nabla^2W\|_2=\|\Delta W\|_2\)
for the full Hessian norm. Consequently,
\[
|N(W(s))|
\le C_S^{3/2}X(s)^{3/2}Y(s)^{3/2},
\qquad
C_S^{3/2}=\frac{2}{3^{3/4}\pi}.
\]

## 3. Evaluate at maximum enstrophy

Choose \(s_*\) where the periodic \(C^1\) function \(G=X^2\) attains its
maximum. Then \(G'(s_*)=0\). For a nonzero decaying profile, \(X_*>0\);
also \(Y_*>0\), since \(\Delta W(s_*)=0\) and decay would otherwise force
\(W(s_*)=0\). The pointwise identity yields
\[
\nu Y_*^2+\frac14X_*^2
=-N(W(s_*))
\le |N(W(s_*))|
\le C_S^{3/2}X_*^{3/2}Y_*^{3/2}.
\]
Put \(r=Y_*/X_*>0\) and divide by \(X_*^2\):
\[
X_*\ge C_S^{-3/2}
\left(\nu r^{1/2}+\frac14r^{-3/2}\right).
\]
The expression in parentheses has its unique minimum where
\[
\frac{\nu}{2}r^{-1/2}-\frac38r^{-5/2}=0,
\qquad
r_*^2=\frac{3}{4\nu}.
\]
At this minimizer,
\[
\nu r_*^{1/2}+\frac14r_*^{-3/2}
=\nu^{3/4}\left[
\left(\frac34\right)^{1/4}
+\frac{1}{\sqrt2\,3^{3/4}}
\right].
\]
Using \(C_S^{-3/2}=3^{3/4}\pi/2\), the two bracket terms simplify exactly:
\[
\frac{3^{3/4}\pi}{2}
\left[
\frac{3^{1/4}}{4^{1/4}}
+\frac{1}{\sqrt2\,3^{3/4}}
\right]
=\frac{3\pi}{2\sqrt2}+\frac{\pi}{2\sqrt2}
=\sqrt2\,\pi.
\]
Therefore every nontrivial profile in this class satisfies the explicit bound
\[
\boxed{\displaystyle
\max_s\|\nabla W(s)\|_{L^2(\mathbb R^3)}
\ge \sqrt2\,\pi\,\nu^{3/4}.}
\]

## 4. Interpretation and limitations

- This is a necessary lower bound on the peak profile enstrophy amplitude. A certified upper bound below \(\sqrt2\pi\nu^{3/4}\) rules out a candidate in this profile class.
- The constant uses the sharp scalar Sobolev inequality and Kato's inequality for the tensor field \(\nabla W\); no unspecified Gagliardo–Nirenberg constant remains.
- The cutoff proof is needed because \(W=O(|y|^{-1})\) need not belong to \(L^2\). The required \(L^2\) quantities are \(\nabla W\) and \(\nabla^2W\).
- This does not show that a profile exists, that the bound is attained, or that the profile generates smooth finite-energy initial data. Passing the threshold is necessary, not sufficient.

## 5. Reproduction

Run research/check_periodic_profile_amplitude_threshold.py.
The script checks the one-variable minimizer, the sharp Sobolev constant against its Aubin–Talenti extremizer, and the simplification to \(\sqrt2\pi\nu^{3/4}\). It does not compute or certify a Navier–Stokes profile.
