# Conditional Sobolev upper bound for the enstrophy-weighted strain second moment

**Date:** 2026-12-05
**Status:** conditional PDE estimate from standard Sobolev interpolation and divergence-free Fourier identities. Not a profile construction or blow-up theorem.

## 1. Target quantity

For a smooth, divergence-free, spatially decaying similarity profile \(W(s,y)\), define
\[
\Omega=\nabla\times W,\qquad S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),
\]
\[
A(s)=\|\nabla\Omega(s)\|_2^2,\qquad B(s)=\|\Omega(s)\|_2^2.
\]
Let the similarity-time period be \(P\), and write
\[
\bar A=P^{-1}\int_0^P A(s)\,ds,\qquad
\bar B=P^{-1}\int_0^P B(s)\,ds>0,
\]
with \(A_*=\operatorname*{ess\,sup}_{s\in[0,P]}A(s)\) and \(B_*=\operatorname*{ess\,sup}_{s\in[0,P]}B(s)\).

The strain second moment under the enstrophy probability measure is
\[
Q=\frac1{\bar B P}\int_0^P\int_{\mathbb R^3}
|\Omega|^2\lambda_{\max}(S)^2\,dy\,ds.
\]
Since \(\lambda_{\max}(S)^2\le |S|_F^2\), it suffices to bound the integral with \(|S|_F^2\).

## 2. Spatial Sobolev estimate

Let \(C_\Omega,C_S\) be constants for the homogeneous Sobolev inequalities
\[
\|\Omega\|_6\le C_\Omega\|\nabla\Omega\|_2,\qquad
\|S\|_6\le C_S\|\nabla S\|_2.
\]
Interpolation between \(L^2\) and \(L^6\) gives
\[
\|S\|_3^2\le\|S\|_2\|S\|_6
\le C_S\|S\|_2\|\nabla S\|_2.
\]
Consequently, at each \(s\),
\[
\begin{aligned}
\int |\Omega|^2\lambda_{\max}(S)^2
&\le \|\Omega\|_6^2\|S\|_3^2\\
&\le C_\Omega^2 C_S
\|\nabla\Omega\|_2^2\|S\|_2\|\nabla S\|_2.
\end{aligned}
\]

For divergence-free fields on \(\mathbb R^3\), Plancherel gives
\[
\|S\|_2^2=\tfrac12\|\Omega\|_2^2,\qquad
\|\nabla S\|_2^2=\tfrac12\|\nabla\Omega\|_2^2.
\]
Indeed, for each Fourier frequency \(k\) with \(k\cdot\widehat W(k)=0\),
\[
|\operatorname{sym}(k\otimes\widehat W)|^2
=\tfrac12|k|^2|\widehat W|^2
=\tfrac12|k\times\widehat W|^2,
\]
and multiplying by \(|k|^2\) gives the differentiated identity.

Thus
\[
\boxed{
\int |\Omega|^2\lambda_{\max}(S)^2
\le \frac{C_\Omega^2C_S}{2}\,A(s)^{3/2}B(s)^{1/2}.
}
\]

## 3. Similarity-time averaging

The pointwise bounds \(A(s)\le A_*\), \(B(s)\le B_*\) imply
\[
A(s)^{3/2}B(s)^{1/2}
=A(s)\sqrt{A(s)B(s)}
\le A(s)\sqrt{A_*B_*}.
\]
Averaging and dividing by \(\bar B\) gives the certificate-ready conditional bound
\[
\boxed{
Q\le \widehat Q:=
\frac{C_\Omega^2C_S}{2}
\sqrt{A_*B_*}\,\frac{\bar A}{\bar B}.
}
\]
This estimate uses no \(L^\infty\) bound on the pointwise strain. It instead requires finite, rigorous time-supremum bounds for the enstrophy and its gradient, together with their period averages. It is conditional on the Sobolev regularity, decay, and Plancherel identities stated above.

## 4. Feeding the joint superlevel inequality

Let \(\kappa=\frac14+\nu\bar A/\bar B\) be the enstrophy-weighted mean lower bound for \(X=\lambda_{\max}(S)\), and let \(0\le c<\kappa\). If \(\widehat Q<\kappa^2\), the assumed profile class is impossible because Jensen requires \(Q\ge\kappa^2\). Otherwise the joint moment result gives
\[
\boxed{
\mu(X>c)\ge
\frac{(\kappa-c)^2}
{\widehat Q-\kappa^2+(\kappa-c)^2}.
}
\]
If a separate global cap \(M\) is also certified, take the maximum with \((\kappa-c)/(M-c)\).

This closes one conditional inference step: a rigorous bound on \(A_*,B_*,\bar A,\bar B\) yields an upper bound on the weighted strain second moment, which then yields a lower bound on the enstrophy mass above a strain threshold. It does **not** prove that the required time-supremum bounds follow from the unforced profile equation, nor does it produce a profile-specific numerical value of \(\widehat Q\).

## 5. Reproduction and scope

Run:
python3 -B research/check_strain_second_moment_sobolev_control.py

The script checks the time-supremum domination, the divergence-free Fourier factors, and the exact algebraic substitution into the joint tail bound. It does not prove Sobolev inequalities, profile regularity, time-supremum bounds, or blow-up.
