# Sharp kinetic-energy bound for the far-field pressure-quadrupole gradient

Date: 2026-12-07  
Task: NS-53  
Evidence: R1 algebraic estimate with exact-rational regression. The far-field expansion and its differentiated remainder are conditional on compact support (or stronger smooth weighted-tail hypotheses).

## Statement

Let \(u\in L^2(\mathbb R^3)\), and let
\[
S=\int u\otimes u\,dx\succeq0,\qquad E=\frac12\operatorname{tr}S,
\qquad A=S-\frac{\operatorname{tr}S}{3}I.
\]
The quadrupole term in the compact-stress pressure expansion is
\[
p_2(x)=\frac{3}{4\pi}\frac{x^TAx}{|x|^5}
=\frac{3\,\omega^TA\omega}{4\pi r^3}.
\]
For every \(r>0\) and \(\omega\in S^2\),
\[
\boxed{|p_2(r\omega)|\le\frac{E}{\pi r^3},\qquad
|\nabla p_2(r\omega)|\le\frac{3E}{\pi r^4}.}
\]
Both constants are optimal over the cone of positive-semidefinite integrated stress tensors. In particular, the far-field quadrupole pressure and its gradient are uniformly bounded by the conserved/dissipated kinetic-energy scale wherever the multipole expansion is valid.

## Proof

Write \(m=\operatorname{tr}S=2E\). Since \(S\succeq0\), its eigenvalues lie in \([0,m]\). Thus the eigenvalues of \(A=S-(m/3)I\) lie in \([-m/3,2m/3]\), and
\[
\|A\|_{op}\le\frac{2m}{3}.
\]
For unit \(\omega\), put \(q=\omega^TA\omega\). Then \(|q|\le2m/3\) and \(|A\omega|\le2m/3\). The pressure bound follows from
\[
|p_2|=\frac{3|q|}{4\pi r^3}
\le\frac{3}{4\pi r^3}\frac{2m}{3}
=\frac{m}{2\pi r^3}=\frac{E}{\pi r^3}.
\]

Differentiating the Cartesian expression gives
\[
\nabla p_2(r\omega)=\frac{3}{4\pi r^4}
\left(2A\omega-5q\omega\right).
\]
Decompose \(A\omega=q\omega+v\), where \(v\perp\omega\). Then
\[
|2A\omega-5q\omega|^2
=|2v-3q\omega|^2
=4|v|^2+9q^2
=4|A\omega|^2+5q^2.
\]
Using the two operator-norm bounds,
\[
4|A\omega|^2+5q^2
\le(4+5)\frac{4m^2}{9}=4m^2.
\]
Hence the bracket has norm at most \(2m\), and
\[
|\nabla p_2|\le\frac{3}{4\pi r^4}(2m)
=\frac{3E}{\pi r^4}.
\]

For \(S=\operatorname{diag}(m,0,0)\) and \(\omega=e_1\), both bounds are attained at the level of PSD tensors. This establishes optimality over the PSD cone. It is not claimed that exact rank-one \(S\) is attained by a nonzero smooth compactly supported divergence-free velocity.

## Differentiated far-field remainder

Under the compact-support hypothesis \(\operatorname{supp}T\subset B_R\) from NS-51, differentiating the Newtonian kernel expansion once more gives
\[
\nabla p(x)=\nabla p_2(x)+O(R\|T\|_1r^{-5}),\qquad r>2R,
\]
with an absolute dimensional constant. Therefore
\[
|\nabla p(x)|\le\frac{3E}{\pi r^4}+C\frac{R\|T\|_1}{r^5}.
\]
For noncompact positive-time Navier–Stokes solutions, compact support is generally lost immediately. The displayed remainder is not asserted without a separate differentiated weighted-tail estimate.

## Relevance and limitation

This gives a quantitative far-field pressure-gradient control from total energy, potentially useful for closing outer-boundary terms in localized energy or enstrophy identities. It does not control pressure gradients in the singular core, does not bound vortex stretching there, and does not establish a continuation criterion or blow-up.

## Validation

Run `python3 research/test_ns53_pressure_quadrupole_gradient_energy_bound.py -v`. The checker verifies the pressure and gradient inequalities for rational PSD diagonal tensors and rational unit directions, including the rank-one extremizer and isotropic zero case.
