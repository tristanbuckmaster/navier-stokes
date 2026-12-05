# Periodic DSS profile tail selection from weak annular rescaling

**Date:** 2026-12-05
**Status:** exact conditional asymptotic theorem for the unforced 3D profile equation.
**Scope:** classifies uniform homogeneous leading tails of similarity-time-periodic profiles; it is not a profile construction or a blow-up theorem.

## 1. Profile equation and tail hypothesis

Let \(W:\mathbb R\times\mathbb R^3\to\mathbb R^3\) be a smooth, divergence-free solution of
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nu>0.
\]
Assume discrete similarity closure with period \(S>0\) and a fixed orthogonal map \(Q\in O(3)\):
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]

For some \(\alpha>0\), suppose there is an angular amplitude
\(A\in C^1_s C^2_\theta\) such that
\[
W(s,r\theta)=r^{-\alpha}A(s,\theta)+o(r^{-\alpha})
\]
uniformly in \(s\in[0,S]\) and \(\theta\in S^2\). Equivalently, on every compact annulus
\(K\Subset\mathbb R^3\setminus\{0\}\),
\[
W_R(s,z):=R^\alpha W(s,Rz)
\longrightarrow
V(s,z):=|z|^{-\alpha}A(s,z/|z|)
\]
uniformly as \(R\to\infty\).

The limit \(V\) is divergence-free, homogeneous of degree \(-\alpha\), and inherits the same orthogonal period closure. Uniformity in similarity time is essential.

## 2. Weak annular rescaling removes pressure and derivative-tail assumptions

Take any \(\Psi\in C_c^\infty(\mathbb R^3\setminus\{0\};\mathbb R^3)\) and put
\(\Phi=\nabla_z\times\Psi\). Then \(\nabla\cdot\Phi=0\). Test the profile equation against
\(\eta(s)\Phi(y/R)\), where \(\eta\in C_c^\infty(\mathbb R)\), and change variables \(y=Rz\).
After dividing by \(R^{3-\alpha}\), the weak identity is
\[
\begin{aligned}
0={}&
\left\langle \partial_s W_R+
\tfrac12(z\cdot\nabla_z W_R+W_R),\,\eta\Phi\right\rangle\\
&-\nu R^{-2}\left\langle W_R,\,\eta\Delta_z\Phi\right\rangle
-R^{-1-\alpha}\left\langle W_R\otimes W_R,\,\eta\nabla_z\Phi\right\rangle .
\end{aligned}
\tag{1}
\]
The pressure term vanishes exactly because \(\nabla\cdot\Phi=0\). The diffusion term has coefficient \(R^{-2}\), and the convection term has coefficient \(R^{-1-\alpha}\); both tend to zero for \(\alpha>0\), since \(W_R\) is uniformly bounded on the support of the test.

The time derivative and the dilation derivative in (1) are interpreted distributionally and moved onto \(\eta\) and \(\Phi\) by integration by parts. Uniform convergence \(W_R\to V\) is enough to pass to the limit. Hence
\[
\nabla_z\times\left(
\partial_s V+\tfrac12(z\cdot\nabla_z V+V)
\right)=0
\tag{2}
\]
on \(\mathbb R\times(\mathbb R^3\setminus\{0\})\).

Since \(V\) is homogeneous of degree \(-\alpha\), \(z\cdot\nabla_zV=-\alpha V\). With
\(\Omega_V=\nabla_z\times V\), (2) becomes the exact transport ODE
\[
\boxed{\quad
\partial_s\Omega_V+\frac{1-\alpha}{2}\Omega_V=0.
\quad}
\tag{3}
\]
## 3. Consequences of discrete similarity closure

Equation (3) gives
\[
\Omega_V(s+S,\cdot)
=e^{-(1-\alpha)S/2}\Omega_V(s,\cdot).
\]
The orthogonal closure of \(V\) implies
\[
\Omega_V(s+S,z)=\det(Q)\,Q\Omega_V(s,Q^{-1}z).
\]
The \(L^2\) norm on every centered annulus is invariant under this transformation. Therefore, if \(\alpha\ne1\), the exponential factor in (3) must have unit modulus while being a positive real number different from one. It follows that
\[
\boxed{\alpha\ne1\quad\Longrightarrow\quad\nabla\times V=0.}
\tag{4}
\]

If \(\alpha=1\), (3) instead says that \(\Omega_V\) is independent of \(s\). For any \(s_1,s_2\), the difference \(U=V(s_1)-V(s_2)\) is homogeneous of degree \(-1\), divergence-free and curl-free. Since the punctured three-space is simply connected, write \(U=\nabla h\). Homogeneity forces \(h(r,\theta)=a(\theta)\log r+b(\theta)\); the absence of a \(\log r\) term in the angular component of \(\nabla h\) forces \(a\) to be constant, say \(c\). Harmonicity then gives \(\Delta h=r^{-2}(\Delta_{S^2}b+c)=0\). Integrating over \(S^2\) yields \(c=0\), and \(b\) is harmonic on the sphere and hence constant. Thus \(U=0\). Consequently
\[
\boxed{\alpha=1\quad\Longrightarrow\quad V(s,z)=V(0,z).}
\tag{5}
\]
Thus the critical \(r^{-1}\) leading angular tail of an exact DSS profile is stationary in similarity time. The orthogonal closure further requires \(V(0,z)=QV(0,Q^{-1}z)\).

