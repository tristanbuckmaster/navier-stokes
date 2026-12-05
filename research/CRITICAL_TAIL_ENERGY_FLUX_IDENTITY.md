# Critical-tail radial energy flux and finite-part identity

**Date:** 2026-12-05

**Status:** conditional exact identity for a smooth periodic backward profile; not a profile-existence or blow-up theorem.

**Purpose:** replace a one-sided cutoff-flux argument with a paired, renormalized radial balance that is compatible with the critical \(r^{-1}\) tail.

## 1. Profile class and hypotheses

Let \(\nu>0\), \(P>0\), and let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) and \(q:\mathbb R\times\mathbb R^3\to\mathbb R\) be smooth and solve
\[
\partial_s W+\frac12 W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\nu\Delta W,
\qquad \nabla\cdot W=0.
\]
Assume periodicity up to an orthogonal isometry \(U\):
\[
W(s+P,y)=U W(s,U^{-1}y),\qquad U^\mathsf TU=I.
\]
Assume uniform-in-\(s\) bounds
\[
|W(s,y)|\le C(1+|y|)^{-1},\quad
|\nabla W(s,y)|\le C(1+|y|)^{-2},\quad
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]
These are the strong-profile bounds relevant to the Alpöge–Buckmaster profile theorem; its normalized profile has \(\nu=1\). The argument below uses no second-derivative bound on \(W\).

## 2. Pressure normalization

The gradient bound implies that, for each \(s\), \(q(s,r\theta)\) has a limit \(c(s)\) as \(r\to\infty\), independent of \(\theta\). Indeed, the radial tail integral is bounded by
\[
\int_r^\infty C(1+\rho)^{-3}\,d\rho
 \le \frac{C}{2(1+r)^2},
\]
and the difference between two directions on the sphere of radius \(r\) is at most \(C\pi r(1+r)^{-3}=O(r^{-2})\). Hence
\[
|q(s,y)-c(s)|\le C'(1+|y|)^{-2}.
\]
Subtracting \(c(s)\) does not change the pressure flux, because
\[
\int_{\partial B_R}W\cdot n\,dS
=\int_{B_R}\nabla\cdot W\,dy=0.
\]
Thus the boundary pressure term may be estimated using \(q-c(s)\), without imposing an extra pressure-decay hypothesis.
## 3. Exact finite-radius identity

