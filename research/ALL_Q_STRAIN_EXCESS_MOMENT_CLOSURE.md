# All-q strain-excess moment hierarchy with sharp pointwise matrix closure

**Date:** 2026-12-05
**Status:** analytic necessary-condition family for smooth periodic profiles; no numerical certificate or blow-up construction is claimed.

## 1. Setup and first-moment identity

Let \(W(s,y)\) be a smooth, divergence-free, \(T\)-periodic similarity profile with
sufficient spatial decay to justify the integrations below. Write
\[
\Omega=\nabla\times W,\qquad
S=\frac{\nabla W+(\nabla W)^{\mathsf T}}2,\qquad
K=\frac{\nabla W-(\nabla W)^{\mathsf T}}2,
\]
and
\[
A=\overline{\|\nabla\Omega\|_2^2},\qquad
B=\overline{\|\Omega\|_2^2}>0,\qquad
X_*=\sup_s\|\nabla W(s)\|_2,\qquad
Y_*=\sup_s\|\Delta W(s)\|_2.
\]
Here the overbar denotes the average over one similarity period. Let
\[
\lambda(y,s)=\lambda_{\max}(S(y,s)),\qquad
Z(y,s)=\left(\lambda(y,s)-\frac14\right)_+.
\]
The periodic enstrophy identity is
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega}
=\nu A+\frac14B.
\]
Since \(\Omega\cdot S\Omega\le\lambda|\Omega|^2
\le(\frac14+Z)|\Omega|^2\), it follows that
\[
\boxed{\overline{\int Z|\Omega|^2}\ge\nu A.}
\]
This first-moment inequality requires no global \(L^\infty\) bound on strain.

Normalize the space-time measure by \(B\):
\[
d\mu=\frac{|\Omega(s,y)|^2}{B}\,\frac{ds}{T}\,dy.
\]
It is a probability measure. Jensen's inequality therefore gives, for every
real \(q\ge1\),
\[
\boxed{
\overline{\int Z^q|\Omega|^2}
\ge\frac{(\nu A)^q}{B^{q-1}}.
}
\]
This is the lower half of the moment hierarchy.

## 2. Sharp pointwise matrix coefficient

At each point, \(\nabla W=S+K\), with \(S\) symmetric trace-free and \(K\)
skew-symmetric. In three dimensions,
\[
\lambda_+^2\le\frac23|S|_F^2,\qquad
|\Omega|^2=2|K|_F^2,\qquad
|\nabla W|_F^2=|S|_F^2+|K|_F^2.
\]
Because \(0\le Z\le\lambda_+\), put
\[
s=|S|_F^2,\qquad k=|K|_F^2,\qquad u=\frac{s}{s+k}.
\]
For every \(q\ge1\),
\[
Z^q|\Omega|^2
\le2\left(\frac23\right)^{q/2}s^{q/2}k
=2\left(\frac23\right)^{q/2}u^{q/2}(1-u)|\nabla W|_F^{q+2}.
\]
The scalar function \(u^{q/2}(1-u)\) has its maximum at
\(u=q/(q+2)\), where its value is
\[
\left(\frac{q}{q+2}\right)^{q/2}\frac2{q+2}.
\]
Consequently
\[
\boxed{
Z^q|\Omega|^2
\le C_{\rm mat}(q)|\nabla W|_F^{q+2},\qquad
C_{\rm mat}(q)=\frac4{q+2}
\left(\frac{2q}{3(q+2)}\right)^{q/2}.
}
\]
This coefficient is sharp for the pointwise algebraic class: equality in the
trace-free spectral bound is attained by strain eigenvalues
\((2a,-a,-a)\), and the optimizing skew magnitude satisfies \(k/s=2/q\).

## 3. Sobolev interpolation and the all-q closure

