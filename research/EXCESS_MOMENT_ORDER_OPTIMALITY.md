# Optimality of the second-moment Sobolev closure

**Date:** 2026-12-05
**Status:** analytical comparison of a one-parameter family of necessary profile bounds.
**Scope:** proves optimality only within the stated pointwise-matrix, Sobolev-interpolation, and period-peak closure family.

Let \(W\) be a smooth divergence-free similarity-periodic profile, with vorticity \(\Omega\), strain \(S_W\), largest strain eigenvalue \(\lambda\), and
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,\qquad r=A/B.
\]
Assume
\[
\overline{\int\Omega\cdot S_W\Omega}
=\nu A+\tfrac14B.
\tag{1}
\]
Set
\[
Y_*=\sup_{s\in[0,S]}\|\Delta W(s)\|_2<\infty,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]

## 1. Lower strain moments

For every \(s\geq0\), Rayleigh's inequality and (1) imply
\[
F(s):=\overline{\int(\lambda-\tfrac14-s)_+|\Omega|^2}
\geq\nu A-sB.
\tag{2}
\]
For \(q=1\), (2) at \(s=0\) gives
\[
M_1:=\overline{\int(\lambda-\tfrac14)_+|\Omega|^2}\geq\nu A.
\]
For \(1<q\leq4\), multiply (2) by \(q(q-1)s^{q-2}\) and integrate over \(0\leq s\leq\delta\), where \(\delta=\nu A/B\). The identity
\[
\int_0^\infty s^{q-2}(y-s)_+\,ds
=\frac{y^q}{q(q-1)},\qquad y\geq0,
\]
and Tonelli's theorem give
\[
\boxed{
M_q:=\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}
\geq\frac{(\nu A)^q}{B^{q-1}}.
}
\tag{3}
\]
## 2. Pointwise matrix constant

Write \(S_W\) for the symmetric strain and \(K\) for the skew part of \(\nabla W\). Since \(S_W\) is trace-free,
\[
\lambda_+^2\leq\tfrac23|S_W|_F^2,\qquad
|K|_F^2=\tfrac12|\Omega|^2,\qquad
|\nabla W|_F^2=|S_W|_F^2+\tfrac12|\Omega|^2.
\]
Put \(s=|S_W|_F^2\), \(k=|\Omega|^2/2\), and \(t=k/s\) when \(s>0\). For \(1\leq q\leq4\),
\[
\frac{\lambda_+^q|\Omega|^2}{|\nabla W|_F^{q+2}}
\leq
2\left(\frac23\right)^{q/2}
\frac{t}{(1+t)^{(q+2)/2}}.
\]
The right side is maximized at \(t=2/q\). Thus
\[
\boxed{
\lambda_+^q|\Omega|^2
\leq C_q|\nabla W|_F^{q+2},\qquad
C_q=\frac4q\left(\frac23\right)^{q/2}
\left(\frac q{q+2}\right)^{(q+2)/2}.
}
\tag{4}
\]
The case \(s=0\) is immediate because then \(\lambda=0\).

## 3. Sobolev interpolation and period averaging

For \(F=\nabla W\), interpolation between \(L^2\) and \(L^6\), followed by the sharp Sobolev inequality and Kato's inequality, gives
\[
\|F\|_{q+2}^{q+2}
\leq \|F\|_2^{(4-q)/2}\|F\|_6^{3q/2}
\leq C_S^{3q/2}X^{(4-q)/2}Y^{3q/2},
\]
where \(X(s)=\|\nabla W(s)\|_2\), \(Y(s)=\|\Delta W(s)\|_2\). For divergence-free decaying profiles,
\[
\overline{X^2}=B,\qquad \overline{Y^2}=A.
\]
Hölder with exponents \(4/(4-q)\) and \(4/q\), and \(Y^6\leq Y_*^4Y^2\), yields
\[
\overline{X^{(4-q)/2}Y^{3q/2}}
\leq B^{(4-q)/4}A^{q/4}Y_*^q.
\]
Consequently (4) implies
\[
\boxed{
M_q\leq C_qC_S^{3q/2}
B^{(4-q)/4}A^{q/4}Y_*^q.
}
\tag{5}
\]
## 4. Moment-order optimization

Combining (3) and (5) gives, for every \(1\leq q\leq4\),
\[
Y_*^2\geq
\frac{\nu^2r^{3/2}}{C_q^{2/q}C_S^3}.
\tag{6}
\]
The logarithmic derivative of the coefficient is
\[
\frac{d}{dq}\log(C_q^{2/q})
=\frac{2}{q^2}\log\left(\frac{q+2}{4}\right).
\]
It is negative for \(q<2\), zero at \(q=2\), and positive for \(q>2\). Therefore \(C_q^{2/q}\) has its unique minimum on \([1,4]\) at \(q=2\). Since \(C_2=1/3\), the largest coefficient obtainable from (6) is \(3/C_S^3\).

Thus increasing or decreasing the excess-moment order cannot improve this particular peak-\(Y_*\) closure. Improving it requires a sharper pointwise matrix inequality, a better Sobolev/Gagliardo--Nirenberg constant, or additional PDE information.

## 5. Unshifted moments and the universal peak floor

There is a stronger lower moment that uses the unshifted principal strain. Jensen's inequality with the enstrophy measure gives
\[
N_q:=\overline{\int\lambda^q|\Omega|^2}
\geq\frac{(\nu A+B/4)^q}{B^{q-1}}.
\tag{7}
\]
The same pointwise and Sobolev upper bounds as in (5) apply to \(N_q\), so
\[
\boxed{
Y_*^2\geq
\frac{(1/4+\nu r)^2}
{C_q^{2/q}C_S^3\sqrt r}.
}
\tag{8}
\]
The same derivative calculation proves that \(q=2\) is optimal in this unshifted family as well. At \(q=2\),
\[
Y_*^2\geq
\frac{3}{C_S^3}\frac{(1/4+\nu r)^2}{\sqrt r}.
\]
Since
\[
\inf_{r>0}\frac{(1/4+\nu r)^2}{\sqrt r}
=\frac{2\sqrt{3\nu}}9,\qquad
C_S^3=\frac4{3\sqrt3\,\pi^2},
\]
we recover
\[
\boxed{
Y_*^2\geq\frac{3\pi^2}{2}\sqrt\nu.
}
\tag{9}
\]

## 6. Scope

This establishes optimality of \(q=2\) only within the specified family \(1\leq q\leq4\), using the trace-free matrix estimate, scalar sharp Sobolev inequality, interpolation, and a period-peak bound on \(\|\Delta W\|_2\). It does not assert optimality among all possible analytic estimates, does not construct a profile, and does not prove blow-up. The estimate is intended to guide the DSS certificate audit and prevent unproductive searches for stronger bounds obtained merely by changing the moment exponent.
