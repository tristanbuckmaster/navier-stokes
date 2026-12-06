# Finite-energy obstruction to a global nonzero r^-1 DSS tail

**Date:** 2026-12-06  
**Status:** exact conditional obstruction; does not assess whether a particular certificate satisfies its hypotheses.

## Theorem

Let W:R^3->R^3 be measurable and suppose that for some nonzero a in L^3(S^2),
\[
W(r\omega)=r^{-1}a(\omega)+R(r,\omega),\qquad
\|rR(r,\cdot)\|_{L^3(S^2)}\longrightarrow0.
\]
Then W is not in L^3(R^3). More precisely, for sufficiently large R_1,
\[
\int_{R_1<|y|<R}|W(y)|^3\,dy
\ge \frac18\|a\|_{L^3(S^2)}^3\log(R/R_1).
\]

If, at a fixed pre-singular time t<T, a physical velocity is represented globally by the exact backward similarity transform
\[
u(t,x)=(T-t)^{-1/2}W\!\left(s,\frac{x}{\sqrt{T-t}}\right),
\]
then change of variables gives ||u(t)||_3=||W(s)||_3, including the value +infinity. Thus this nonzero tail forces u(t) not in L^3.

But every H^1(R^3) velocity belongs to L^3(R^3): Sobolev gives H^1 subset L^2 intersect L^6, and interpolation yields
\[
\|u\|_3\le \|u\|_2^{1/2}\|u\|_6^{1/2}<\infty.
\]
Therefore a global exact similarity reconstruction with this tail cannot also be an H^1 finite-energy velocity at any pre-singular time.

## Proof

The reverse triangle inequality on the sphere gives
\[
\|rW(r\cdot)\|_3\ge \|a\|_3-\|rR(r,\cdot)\|_3\ge\tfrac12\|a\|_3
\]
for all sufficiently large radii (or almost every radius for measurable representatives). Polar coordinates then imply
\[
\int_{R_1<|y|<R}|W|^3dy
=\int_{R_1}^R\frac{\|rW(r\cdot)\|_3^3}{r}\,dr
\ge\frac18\|a\|_3^3\log(R/R_1).
\]
The similarity scaling identity follows from x=sqrt(T-t)y: the cubic amplitude factor (T-t)^(-3/2) cancels the Jacobian (T-t)^(3/2). The final incompatibility follows from standard Sobolev embedding and interpolation.

## Consequence for blow-up proof audits

A nonzero r^-1 angular coefficient is a strong-L3 obstruction, but it is also incompatible with a global exact similarity representation of an H^1 finite-energy solution. This is not a contradiction to a construction that uses a localized profile, spatial cutoff, non-global matching region, or a correction that cancels the tail before the physical solution is assembled. Those mechanisms must be stated and their error estimates checked.

Do not combine these claims without an explicit bridge theorem: (1) the profile has a nonzero global r^-1 tail; (2) the physical solution is globally the exact similarity rescaling of that profile; (3) the physical solution is in H^1(R^3) at pre-singular times. At least one must be weakened or replaced by a precisely quantified localization/matching statement. The candidate proof audit should identify the physical reconstruction region, cutoff scale, correction norm, and whether the correction cancels the logarithmically divergent L3 tail.

## Scope and limitations

- The tail hypothesis is conditional; no candidate profile or certificate is verified here.
- The argument is for R^3. A periodic profile requires a separate domain-specific argument.
- A merely pointwise asymptotic expansion is insufficient; the stated strong angular remainder control is needed.
- This obstruction does not prove regularity or disprove any published construction. It identifies a compatibility condition that the exact reconstruction theorem must address.
