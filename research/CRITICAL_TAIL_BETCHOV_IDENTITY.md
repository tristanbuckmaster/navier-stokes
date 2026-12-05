# Betchov strain identity under critical r^{-1} tails

**Date:** 2026-12-05  
**Status:** conditional analytic lemma and sharpened necessary bound; not a profile-existence or blow-up theorem.  
**Purpose:** make the strain-stretching estimate compatible with the critical far-field decay expected of a backward discretely self-similar profile, rather than assuming Schwartz decay.

## 1. Critical-tail class

Let u: R^3 -> R^3 be smooth and divergence-free. Assume, uniformly outside a fixed ball,
\[
|u(x)|\le C(1+|x|)^{-1},\quad
|\nabla u(x)|\le C(1+|x|)^{-2},\quad
|\nabla^2u(x)|\le C(1+|x|)^{-3}.
\]
The field is smooth on compact sets. These hypotheses imply
\[
\nabla u\in L^2\cap L^3,\qquad
\nabla^2u\in L^2,\qquad
u\in L^6.
\]
In particular, all cubic gradient integrals below are absolutely convergent. The assumptions are consistent with a leading velocity tail r^{-1}A(theta) and its differentiated bounds; they are not inferred from the leading velocity bound alone.

Write
\[
A=\nabla u,\qquad S=\tfrac12(A+A^T),\qquad
\Omega=\tfrac12(A-A^T),\qquad \omega=\nabla\times u.
\]
Then S is symmetric and trace-free.

## 2. Betchov identity with explicit boundary control

Set F=(u dot nabla)u and
\[
N(u)=\int_{\mathbb R^3}
\partial_j u_k\,\partial_k u_i\,\partial_j u_i\,dx
=\int_{\mathbb R^3} A_{ij}A_{ik}A_{kj}\,dx.
\]
Repeated indices are summed.

First, on B_R,
\[
\partial_jF_i=(\partial_j u_k)(\partial_k u_i)
                 +u_k\partial_k\partial_j u_i.
\]
Therefore
\[
\int_{B_R}\partial_jF_i\,\partial_j u_i
=N_R+\frac12\int_{\partial B_R}|\nabla u|^2u\cdot n\,dS,
\]
where N_R is the integral defining N over B_R. A second integration by parts gives
\[
\int_{B_R}F\cdot(-\Delta u)
=\int_{B_R}\partial_jF_i\,\partial_j u_i
-\int_{\partial B_R}F\cdot\partial_nu\,dS.
\]
The critical-tail bounds imply
\[
\int_{\partial B_R}|\nabla u|^2|u|\,dS=O(R^{-3}),\qquad
\int_{\partial B_R}|F||\nabla u|\,dS=O(R^{-3}),
\]
because F=O(R^{-3}). Letting R tend to infinity yields
\[
N(u)=\int_{\mathbb R^3}F\cdot(-\Delta u)\,dx.
\]

Since div u=0, -Delta u=curl omega. The curl integration-by-parts boundary term is controlled by
\[
\int_{\partial B_R}|F||\omega|\,dS=O(R^{-3}).
\]
Thus
\[
N(u)=\int_{\mathbb R^3}\omega\cdot(\nabla\times F)\,dx.
\]
The identity
\[
\nabla\times((u\cdot\nabla)u)
=(u\cdot\nabla)\omega-(\omega\cdot\nabla)u
\]
and incompressibility give
\[
\int_{\mathbb R^3}\omega\cdot(u\cdot\nabla)\omega\,dx
=\frac12\lim_{R\to\infty}
 \int_{\partial B_R}|\omega|^2u\cdot n\,dS=0,
\]
where the boundary flux is O(R^{-3}). Since
omega_i omega_j partial_j u_i = omega dot S omega, it follows that
\[
\boxed{N(u)=-\int_{\mathbb R^3}\omega\cdot S\omega\,dx.}
\]

The pointwise algebraic identity
\[
\operatorname{tr}(A^TA^2)
=\operatorname{tr}(S^3)-\tfrac14\omega\cdot S\omega
\]
follows from A=S+Omega, tr S=0, and
\[
\Omega^2=\tfrac14(\omega\otimes\omega-|\omega|^2I).
\]
Because N(u)=integral tr(A^TA^2), combining the two representations gives the integrated Betchov identity
\[
\boxed{\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dx
=-\frac34\int_{\mathbb R^3}\omega\cdot S\omega\,dx,\qquad
N(u)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dx.}
\]
This is an integrated identity; the two cubic integrands are not pointwise equal.

## 2.1. Sobolev formulation of the Betchov identity

The Betchov identity itself needs less than the pointwise critical-tail bounds. A sufficient alternative is a smooth divergence-free representative with
\[
u\in L^6(\mathbb R^3),\qquad
\nabla u\in L^2(\mathbb R^3),\qquad
\nabla^2u\in L^2(\mathbb R^3).
\]
Equivalently, this is the natural dot-H1 intersect dot-H2 class with its L6 representative. Sobolev embedding gives
nabla u in L2 intersect L6, hence
nabla u in L3 intersect L(12/5), and omega in L2 intersect L6. In particular,
\[
F=(u\cdot\nabla)u\in L^2,\quad
\nabla F\in L^{3/2},\quad
u|\nabla u|^2\in L^1,\quad
u|\omega|^2\in L^1,\quad F\times\omega\in L^1.
\]
Using cutoffs chi_R with |nabla chi_R| bounded by C/R, the boundary errors in the preceding integrations by parts are bounded by R^{-1} times the corresponding L1 tail, or by R^{-1} norm(F)_2 norm(nabla u)_2. They therefore vanish. The same Betchov identity follows without pointwise asymptotic expansions.

