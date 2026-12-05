# Fixed-torus domain scaling under backward self-similar coordinates

**Date:** 2026-12-05  
**Status:** exact domain-scaling audit; not a no-blow-up theorem on the torus.

## 1. Physical domain under the similarity map

Let the physical domain be the flat torus
\[
\mathbb T_L^3=\mathbb R^3/(L\mathbb Z)^3,
\]
and set \(\tau=T-t>0\), \(s=-\log(\tau/T)\), \(y=x/\sqrt\tau\). Under
\[
u(t,x)=\tau^{-1/2}W(s,y),
\]
a physical period vector \(Le_j\) in x becomes the period vector
\[
\ell(s)e_j,\qquad \ell(s)=L/\sqrt\tau=(L/\sqrt T)e^{s/2},
\]
in y. Thus the rescaled domain is the expanding torus \(\mathbb T_{\ell(s)}^3\), not a fixed torus. The lattice changes continuously with similarity time.

## 2. Consequence for profile formulations

A profile equation containing the similarity drift \(y\cdot\nabla W\) is naturally written on a fixed Euclidean space (or on a domain where this drift and the boundary conditions are compatible). It cannot simply be declared periodic on a fixed spatial torus: y is not a globally defined periodic coordinate and the rescaled physical lattice is time-dependent.

For a single spatial profile W(y) that is independent of s, compatibility with the physical torus at every similarity time would require W(y+ell(s)e_j)=W(y) for a continuum of values ell(s). Differences of such shifts give arbitrarily small translations in each coordinate direction. Continuity then forces W to be spatially constant. A decay or zero-mean normalization makes that constant zero.

This last argument is restricted to an s-independent spatial profile. It does **not** rule out an s-dependent profile W(s,y) on the expanding rescaled torus; that case requires a moving-lattice PDE and separate analysis.

## 3. Research implication

Do not transfer an R^3 backward-DSS profile theorem to the fixed physical torus alternative without an additional argument. A periodic-domain branch needs one of:
- a separate construction/regularity argument directly on the fixed physical torus;
- a blow-up construction formulated on the expanding rescaled torus, with the moving lattice and all associated terms controlled;
- a different coordinate/profile formulation compatible with the fixed physical lattice.

Fourier identities for fields on a fixed T^3 remain valid as standalone spatial identities. What is not automatic is inserting them into the Euclidean self-similar profile equation or identifying that fixed T^3 with the time-dependent rescaled physical torus.

## 4. Scope

This is a coordinate/domain compatibility obligation, not a theorem excluding blow-up on T^3. It does not contradict a construction that separately handles the expanding torus or the periodic-domain problem by another method.

## 5. Moving-lattice time derivative

If a smooth profile is represented on the expanding torus, its periodicity condition is
\[
W(s,y+\ell(s)e_j)=W(s,y).
\]
Differentiating this identity at fixed y gives the compatibility relation
\[
\partial_sW(s,y+\ell e_j)
+\ell'(s)\partial_jW(s,y+\ell e_j)
=\partial_sW(s,y),
\qquad \ell'(s)=\tfrac12\ell(s).
\]
Thus \(\partial_sW\) is not itself periodic in the naive fixed-coordinate sense unless the spatial derivative term vanishes. A correct moving-lattice formulation must retain this transport term (or pull back to a fixed reference torus and derive the corresponding drift/metric terms). This is the concrete boundary-condition term that is lost by simply reusing a fixed-T3 profile equation.

The relation is a chain-rule identity, not a contradiction: it does not force an s-dependent profile to be spatially constant.

## 5. Exact equation on fixed reference coordinates

There is a useful alternative: retain the fixed coordinate \(z=x/L\in\mathbb T^3\) and set
\[
u(t,x)=\tau^{-1/2}V(s,z),\qquad p(t,x)=\tau^{-1}P(s,z).
\]
A direct chain-rule calculation gives the exact equation
\[
\partial_sV+\tfrac12V
+\frac{\sqrt\tau}{L}\big((V\cdot\nabla_z)V+\nabla_zP\big)
=\frac{\nu\tau}{L^2}\Delta_zV,
\qquad \nabla_z\cdot V=0.
\]
The nonlinear/pressure coefficient is \(\sqrt\tau/L=(\sqrt T/L)e^{-s/2}\), while the diffusion coefficient is \(\nu\tau/L^2=(\nu T/L^2)e^{-s}\). Both vanish as \(s\to\infty\). Thus fixed-reference-torus variables do not yield the same autonomous Euclidean DSS profile equation; they yield a singularly changing balance whose leading equation is \(\partial_sV+V/2=0\).

This does not prove blow-up impossible. It shows that a fixed-torus blow-up construction must handle concentration on shrinking physical length scales, and that a nontrivial profile on a fixed reference torus cannot be obtained by simply copying the autonomous R^3 profile equation.
