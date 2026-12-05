# Residual-aware vorticity enstrophy identity for DSS profiles

**Date:** 2026-12-05

**Status:** exact conditional identity and a posteriori residual bound; not a profile-existence or blow-up theorem
**Target:** smooth unforced 3D incompressible Navier–Stokes in backward discretely self-similar variables.

## 1. Profile equation and residual

Use the backward variables \(s=-\log(T-t)\), \(y=x/\sqrt{T-t}\), and
\(u(t,x)=(T-t)^{-1/2}W(s,y)\). The profile equation is

\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]

For an approximate profile, define its residual by

\[
\mathcal R=\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q.
\]

The pressure may be any sufficiently regular scalar field: only
\(\nabla\times\mathcal R\) enters below, so gradient errors are removed.

Set \(\Omega=\nabla\times W\), and define the stretching
\[
\mathcal S(s)=\int_{\mathbb R^3}(\Omega\cdot\nabla)W\cdot\Omega\,dy.
\]

## 2. Curl the residual equation

For divergence-free \(W\), the standard identities are
\[
\nabla\times((W\cdot\nabla)W)
=(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W,
\]
and
\[
\nabla\times((y\cdot\nabla)W)
=(y\cdot\nabla)\Omega+\Omega.
\]
Consequently,
\[
\nabla\times\mathcal R
=\partial_s\Omega-\nu\Delta\Omega
+(W\cdot\nabla)\Omega-(\Omega\cdot\nabla)W
+\tfrac12(y\cdot\nabla)\Omega+\Omega.
\]

Pair with \(\Omega\) in space. The transport term vanishes by
\(\nabla\cdot W=0\). In three dimensions,
\[
\tfrac12\int (y\cdot\nabla\Omega)\cdot\Omega\,dy
=-\tfrac34\|\Omega\|_2^2,
\]
so the combined similarity terms \(\tfrac12(y\cdot\nabla)\Omega+\Omega\)
contribute \(+\tfrac14\|\Omega\|_2^2\). Integration by parts in the
viscous term gives \(\nu\|\nabla\Omega\|_2^2\). Therefore
\[
\boxed{
\mathcal S(s)=\tfrac12\frac{d}{ds}\|\Omega(s)\|_2^2
+\nu\|\nabla\Omega(s)\|_2^2
+\tfrac14\|\Omega(s)\|_2^2
-\langle\nabla\times\mathcal R(s),\Omega(s)\rangle.
}
\tag{1}
\]

The sign of the residual term is important. It is subtracted from the
stretching required by the exact profile balance.

## 3. Period-integrated identity

Integrating (1) over a time period \([0,S]\) yields
\[
\boxed{
\begin{aligned}
\int_0^S\mathcal S(s)\,ds
={}&\nu\int_0^S\|\nabla\Omega\|_2^2\,ds
+\tfrac14\int_0^S\|\Omega\|_2^2\,ds\\
&+\tfrac12\big(\|\Omega(S)\|_2^2-\|\Omega(0)\|_2^2\big)
-\int_0^S\langle\nabla\times\mathcal R,\Omega\rangle\,ds.
\end{aligned}}
\tag{2}
\]

For an exact profile, \(\mathcal R=0\). If it is periodic up to a fixed
orthogonal isometry \(Q\in O(3)\),
\[
W(s+S,y)=QW(s,Q^{-1}y),
\]
then \(\Omega(s+S,y)=\det(Q)Q\Omega(s,Q^{-1}y)\), so the enstrophy norm
is periodic and the endpoint term in (2) vanishes. Thus every nonzero
exact profile in this decay class must satisfy
\[
\boxed{
\int_0^S\int_{\mathbb R^3}(\Omega\cdot\nabla)W\cdot\Omega\,dy\,ds
=\nu\int_0^S\|\nabla\Omega\|_2^2\,ds
+\tfrac14\int_0^S\|\Omega\|_2^2\,ds>0.
}
\tag{3}
\]

The identity is invariant under orientation-reversing isometries as well:
the vorticity acquires a factor \(\det(Q)\), which appears twice in the
stretching scalar and disappears.

## 4. Quantitative residual test for a computed profile

Let
\[
A=\|\Omega\|_{L^2((0,S)\times\mathbb R^3)},\quad
B=\|\nabla\Omega\|_{L^2((0,S)\times\mathbb R^3)},\quad
C=\|\nabla\times\mathcal R\|_{L^2((0,S)\times\mathbb R^3)}.
\]
Cauchy–Schwarz applied to (2) gives
\[
\int_0^S\mathcal S(s)\,ds
\ge \nu B^2+\tfrac14A^2
+\tfrac12(E(S)-E(0))-CA,
\quad E(s)=\|\Omega(s)\|_2^2.
\]

If the candidate closes periodically (including up to a fixed orthogonal
isometry), then \(E(S)=E(0)\). In that case, the check
\[
C\le\theta A,\qquad 0\le\theta<\tfrac14,
\]
certifies positive integrated stretching, with the explicit margin
\[
\int_0^S\mathcal S(s)\,ds
\ge \nu B^2+(\tfrac14-\theta)A^2.
\]
For example, \(C\le A/8\) leaves a margin of at least
\(\nu B^2+A^2/8\).

This is an a posteriori consistency test, not a substitute for the
certificate's full inequalities. A numerical candidate must supply a
rigorous upper bound for \(C\), a rigorous lower bound for \(A\), and
period closure (or a bound for the endpoint defect). A residual bound on
\(\mathcal R\) alone is insufficient unless it controls
\(\nabla\times\mathcal R\).

## 5. Cutoff justification at the profile's borderline velocity decay

A sufficient uniform-in-\(s\) set of spatial bounds is
\[
|W(y)|\lesssim(1+|y|)^{-1},\quad
|\nabla W(y)|\lesssim(1+|y|)^{-2},\quad
|\Omega(y)|\lesssim(1+|y|)^{-2},\quad
|\nabla\Omega(y)|\lesssim(1+|y|)^{-3},
\]
together with \(s\mapsto\Omega(s)\in C^1([0,S];L^2)\). These imply
\(\Omega,\nabla\Omega\in L^2\), and
\(|(\Omega\cdot\nabla)W\cdot\Omega|\lesssim |y|^{-6}\), which is
integrable in three dimensions.

For a radial cutoff at radius \(R\), the boundary fluxes vanish:
- transport: \(R^2\,|W|\,|\Omega|^2=O(R^{-3})\);
- similarity drift: \(R^2\,R\,|\Omega|^2=O(R^{-1})\);
- diffusion: \(R^2\,|\Omega|\,|\nabla\Omega|=O(R^{-3})\).

Thus the vorticity identity needs no assumption that \(W\in L^2\);
the borderline \(O(|y|^{-1})\) velocity tail is compatible with this
enstrophy calculation. Curling also removes the pressure boundary term.
The decay and time-regularity hypotheses must still be checked for the
particular exact or approximate profile under study.

## 6. Relation to the velocity-form identity

For smooth decaying divergence-free fields,
\[
\|\Omega\|_2^2=\|\nabla W\|_2^2,\qquad
\|\nabla\Omega\|_2^2=\|\Delta W\|_2^2,
\]
and
\[
\int (W\cdot\nabla)W\cdot(-\Delta W)\,dy
=-\mathcal S(s).
\]
Moreover, integration by parts and \(\nabla\cdot W=0\) give the exact
residual-pairing equivalence
\[
\langle\nabla\times\mathcal R,\Omega\rangle
=\langle\mathcal R,\nabla\times\Omega\rangle
=\langle\mathcal R,-\Delta W\rangle.
\]
Thus the curl-residual estimate here and the velocity-residual estimate
in RESIDUAL_AWARE_PROFILE_ENSTROPHY_IDENTITY.md are two dual forms of the
same correction. This note adds the vorticity formulation, cutoff
justification for the \(O(|y|^{-1})\) velocity tail, and closure under
periodicity up to an orthogonal isometry. The zero-residual identity also
matches PERIODIC_SELF_SIMILAR_ENSTROPHY_BALANCE.md.

## 7. Scope and next verification step

This calculation does not construct a profile, prove the numerical
certificate, or establish stability. It gives a signed identity that any
exact profile must satisfy and a quantitative residual check for an
approximate one. The next useful certificate task is to determine whether
its supplied residual data control \(\|\nabla\times\mathcal R\|_{L^2}\)
and whether its period-closure bounds are strong enough to make (2)
decisive.

**Classification:** exact conditional identity; candidate-profile diagnostic;
not an independent proof of finite-time blow-up.
