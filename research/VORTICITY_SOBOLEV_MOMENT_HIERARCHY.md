# Vorticity-stretching/Sobolev mixed-moment hierarchy

**Date:** 2026-12-05
**Status:** conditional necessary inequalities for smooth, decaying, similarity-periodic profiles; not a profile construction or blow-up theorem.

## 1. Profile class

Let \(W(s,y)\), \(q(s,y)\) solve the backward discretely self-similar profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with similarity-periodicity up to an orthogonal map \(Q\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
Assume, uniformly in \(s\),
\[
|\nabla^jW(s,y)|\le C(1+|y|)^{-1-j},\quad j=0,1,2,
\qquad |\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
Set
\[
\Omega=\nabla\times W,\quad
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
\lambda=\lambda_{\max}(S),
\]
and
\[
\overline F=P^{-1}\int_0^P F(s)\,ds,\quad
A=\overline{\|\nabla\Omega\|_2^2},\quad
B=\overline{\|\Omega\|_2^2}.
\]
For a nonzero profile, \(A,B>0\). Define
\[
X(s)=\|\Omega(s)\|_2=\|\nabla W(s)\|_2,\qquad
Y(s)=\|\nabla\Omega(s)\|_2=\|\Delta W(s)\|_2.
\]
The norm identities follow from divergence-free integration by parts and the stated tails.

## 2. Period-averaged vorticity identity

Taking curl gives
\[
\partial_s\Omega-\nu\Delta\Omega+(W\cdot\nabla)\Omega
-(\Omega\cdot\nabla)W
+\tfrac12(y\cdot\nabla)\Omega+\Omega=0.
\]
Multiply by a radial cutoff times \(\Omega\), integrate over space and one similarity period, then let the cutoff radius tend to infinity. Similarity-periodicity up to an orthogonal map cancels the time endpoint term. The viscous, transport, dilation, and stretching annular errors are respectively \(O(R^{-3})\), \(O(R^{-3})\), \(O(R^{-1})\), and absolutely integrable under the displayed tails. The dilation term contributes \(-3B/4\), while the final \(+\Omega\) contributes \(+B\). Hence
\[
\boxed{\quad
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu A+\tfrac14 B.
\quad} \tag{1}
\]

## 3. Jensen lower bounds for all positive-strain moments

Let \(\lambda_+=\max(\lambda,0)\) and define the probability measure
\[
d\mu(s,y)=\frac{|\Omega(s,y)|^2}{PB}\,ds\,dy.
\]
The Rayleigh quotient and (1) imply
\[
\mathbb E_\mu[\lambda_+]\ge\frac{\nu A+B/4}{B}.
\]
For every real \(q\ge1\), Jensen's inequality gives
\[
\boxed{\quad
\overline{\int\lambda_+^q|\Omega|^2\,dy}
\ge \frac{(\nu A+B/4)^q}{B^{q-1}}.
\quad} \tag{2}
\]
This step uses the full stretching identity and requires no global \(L^\infty\) strain cap.

## 4. Sobolev control and the mixed-moment hierarchy

The sharp homogeneous Sobolev constant in three dimensions is
\[
\|f\|_6\le C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]
Kato's inequality, \(\|\nabla S\|_2\le\|\nabla^2W\|_2=Y\), and the divergence-free norm identities imply
\[
\|S\|_6\le C_SY,\qquad \|\Omega\|_6\le C_SY,\qquad \|\Omega\|_2=X.
\]
For \(1\le q\le4\), put
\[
r_q=\frac{12}{6-q},\qquad \theta=\frac q4.
\]
Then \(q/6+2/r_q=1\), and interpolation gives
\[
\|\Omega\|_{r_q}
\le X^{1-q/4}(C_SY)^{q/4}.
\]
Using \(\lambda_+\le |S|_F\) and Hölder,
\[
\begin{aligned}
\int\lambda_+^q|\Omega|^2\,dy
&\le \|S\|_6^q\|\Omega\|_{r_q}^2\\
&\le C_S^{3q/2}X^{2-q/2}Y^{3q/2}.
\end{aligned}
\]
Averaging and combining with (2) yields
\[
\boxed{\quad
\overline{X^{\,2-q/2}Y^{\,3q/2}}
\ge
\frac{(\nu A+B/4)^q}{C_S^{3q/2}B^{q-1}},
\qquad 1\le q\le4.
\quad} \tag{3}
\]
Equivalently, the exact symbolic coefficient is
\[
\frac{1}{C_S^{3q/2}}=\frac{3^{3q/4}\pi^q}{2^q}.
\]

Special cases:
\[
\overline{X^{3/2}Y^{3/2}}
\ge \frac{3^{3/4}\pi}{2}(\nu A+B/4),
\]
\[
\boxed{\quad
\overline{XY^3}
\ge \frac{3\sqrt3\,\pi^2}{4}\frac{(\nu A+B/4)^2}{B},
\quad}
\]
\[
\overline{X^{1/2}Y^{9/2}}
\ge \frac{3^{9/4}\pi^3}{8}\frac{(\nu A+B/4)^3}{B^2},
\]
and
\[
\boxed{\quad
\overline{Y^6}
\ge \frac{27\pi^4}{16}\frac{(\nu A+B/4)^4}{B^3}.
\quad}
\]

## 5. Interpretation and limitations

These are necessary profile constraints, not sufficient conditions. A validated profile certificate can be checked against the inequalities using outward-rounded upper bounds for the mixed moments and lower bounds for \(A,B\). If a certified upper bound on any left-hand side lies below its required lower bound, that candidate is excluded from this profile class.

The hierarchy does not itself supply upper bounds for the mixed moments. In particular, control of only \(\overline{X^2}=B\) and \(\overline{Y^2}=A\) cannot bound \(\overline{Y^6}\): temporal concentration can keep the second moment fixed while making the sixth moment arbitrarily large. A new PDE estimate controlling temporal concentration is still required.

The polynomial tails and cutoff limits must be proved for the actual candidate profile. No finite-grid computation alone verifies them.
