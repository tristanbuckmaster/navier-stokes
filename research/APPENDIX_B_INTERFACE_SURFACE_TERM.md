# Explicit surface-term coefficient for the Appendix B.1 interface objection

**Date:** 2026-12-05
**Scope:** independent calculation of the plane contribution described in upstream issue #3. This does not independently verify the complete inequality (B.20).

## 1. Axisymmetric test field

Choose the even compactly supported bump
\[
a(\xi)=
\begin{cases}
(1-\xi^2)^6,&|\xi|\le1,\\
0,&|\xi|>1.
\end{cases}
\]
It is \(C^5\), with \(a(0)=1\). Let
\[
\psi_\varepsilon(r,z)=\varepsilon z\,
a((r-1)/\varepsilon)a(z/\varepsilon),
\]
and define the axisymmetric divergence-free field with no swirl by
\[
v_r=-\frac1r\partial_z\psi_\varepsilon,\qquad
v_3=\frac1r\partial_r\psi_\varepsilon.
\]
On the plane \(z=0\), writing \(\xi=(r-1)/\varepsilon\),
\[
v_3=0,\qquad
\partial_rv_3=0,\qquad
\partial_zv_3=\frac{a'(\xi)}r.
\]
Hence \(|\nabla v_3|^2=a'(\xi)^2/r^2\) on that plane.

## 2. Exact surface contribution

For the jump \([\partial_zD]=1/(2r)\) stated in issue #3, the plane term is
\[
\begin{aligned}
J(\varepsilon)
&=\int_{z=0}\frac{|\nabla v_3|^2}{2r}\,dS\\
&=\pi\varepsilon\int_{-1}^1
\frac{|a'(\xi)|^2}{(1+\varepsilon\xi)^2}\,d\xi.
\end{aligned}
\]
Here \(dS=r\,dr\,d\theta\) and \(r=1+\varepsilon\xi\).

Since
\[
a'(\xi)=-12\xi(1-\xi^2)^5,
\]
the leading coefficient is exactly
\[
I:=\int_{-1}^1|a'(\xi)|^2\,d\xi
=144\int_{-1}^1\xi^2(1-\xi^2)^{10}\,d\xi
=\frac{25165824}{7436429}>0.
\]
For \(0<\varepsilon\le1/2\) and \(|\xi|\le1\),
\[
\left|(1+\varepsilon\xi)^{-2}-1\right|
=\frac{|2\varepsilon\xi+\varepsilon^2\xi^2|}
{(1+\varepsilon\xi)^2}
\le 10\varepsilon.
\]
Therefore
\[
\left|J(\varepsilon)-\pi I\varepsilon\right|
\le10\pi I\varepsilon^2,
\]
so the plane contribution is rigorously \(\pi I\varepsilon+O(\varepsilon^2)\) with a strictly positive leading coefficient.

## 3. What this does and does not establish

This independently verifies the positive order-\(\varepsilon\) surface term for one explicit even \(C^5\) bump. It is consistent with the scaling described in upstream issue #3.

It does **not** verify the complete bulk expression in (B.20), its sign, or the claimed \(O(\varepsilon^2)\) bulk remainder. Those require the exact integrand and all hypotheses of Proposition B.1 from the paper. The result is therefore a strengthened component of the counterexample audit, not a standalone disproof of Proposition B.1.

## 4. Reproduction

Run:
python3 -B research/check_appendix_b_surface_term.py

The script uses exact rational polynomial integration and checks the denominator error bound on a rational grid. The analytic pointwise estimate above proves the bound for all \(\varepsilon\in(0,1/2]\) and \(|\xi|\le1\).