## 4. Classification of the curl-free exceptions

For \(\alpha\ne1\), (4) and \(\nabla\cdot V=0\) imply that \(V=\nabla h\) for a harmonic scalar \(h\) on the punctured space. The potential can be chosen homogeneous of degree \(k=1-\alpha\), so
\[
h(r,\theta)=r^k a(\theta),\qquad
\Delta_{S^2}a+k(k+1)a=0.
\]
The spherical-harmonic eigenvalues are \(\ell(\ell+1)\), \(\ell=0,1,2,\ldots\). Hence
\(k=\ell\) or \(k=-\ell-1\). Since \(\alpha>0\), the only nonzero-gradient possibilities are
\[
\alpha=\ell+2,\qquad \ell=0,1,2,\ldots.
\]
The \(k=0\), \(\alpha=1\) branch gives only a constant potential and therefore zero velocity.

The \(\ell=0\), \(\alpha=2\) harmonic-gradient exception is removed by the global divergence-free condition. For every \(R>0\), smoothness and incompressibility of \(W\) on all of \(\mathbb R^3\) give
\[
\int_{|z|=1}W_R(s,z)\cdot n\,dS_z
=R^{\alpha-2}\int_{|y|=R}W(s,y)\cdot n\,dS_y=0.
\]
Uniform convergence on the unit sphere therefore gives zero flux for \(V\). At \(\alpha=2\), the only spherical mode is \(\ell=0\), so \(h=c|z|^{-1}\) and \(V=-c|z|^{-2}n\). Its unit-sphere flux is \(-4\pi c\), forcing \(c=0\). Thus the monopole mode cannot occur for a globally smooth divergence-free profile.

It follows that a nonzero uniform homogeneous leading tail can occur only in these cases:
- \(\alpha=1\): a vortical tail, with angular amplitude independent of \(s\);
- \(\alpha=3,4,5,\ldots\): a curl-free harmonic-gradient tail of multipole order \(\ell=1,2,3,\ldots\).

In particular, for \(0<\alpha<3\), \(\alpha\ne1\), the limit \(V\) must vanish. This uses global smoothness and incompressibility to eliminate the otherwise admissible radial monopole at \(\alpha=2\).
## 5. The three-dimensional logarithmic energy endpoint

The kinetic-energy cutoff endpoint in three dimensions corresponds to \(\alpha=3/2\). Here
\[
k=1-\alpha=-\frac12,\qquad k(k+1)=-\frac14.
\]
The harmonic-potential equation would require
\[
\Delta_{S^2}a-\frac14a=0.
\]
Multiplying by \(a\) and integrating over the sphere gives
\[
-\int_{S^2}|\nabla_{S^2}a|^2\,d\theta
-\frac14\int_{S^2}|a|^2\,d\theta=0,
\]
so \(a=0\). Thus \(V=0\).

**Corollary.** An exact smooth unforced DSS profile cannot have a nonzero uniform leading homogeneous tail
\[
W(s,r\theta)=r^{-3/2}A(s,\theta)+o(r^{-3/2})
\]
under the stated hypotheses. This conclusion does not require the additional assumptions
\(\nabla W=O(r^{-5/2})\) or \(q=O(r^{-3})\) used by the independent energy-cutoff argument in
LOG_ENDPOINT_REMAINDER_OBSTRUCTION.md.

This does not rule out a smaller \(o(r^{-3/2})\) tail, a logarithmically modulated tail whose rescaled limit is zero, a non-uniform asymptotic, or an asymptotic with no single homogeneous leading term.

## 6. Why the proof is robust

- Pressure is removed exactly by divergence-free test fields; no pressure decay or gauge is assumed.
- The Laplacian is transferred to the test function, so no pointwise second-derivative tail bound is needed.
- The convection term is written in divergence form using \(\nabla\cdot W=0\), so only the velocity tail is used.
- The time derivative is handled distributionally; no asymptotic estimate for \(\partial_sW\) is assumed.
- The only large-radius convergence assumption is the uniform homogeneous leading-tail limit on compact annuli.

The result applies to exact profiles. For an approximate profile with residual \(\mathcal R\), an additional certified condition is needed to make the rescaled weak residual tend to zero; small residual in an unscaled norm is not sufficient.

## 7. Relation to the existing tail audits

HOMOGENEOUS_TAIL_DILATION_COEFFICIENT.md identifies the energy-drift cancellation at \(\alpha=1\). The present result derives the same exponent selection directly from the profile PDE, without pairing with \(W\) or assuming finite kinetic energy. It also proves that the \(\alpha=1\) leading coefficient is stationary in similarity time.

