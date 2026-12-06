# Expanding-window L3 tracking transfers DSS tail mass to physical blow-up

**Date:** 2026-12-06  
**Status:** exact conditional transfer lemma; it does not construct a profile or a Navier–Stokes solution.

## 1. Similarity scaling

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U(s,y)=W(s,y)+E(s,y).
\]
In dimension three, velocity \(L^3\) is scale invariant:
\[
\|u(t)\|_{L^3(B_L)}
=\|U(s)\|_{L^3(B_{L/\sqrt{\tau}})}.
\]
This follows by substituting \(x=\sqrt{\tau}y\): the amplitude contributes \(\tau^{-3/2}\) to the cubed norm and the volume contributes \(\tau^{3/2}\).

## 2. Expanding-window transfer theorem

Fix a physical radius \(L>0\) and a profile-tail radius \(R_0>0\). Write
\[
R_s=L/\sqrt{\tau(s)},\qquad
\mathcal A_s=\{y:R_0<|y|<R_s\}.
\]
Assume that for some \(c>0\) and \(C\geq0\), for every sufficiently large \(s\),
\[
\|W(s)\|_{L^3(\mathcal A_s)}^3
\ge c\log(R_s/R_0)-C,
\]
and that the tracking error satisfies
\[
\|E(s)\|_{L^3(\mathcal A_s)}
=o\!\left(\log(R_s/R_0)^{1/3}\right).
\]
Then
\[
\boxed{
\liminf_{t\uparrow T}
\frac{\|u(t)\|_{L^3(B_L)}}
{\log(L/(R_0\sqrt{T-t}))^{1/3}}
\ge c^{1/3}.
}
\]
In particular, the physical local \(L^3\) norm diverges as \(t\) approaches \(T\), so the solution cannot admit a continuation that is smooth (or merely uniformly \(L^3\)-bounded) on a neighborhood of the closed cylinder \([t_0,T]\times B_L\).

**Proof.** Since \(\mathcal A_s\) is contained in \(B_{R_s}\),
\[
\|U(s)\|_{L^3(B_{R_s})}
\ge \|U(s)\|_{L^3(\mathcal A_s)}
\ge \|W(s)\|_{L^3(\mathcal A_s)}
    -\|E(s)\|_{L^3(\mathcal A_s)}.
\]
The first term is at least \((c\log(R_s/R_0)-C)^{1/3}\); the second is little-o of \(\log(R_s/R_0)^{1/3}\). Divide by \(\log(R_s/R_0)^{1/3}\), take the lower limit, and use the exact \(L^3\) scaling identity. Since \(R_s\) tends to infinity, the lower bound diverges in physical time. QED.

## 3. How the logarithmic-density tail lemma supplies the profile bound

For
\[
A_s(r)=\int_{S^2}|rW(s,r\omega)|^3\,d\omega,
\]
the polar identity gives
\[
\|W(s)\|_{L^3(\mathcal A_s)}^3
=\int_{R_0}^{R_s}A_s(r)\frac{dr}{r}.
\]
Thus a uniform-in-\(s\) lower bound
\[
\int_{R_0}^{R}A_s(r)\frac{dr}{r}
\ge c\log(R/R_0)-C
\]
for all sufficiently large \(s\) and \(R\) in the required diagonal range implies the theorem's profile hypothesis. The logarithmic-density criterion supplies this when the good-radius set and angular lower bound are uniform enough in \(s\). A fixed-phase tail estimate alone is not enough.

## 4. Why the expanding window is essential

Local convergence \(U(s)\to W\) on every fixed ball does not control the expanding ball \(B_{L/\sqrt{\tau}}\). Nor does convergence on a fixed annulus transfer mass from arbitrarily large profile radii to a fixed physical ball. The theorem therefore isolates the precise missing input: a sub-logarithmic \(L^3\) tracking error on the expanding annulus.

This is stronger and more explicit than saying simply that the solution "converges to the profile." It also identifies a concrete quantity to seek in a stability theorem or numerical certificate.

## 5. Scope and non-claims

- The theorem is conditional on a uniform diagonal profile-tail lower bound and expanding-window error control.
- It does not show that the Alpöge–Buckmaster profile has this tail.
- It does not prove the stability theorem supplies the required expanding-window error.
- It does not infer uniformity in similarity time from pointwise DSS.
- It does not verify the unpublished numerical certificate.
- It is not an independent proof of blow-up.

**Conclusion.** A logarithmically growing profile \(L^3\) mass transfers to physical local \(L^3\) blow-up if the tracking error on the expanding similarity annulus is little-o of the logarithmic mass scale. This pinpoints a concrete, scale-correct stability obligation for the DSS route.