Define
\[
E(R)=\int_0^P\int_{B_R}|W|^2\,dy\,ds,\qquad
G(R)=\int_0^P\int_{B_R}|\nabla W|^2\,dy\,ds,
\]
and
\[
S(R)=\int_0^P\int_{\partial B_R}|W|^2\,dS\,ds.
\]
By the coarea formula, \(E'(R)=S(R)\).

**Claim.** For every \(R>0\),
\[
\boxed{E(R)+4\nu G(R)=R E'(R)+\mathcal R(R),}
\]
where
\[
\begin{aligned}
\mathcal R(R)={}&
2\int_0^P\int_{\partial B_R}|W|^2W\cdot n\,dS\,ds\\
&+4\int_0^P\int_{\partial B_R}(q-c(s))W\cdot n\,dS\,ds\\
&-4\nu\int_0^P\int_{\partial B_R}W\cdot\partial_nW\,dS\,ds.
\end{aligned}
\]
Under the stated pointwise bounds,
\[
|\mathcal R(R)|\le C_\nu R^{-1}\qquad(R\ge1).
\]

### Proof

Pair the profile equation with \(W\) and integrate over \([0,P]\times B_R\). The time derivative contributes
\[
\frac12\left[\int_{B_R}|W(P,y)|^2dy-\int_{B_R}|W(0,y)|^2dy\right]=0,
\]
because \(U\) is orthogonal and maps \(B_R\) onto itself.

The zeroth-order and dilation terms combine as
\[
\begin{aligned}
&\int_{B_R}\left(\frac12W+\frac12(y\cdot\nabla)W\right)\cdot W\,dy\\
&\qquad=\frac12\int_{B_R}|W|^2dy
+\frac14\int_{B_R}y\cdot\nabla|W|^2dy\\
&\qquad=-\frac14\int_{B_R}|W|^2dy
+\frac R4\int_{\partial B_R}|W|^2dS.
\end{aligned}
\]
Incompressibility gives the convective and pressure boundary terms
\[
\int_{B_R}(W\cdot\nabla)W\cdot W
=\frac12\int_{\partial B_R}|W|^2W\cdot n,
\qquad
\int_{B_R}\nabla q\cdot W
=\int_{\partial B_R}qW\cdot n.
\]
Finally,
\[
-\nu\int_{B_R}\Delta W\cdot W
=\nu\int_{B_R}|\nabla W|^2
-\nu\int_{\partial B_R}W\cdot\partial_nW.
\]
Combining these terms, integrating over one period, and multiplying by four gives the boxed identity. The boundary estimates are respectively \(O(R^{-1})\), \(O(R^{-1})\), and \(O(R^{-1})\), since the sphere has area \(4\pi R^2\), \(W=O(R^{-1})\), \(\nabla W=O(R^{-2})\), and \(q-c(s)=O(R^{-2})\).
## 4. Renormalized kinetic-energy law

The bounds imply \(E(R)=O(R)\) and \(G(R)\uparrow G_\infty<\infty\). Put \(F(R)=E(R)/R\). The exact identity gives
\[
F'(R)=\frac{R E'(R)-E(R)}{R^2}
=\frac{4\nu G(R)}{R^2}+O(R^{-3}).
\]
The right side is absolutely integrable on \([1,\infty)\), so \(F(R)\) has a finite limit \(L\ge0\). Integrating from \(R\) to infinity,
\[
F(R)=L-4\nu\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
+O(R^{-2}).
\]
Since \(G(\rho)\to G_\infty\), dominated convergence after the change of variables \(\rho=Rt\) gives
\[
R\int_R^\infty\frac{G(\rho)}{\rho^2}\,d\rho
=\int_1^\infty\frac{G(Rt)}{t^2}\,dt
\longrightarrow G_\infty.
\]
Therefore
\[
\boxed{E(R)=LR-4\nu G_\infty+o(1).}
\]
This is a finite-part identity, not merely an \(O(R)\) estimate.

If \(L=0\), then \(E(R)\to-4\nu G_\infty\). Since \(E(R)\ge0\) and \(G_\infty\ge0\), this forces \(G_\infty=0\). Hence \(\nabla W=0\) everywhere; spatial decay then gives \(W\equiv0\). Consequently every nonzero profile in this class satisfies
\[
\boxed{L=\lim_{R\to\infty}\frac{E(R)}R>0.}
\]
In particular, such a profile is not in \(L^2([0,P]\times\mathbb R^3)\).

## 5. A shell-wise tail consequence

Since \(E(R)=LR-4\nu G_\infty+o(1)\),
\[
\frac1R\int_R^{2R}S(\rho)\,d\rho
=\frac{E(2R)-E(R)}R\longrightarrow L.
\]
Thus for every sufficiently large \(R\), some \(r\in[R,2R]\) satisfies
\[
\int_0^P\int_{\partial B_r}|W|^2\,dS\,ds\ge \frac L2.
\]
Equivalently, along a sequence of radii,
\[
r^2\int_0^P\int_{\mathbb S^2}|W(s,r\theta)|^2\,d\theta\,ds
\ge \frac L2.
\]
The critical \(r^{-1}\) tail is therefore saturated in a period-averaged angular \(L^2\) sense along every sufficiently large dyadic shell. This is stronger than the upper bound \(|W|\lesssim r^{-1}\), but it is not a pointwise lower bound in \(s\) or \(\theta\).
## 6. Compatibility with two-term far-field expansions

Suppose, with uniformity and remainder control sufficient to integrate the square, that
\[
W(s,r\theta)=r^{-1}A(s,\theta)
+r^{-1-\delta}B(s,\theta)+o(r^{-1-\delta}).
\]
Set
\[
L_A=\int_0^P\int_{\mathbb S^2}|A|^2\,d\theta\,ds,\qquad
C_{AB}=\int_0^P\int_{\mathbb S^2}A\cdot B\,d\theta\,ds.
\]
The leading term gives \(L=L_A\). The cross term contributes
\[
2C_{AB}\int_{r_0}^Rr^{-\delta}\,dr
\]
to \(E(R)-L_AR\), up to terms from \(|B|^2\), the remainder, and the finite-radius interior.

The finite-part law in Section 4 requires \(E(R)-LR\) to converge to a finite limit. Therefore, whenever this cross term is the first uncancelled nonintegrable correction, its coefficient must vanish:
- \(0<\delta<1\): the \(R^{1-\delta}\) coefficient forces \(C_{AB}=0\);
- \(\delta=1\): the \(\log R\) coefficient forces \(C_{AB}=0\);
- \(\delta>1\): the cross term is integrable and contributes to the finite part, which must be consistent with \(-4\nu G_\infty\).

For \(0<\delta\le1/2\), the \(|B|^2\) term can itself be nonintegrable. A full asymptotic expansion is then needed to identify all cancellations; vanishing of \(C_{AB}\) alone is not sufficient. These are compatibility conditions on an assumed expansion, not a claim that such an expansion exists.

## 7. Relation to the cutoff identity

For a radial cutoff \(\chi_R(y)=\chi(y/R)\), the localized identity contains both
\[
-\frac14E_R,\qquad
-\frac14D_R,\quad
D_R=\int |W|^2\,y\cdot\nabla(\chi_R^2)\,dy.
\]
If \(W=r^{-1}A+o(r^{-1})\) uniformly on the annulus, then
\[
E_R=R C_\chi M_A+o(R),\qquad
D_R=-R C_\chi M_A+o(R),
\]
where \(C_\chi=\int_0^\infty\chi^2\,d\rho\) and
\(M_A=\int_{\mathbb S^2}|A|^2d\theta\) (with period averaging when appropriate). Hence the leading \(O(R)\) terms cancel in \(E_R+D_R\). The radial identity above resolves the spherical flux and its finite part under the stronger global profile bounds; it does not follow from the cutoff expansion alone.

## 8. Scope and proof-audit use

- This identity applies to the **strong smooth profile** with the stated pointwise decay and pressure-gradient bound. It does not apply directly to a weak profile unless the paper's regularity/decay upgrade has first been established.
- It does not verify the Alpöge–Buckmaster numerical certificate, its external Arb/FLINT checks, or the weak-to-strong profile upgrade.
- It does not construct a profile and does not prove finite-time blow-up by itself.
- Its immediate use is as a certificate-ready necessary diagnostic: enclose \(E(R)\), \(G(R)\), \(R E'(R)\), and the three boundary fluxes with outward-rounded intervals at increasing radii; check convergence of \(E(R)/R\) and the finite part \(E(R)-LR\).
- The result is a derived conditional identity. Literature novelty has not been established.

[executed on device: ip-10-75-48-125 (2c3917ff-0198-41ec-b4a7-65212d34f2ff)]
