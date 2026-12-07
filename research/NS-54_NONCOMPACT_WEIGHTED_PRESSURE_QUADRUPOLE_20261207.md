# Noncompact weighted-tail extension of the finite-energy pressure quadrupole

Date: 2026-12-07  
Task: NS-54  
Evidence: R1 conditional singular-kernel expansion with exact-rational tail-integral regression. The decay assumptions are stronger than finite energy alone.

## Theorem

Let \(T\in C^2(\mathbb R^3;\mathbb R^{3\times3})\) be symmetric and, for some \(\varepsilon>0\), satisfy
\[
|D^kT(y)|\le C_k(1+|y|)^{-4-\varepsilon-k},\qquad k=0,1,2.
\]
Then \(T\in L^1_1\), so
\[
S=\int_{\mathbb R^3}T(y)dy
\]
is well-defined. Let
\[
F=\partial_i\partial_jT_{ij},\qquad -\Delta p=F,
\]
with the canonical whole-space Newtonian pressure \(p=\partial_i\partial_jG*T_{ij}\), \(G(x)=1/(4\pi|x|)\). Then, as \(r=|x|\to\infty\),
\[
\boxed{p(r\omega)=\frac{3\,\omega^TS^\circ\omega}{4\pi r^3}+O(r^{-4}),\qquad S^\circ=S-\frac{\operatorname{tr}S}{3}I.}
\]
The constant depends on \(C_0,C_1,C_2,\varepsilon\), and the weighted first moment of \(T\). This extends the compact-stress result NS-51 to a class of smooth noncompact stresses, but not to arbitrary \(L^1\) or arbitrary finite-energy data.

## Proof outline with the singular region handled explicitly

For \(z\ne0\),
\[
K_{ij}(z)=\partial_i\partial_jG(z)
=\frac{3z_iz_j-|z|^2\delta_{ij}}{4\pi|z|^5},
\]
whose spherical mean vanishes componentwise. Distributionally, \(\partial_i\partial_jG\) is the principal-value kernel plus its standard local delta term. Split the convolution at large \(r=|x|\) into three regions.

**Core: \(|y|\le r/2\).** Here \(|x-y|\ge r/2\), so
\[
K(x-y)=K(x)+O(|y|r^{-4}).
\]
Since \(\int |y||T(y)|dy<\infty\), the Taylor remainder contributes \(O(r^{-4})\). Replacing \(\int_{|y|\le r/2}T\) by \(S\) costs
\[
|K(x)|\int_{|y|>r/2}|T(y)|dy=O(r^{-3}r^{-1-\varepsilon})=O(r^{-4-\varepsilon}).
\]

**Far region away from the kernel singularity: \(|y|>r/2\), \(|x-y|\ge r/4\).** The kernel is bounded by \(Cr^{-3}\), while the stress tail has mass \(O(r^{-1-\varepsilon})\). This contribution is \(O(r^{-4-\varepsilon})\).

**Near-singular region: \(|x-y|<r/4\).** Set \(z=x-y\). Then \(|y|\ge3r/4\), so \(|D^2T(y)|\le Cr^{-6-\varepsilon}\). Taylor-expand
\[
T(x-z)=T(x)-DT(x)[z]+O(r^{-6-\varepsilon}|z|^2).
\]
The constant term integrates to zero against the principal-value kernel on the centered ball because its spherical mean is zero. The linear term also integrates to zero because \(K(z)\) is even and \(z\) is odd. The quadratic remainder is bounded by
\[
Cr^{-6-\varepsilon}\int_0^{r/4}\rho^{-3}\rho^2\rho^2d\rho
=O(r^{-4-\varepsilon}).
\]
The local delta contribution is \(O(|T(x)|)=O(r^{-4-\varepsilon})\).

Combining the regions gives \(p(x)=K(x):S+O(r^{-4})\). Finally,
\[
K(x):S=\frac{3\omega^TS\omega-\operatorname{tr}S}{4\pi r^3}
=\frac{3\omega^TS^\circ\omega}{4\pi r^3}.
\]

## Navier–Stokes interpretation

For a sufficiently smooth velocity with \(T=u\otimes u\), the stated decay assumptions follow, for example, from velocity and derivative decay roughly faster than \(r^{-2-\varepsilon/2}\). Under these stronger assumptions, the finite-energy pressure far field has no monopole or dipole and its first possible term is the anisotropic stress quadrupole. The integrated-stress energy bound from NS-52 applies to this coefficient.

This gives a conditional route for treating noncompact positive-time tails: prove the required weighted C2 bounds for the actual solution, then the same quadrupole matching and energy bounds hold. Viscous smoothing alone is not cited as a proof of these global weighted estimates; they must be established for the chosen data/class.

## Limitations

- The assumptions on \(D^kT\) are explicit and substantially stronger than \(u\in L^2\). Finite energy alone does not imply this theorem's pointwise weighted C2 decay.
- The result controls the far-field pressure, not the local pressure gradient or vortex stretching in a potential singular core.
- It does not identify the Alpöge–Buckmaster profile's quadrupole, construct an outer gluing, verify the external certificate, or prove blow-up.

## Validation

Run `python3 research/test_ns54_noncompact_weighted_pressure_quadrupole.py -v`. The checker verifies the exact radial tail integrals and the power counting for the three convolution regions for integer \(\varepsilon\) examples.