For \(1\le q\le4\), the exponent \(p=q+2\) lies in \([3,6]\). Interpolation
between \(L^2\) and \(L^6\) gives
\[
\|\nabla W\|_{q+2}^{q+2}
\le
\|\nabla W\|_2^{(4-q)/2}
\|\nabla W\|_6^{3q/2}.
\]
Use the three-dimensional Aubin–Talenti constant
\[
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},\qquad
\|F\|_6\le C_S\|\nabla F\|_2,
\]
with \(F=\nabla W\). Since
\(\|\nabla^2W\|_2=\|\Delta W\|_2\), we obtain at each phase
\[
\|\nabla W\|_{q+2}^{q+2}
\le C_S^{3q/2}
\|\nabla W\|_2^{(4-q)/2}
\|\Delta W\|_2^{3q/2}.
\]
Taking the period average and using the peak quantities \(X_*,Y_*\), then
combining with the Jensen lower bound, yields the family
\[
\boxed{
\frac{(\nu A)^q}{B^{q-1}}
\le
C_{\rm mat}(q)C_S^{3q/2}
X_*^{(4-q)/2}Y_*^{3q/2},
\qquad 1\le q\le4.
}
\]

### Explicit members

At \(q=1\),
\[
\nu A\le
\frac{8\sqrt2}{9\,3^{3/4}\pi}
X_*^{3/2}Y_*^{3/2}.
\]
At \(q=2\), \(C_{\rm mat}(2)=1/3\), recovering
\[
\frac{\nu^2A^2}{B}
\le\frac{4}{9\sqrt3\pi^2}X_*Y_*^3.
\]
At \(q=4\), \(C_{\rm mat}(4)=32/243\), and the peak-gradient factor drops out:
\[
\boxed{
\frac{(\nu A)^4}{B^3}
\le\frac{512}{6561\pi^4}Y_*^6.
}
\]
The \(q=4\) member is particularly convenient for checking a profile
certificate because it depends on the peak Laplacian norm but not on \(X_*\).

## 4. The continuum reduces to one explicit optimizing exponent

Define the dimensionless ratio
\[
\kappa=\frac{\nu A\sqrt{X_*}}
{B\,C_S^{3/2}Y_*^{3/2}},
\]
and the logarithmic constraint function
\[
L(q)=\log\left(
\frac{(\nu A)^q}
{B^{q-1}C_{\rm mat}(q)C_S^{3q/2}
 X_*^{(4-q)/2}Y_*^{3q/2}}
\right).
\]
The profile must satisfy \(L(q)\le0\) for every \(q\in[1,4]\). Differentiating
the explicit coefficient gives
\[
\frac{d}{dq}\log C_{\rm mat}(q)
=\frac12\log\left(\frac{2q}{3(q+2)}\right),
\]
and hence
\[
L'(q)=\log\left(
\kappa\sqrt{\frac{3(q+2)}{2q}}
\right),\qquad
L''(q)=-\frac1{q(q+2)}<0.
\]
Thus \(L\) is strictly concave and its maximum on \([1,4]\) is attained at
the clamped critical point
\[
\boxed{
q_*=
\begin{cases}
1,&\kappa\le\sqrt2/3,\[2mm]
\dfrac{6\kappa^2}{2-3\kappa^2},
&\sqrt2/3<\kappa<2/3,\[3mm]
4,&\kappa\ge2/3.
\end{cases}
}
\]
Therefore the entire continuum of moment constraints is equivalent to the
single optimized check
\[
\boxed{L(q_*)\le0.}
\]
This is useful for interval-certified profile data: enclose
\(A,B,X_*,Y_*\), propagate the enclosure through \(\kappa\) and \(q_*\), and
certify the maximum of \(L\) rather than sampling an arbitrary finite list
of exponents.

## 5. Certificate use and limitations

- A candidate smooth periodic profile must satisfy the optimized envelope,
  equivalently every member of the \(q\in[1,4]\) family.
- The pointwise matrix coefficient is sharp, but the combined Sobolev
  inequality is not claimed jointly sharp on the compatible strain subclass.
- The result uses no global pointwise strain cap.
- This is a necessary condition for a smooth periodic profile. It does not
  construct a profile, prove stability, verify the Alpöge–Buckmaster interval
  certificate, or establish finite-time blow-up.
- The exact-rational checker validates the pointwise optimization constants,
  interpolation exponents, and selected integer-q cases. It does not prove
  Jensen, Sobolev, the PDE identity, or the profile hypotheses.