This Sobolev formulation is enough for the cubic strain estimate and its norm interpolation. It does not, by itself, justify the weighted y dot nabla W integration in the self-similar profile enstrophy identity. That drift identity still requires its own weighted-tail or equivalent boundary control. The pointwise r^{-1}, r^{-2}, r^{-3} class above supplies such control.

## 3. Strain norms and the sharp cubic estimate

For divergence-free fields in this decay class, integration by parts (or the Fourier multiplier identity) gives
\[
\|S\|_2^2=\tfrac12\|\nabla u\|_2^2,\qquad
\|\nabla S\|_2^2=\tfrac12\|\Delta u\|_2^2.
\]
The second equality follows by applying the first to each derivative partial_k u, which is again divergence-free, and using
\[
\|\nabla^2u\|_2=\|\Delta u\|_2.
\]

For every symmetric trace-free 3 by 3 matrix,
\[
|\operatorname{tr}(S^3)|\le \frac1{\sqrt6}|S|^3.
\]
This constant is sharp: equality occurs for eigenvalues proportional to (2,-1,-1). Hence
\[
|N(u)|\le\frac4{3\sqrt6}\|S\|_3^3.
\]
Apply the scalar Gagliardo-Nirenberg inequality to |S|, using
\[
|\nabla|S||\le|\nabla S|:
\]
\[
\|S\|_3\le C_{GN}\|S\|_2^{1/2}\|\nabla S\|_2^{1/2}
=\frac{C_{GN}}{\sqrt2}
 \|\nabla u\|_2^{1/2}\|\Delta u\|_2^{1/2}.
\]
Consequently,
\[
\boxed{|N(u)|\le
\frac{C_{GN}^3}{3\sqrt3}
\|\nabla u\|_2^{3/2}\|\Delta u\|_2^{3/2}.}
\]
The factor 1/(3 sqrt(3)) is exactly
(4/(3 sqrt(6))) times 2^{-3/2}. It improves the generic tensor estimate with the same scalar C_GN by 3 sqrt(3).

## 4. Consequence for a periodic backward profile

Suppose W(s,y) is a smooth, similarity-time-periodic solution of
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
and the critical-tail bounds above hold uniformly in s, with
q=O(|y|^{-2}), sufficient time regularity to differentiate
\|\nabla W(s)\|_2^2, and the corresponding boundary terms vanishing.
The same cutoff estimates justify the profile enstrophy identity
\[
\frac12\frac{d}{ds}X(s)^2+\nu Y(s)^2+N(W(s))
+\frac14X(s)^2=0,
\quad
X=\|\nabla W\|_2,\quad Y=\|\Delta W\|_2.
\]
For a nontrivial profile, at a maximum s_* of X over a period, the strain estimate gives
\[
\nu Y_*^2+\frac14X_*^2
\le \frac{C_{GN}^3}{3\sqrt3}X_*^{3/2}Y_*^{3/2}.
\]
Minimizing over Y_*/X_*>0 yields
\[
\boxed{\max_s\|\nabla W(s)\|_2
\ge \frac{3\sqrt3}{C_{GN}^3}
\left(\frac{4\nu}{3}\right)^{3/4}.}
\]

This is a necessary lower bound for a profile in the stated class. It is not a contradiction, does not construct a profile, and does not prove blow-up. The actual Alpoge-Buckmaster profile must still be shown to satisfy the differentiated critical-tail and time-regularity hypotheses. In particular, a bound W=O(r^{-1}) alone is insufficient.

## 5. Boundary-flux audit

Under the critical tail u=O(r^{-1}), nabla u=O(r^{-2}),
nabla^2u=O(r^{-3}), the surface fluxes used above have the rates
\[
\begin{aligned}
R^2|u||\nabla u|^2&=O(R^{-3}),\\
R^2|F||\nabla u|&=O(R^{-3}),\\
R^2|F||\omega|&=O(R^{-3}),\\
R^2|u||\omega|^2&=O(R^{-3}),\\
R^2|u||\nabla u|&=O(R^{-1}),\\
R^2|q||\Delta u|&=O(R^{-3}),\\
R^3|\nabla u|^2&=O(R^{-1}).
\end{aligned}
\]
The cubic-gradient, vorticity-strain, and Hessian-square volume tails are O(R^{-3}). These estimates explain exactly why the boundary terms vanish; no Schwartz decay is needed for this lemma.

## 6. Outstanding verification obligations

1. Check the actual profile theorem and certificate for uniform bounds on W, nabla W, nabla^2 W and the pressure tail.
2. Check the required similarity-time regularity and uniformity before taking period averages or maximizing X(s).
3. Keep the profile enstrophy identity's drift boundary estimates separate from the Betchov identity; proving one does not automatically prove the other.
4. Fix a rigorous value or bound for the scalar C_GN before using the threshold numerically.

**Conclusion:** the sharp strain-stretching estimate is valid for the explicit critical r^{-1} tail class, subject to the stated regularity. This closes a decay-assumption gap in the strain estimate, but applying it to the proposed blow-up profile still requires checking the paper's actual tail hypotheses.
