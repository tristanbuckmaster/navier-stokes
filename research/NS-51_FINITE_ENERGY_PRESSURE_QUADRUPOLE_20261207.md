# Finite-energy pressure far field: the first allowed multipole is the stress quadrupole

Date: 2026-12-07  
Task: NS-51  
Evidence: R1 conditional multipole theorem with exact-rational tensor regression. This is a far-field matching constraint, not a Navier–Stokes blow-up result.

## Theorem

Let \(T\in L^1(\mathbb R^3;\mathbb R^{3\times3})\) be symmetric and compactly supported in \(B_R\), and let
\[
F=\partial_i\partial_jT_{ij},\qquad -\Delta p=F,
\]
with the canonical decaying Newtonian pressure
\[
p=\partial_i\partial_jG*T_{ij},\qquad G(x)=\frac1{4\pi|x|}.
\]
Define the integrated stress tensor
\[
S_{ij}=\int_{\mathbb R^3}T_{ij}(y)\,dy,
\qquad S^\circ=S-\frac{\operatorname{tr}S}{3}I.
\]
For \(|x|=r>2R\),
\[
\boxed{p(r\omega)=\frac{3\,\omega^TS^\circ\omega}{4\pi r^3}
+O\!\left(\frac{R\|T\|_{L^1}}{r^4}\right).}
\]
In particular the monopole \(r^{-1}\) and dipole \(r^{-2}\) terms vanish, and the first possible nonzero far-field pressure term is the degree-two quadrupole determined solely by the traceless integrated stress.

## Proof

For \(z\ne0\),
\[
K_{ij}(z):=\partial_i\partial_jG(z)
=\frac{3z_iz_j-|z|^2\delta_{ij}}{4\pi|z|^5}.
\]
Since \(p(x)=\int K_{ij}(x-y)T_{ij}(y)dy\), compact support and \(|x|>2R\) give the mean-value estimate
\[
|K_{ij}(x-y)-K_{ij}(x)|\le C\frac{|y|}{r^4}
\quad (|y|\le R).
\]
Consequently
\[
p(x)=K_{ij}(x)S_{ij}+O(Rr^{-4}\|T\|_1)
=\frac{3\omega_i\omega_jS_{ij}-\operatorname{tr}S}{4\pi r^3}
+O(Rr^{-4}\|T\|_1).
\]
The isotropic part of \(S\) cancels because \(3\omega^T(cI)\omega-3c=0\). This gives the stated formula. The leading angular factor is a pure spherical harmonic of degree two because \(S^\circ\) is trace-free.

## Navier–Stokes interpretation

For a smooth compactly supported divergence-free velocity, \(T=u\otimes u\) is the quadratic stress in the pressure Poisson equation. The leading pressure quadrupole is therefore fixed by the anisotropic integrated kinetic stress, not by an arbitrary exterior harmonic constant. If the integrated stress is isotropic, the quadrupole vanishes and the far field starts at a higher order.

This complements NS-50: finite-energy stress removes the degree-one dipole, while compact support plus a first-moment expansion identifies the first allowed term. For noncompact finite-energy data, compact support can be relaxed only with additional weighted-tail and local regularity assumptions sufficient to justify the kernel expansion; L1 stress alone is not claimed to provide the displayed O(r^-4) remainder.

For DSS profile-to-finite-energy gluing, any degree-two pressure coefficient must ultimately match the traceless integrated stress of the physical realization. A resonant logarithmic profile tail cannot simply be declared to be the far-field pressure of a compactly supported finite-energy stress; the outer transition must change or cancel it.

## Exact-rational tensor regression

Take \(S=\operatorname{diag}(1,2,3)\). Then \(\operatorname{tr}S=6\) and the leading angular numerator is
\[
3(\omega_1^2+2\omega_2^2+3\omega_3^2)-6.
\]
It equals \(-3\) on \(e_1\), \(0\) on \(e_2\), and \(3\) on \(e_3\). For \(S=cI\), it vanishes identically. The checker verifies these values and the trace-free identity exactly with rational arithmetic.

## Limitations

- The theorem assumes compact support of the stress; it is not asserted for arbitrary L1 stress without additional moment/tail hypotheses.
- It identifies a far-field pressure coefficient but does not construct a Navier–Stokes velocity with a desired stress tensor.
- It does not show that the Alpöge–Buckmaster profile has a nonzero quadrupole, that its resonance matches this coefficient, or that a finite-energy gluing exists.
- It does not verify the certificate, establish profile existence or stability, or prove finite-time blow-up.

## Validation

Run `python3 research/test_ns51_finite_energy_pressure_quadrupole.py -v`.