LOG_ENDPOINT_REMAINDER_OBSTRUCTION.md excludes the \(\alpha=3/2\) tail using a localized energy identity and extra derivative/pressure bounds. The present weak-annular argument removes those extra bounds for an exact uniform homogeneous leading tail. The two proofs are independent checks with different hypotheses and mechanisms.

## 8. Scope and proof obligations

- Uniformity in \(s\) and angle is required; pointwise-in-\(s\) asymptotics do not suffice.
- The limit amplitude must have enough angular regularity for the curl and harmonic-potential classification.
- The profile must satisfy the exact unforced equation and close after one similarity period up to a fixed orthogonal map.
- Logarithmic or oscillatory tails without a nonzero homogeneous rescaled limit are not covered.
- No profile is constructed, no numerical certificate is verified, and no smooth finite-energy initial datum or finite-time blow-up solution is produced.

**Research value:** this is a certificate-ready far-field selection rule. A proposed exact DSS profile with a nonzero \(r^{-1}\) tail must have a similarity-time-independent leading coefficient; a proposed \(r^{-3/2}\) homogeneous tail is impossible under the stated assumptions.

## 9. Approximate-profile residual criterion

The same conclusion extends to an approximate profile only when its residual vanishes at the annular scale used in the proof. Suppose a smooth divergence-free \(W\), with the same exact orthogonal period closure and uniform homogeneous tail, satisfies
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=\mathcal R.
\]
Set
\[
\mathcal R_R(s,z):=R^\alpha\mathcal R(s,Rz).
\]
The normalized weak identity (1) acquires precisely the additional pairing
\[
\int_0^S\!\int_K \eta(s)\,\mathcal R_R(s,z)\cdot
(\nabla_z\times\Psi(z))\,dz\,ds.
\]
Thus the minimal residual hypothesis for this argument is that this pairing tends to zero for every compactly supported smooth \(\eta\) and \(\Psi\) on every compact annulus \(K\Subset\mathbb R^3\setminus\{0\}\). Equivalently, \(\nabla_z\times\mathcal R_R\to0\) in distributions on the annular space-time region. Gradient components of the residual are invisible to these tests and can be absorbed into the pressure.

A convenient sufficient condition, for any \(1\le p\le\infty\) (with \(3/p:=0\) when \(p=\infty\)), is
\[
R^{\alpha-3/p}
\|\mathcal R\|_{L^p((0,S)\times RK)}\longrightarrow0.
\tag{6}
\]
Indeed, change of variables gives
\[
\|\mathcal R_R\|_{L^p((0,S)\times K)}
=R^{\alpha-3/p}
\|\mathcal R\|_{L^p((0,S)\times RK)}.
\]
In particular, a uniform pointwise tail bound
\( |\mathcal R(s,y)|\le C|y|^{-\beta}\) on large annuli, with \(\beta>\alpha\), gives a residual margin of order \(R^{\alpha-\beta}\). At \(\beta=\alpha\), this estimate gives no decay; for \(\beta<\alpha\), it grows. A residual norm on a fixed bounded set does not certify the required far-field limit.

Under the displayed residual condition, the limiting curl equation (3), the DSS selection rule, and the \(\alpha=3/2\) exclusion follow unchanged. This is a route for auditing approximate numerical profiles, not a claim that any currently published approximate profile satisfies (6). A finite-radius residual bound alone is insufficient: the decay or distributional convergence must be certified as \(R\to\infty\).

## 10. Reproduction

Run **python3 -B research/check_periodic_homogeneous_tail_selection.py**. The exact-rational checker validates the weak-annular rescaling powers, the approximate-profile residual scaling, the \(\alpha=3/2\) harmonic obstruction, and the discrete exceptional harmonic-potential exponents. It checks algebraic bookkeeping only; the weak-PDE argument above is the mathematical proof.


## 11. Suggested formal lemma decomposition

A Lean development can separate the argument into small declarations:
1. A scaling lemma for the annular test field and the \(R^{-2}\), \(R^{-1-\alpha}\) remainder powers.
2. A weak-limit lemma taking \(W_R\to V\) uniformly on compact annuli and deriving curl of the limiting linear profile operator equal to zero.
3. A homogeneity lemma converting that curl equation to the scalar-coefficient ODE for \(\nabla\times V\).
4. An orthogonal-period monodromy lemma proving the curl vanishes for \(\alpha\ne1\).
5. A spherical-harmonic classification lemma for curl-free, divergence-free homogeneous fields.
6. A critical-exponent corollary showing the \(\alpha=1\) tail is similarity-time independent and the \(\alpha=3/2\) tail vanishes.

Keep the PDE distributional argument separate from the finite-dimensional rational checker. A formalized scaling identity does not replace the hypotheses needed for uniform asymptotic convergence or the analytic spherical-harmonic classification.
