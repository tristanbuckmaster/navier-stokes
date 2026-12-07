# NS-90-S1 — Critical scaling obstruction for the adjoint-observer transport mismatch

**Date:** 2026-12-07

**Base:** 966f670d4a07e538b20a5cc96c2cd62b5f8c0d33

**Parent:** NS-90, PR #1539 (head 852a95abef626a0f4a71acfce7dd084b43b01503)

**Evidence:** R1 analytic scaling obstruction and conditional estimates; R2 exact-rational scaling regression.

**Status:** Follow-up to the conditional PDE-level bridge; not a blow-up result.

## 1. Question

The NS-90 adjoint-observer estimate contains the nonnegative transport-mismatch bound
[
D_\rho(s)=\int_{\mathbb R^3}\rho_s|\eta|\,|\delta U|\,
             |\nabla\log\rho_s|\,dy.
]
Since \(\rho_s>0\),
[
D_\rho(s)=\int_{\mathbb R^3}|\eta|\,|\delta U|\,
             |\nabla\rho_s|\,dy.
]
This term arises when the actual drift \(b=b_*+\delta U\) is paired with an adjoint density transported by the reference drift \(b_*\). Divergence-freeness of \(\delta U\) moves the derivative onto the density; it does not make this term vanish.

The question is whether finite kinetic energy of the velocity error alone can control \(D_\rho\).

## 2. Main result: no energy-only bound on the full field class

**Proposition.** Let \(\rho\in C^1(\mathbb R^3)\) be strictly positive and suppose \(\nabla\rho(y_0)\ne0\) at some point. There exists a smooth compactly supported divergence-free seed \(\phi\) with
[
C_\phi=\int_{\mathbb R^3}|\nabla\times\phi(z)|\,|\phi(z)|\,dz>0.
]
For
[
\delta U_\lambda(y)=\lambda\phi(\lambda(y-y_0)),\qquad
\eta_\lambda=\nabla\times\delta U_\lambda
=\lambda^2(\nabla\times\phi)(\lambda(y-y_0)),
]
we have
[
\|\delta U_\lambda\|_2
=\lambda^{-1/2}\|\phi\|_2\longrightarrow0,
]
while
[
D_\rho(\lambda)
=\int |\eta_\lambda|\,|\delta U_\lambda|\,
          |\nabla\rho|\,dy
\longrightarrow |\nabla\rho(y_0)|C_\phi>0
\quad (\lambda\to\infty).
]
Consequently, there is no finite constant \(C(\rho)\) such that
[
D_\rho\le C(\rho)\|\delta U\|_2
]
for every smooth compactly supported divergence-free \(\delta U\) with \(\eta=\nabla\times\delta U\).

**Proof.** Set \(z=\lambda(y-y_0)\). The change of variables gives
[
D_\rho(\lambda)
=\int |\nabla\rho(y_0+z/\lambda)|\,
       |\nabla\times\phi(z)|\,|\phi(z)|\,dz.
]
The integrand is supported on the fixed compact support of \(\phi\). Continuity of \(\nabla\rho\) and dominated convergence therefore give the asserted positive limit. The kinetic-energy scaling follows from
[
\int |\lambda\phi(\lambda(y-y_0))|^2dy
=\lambda^{-1}\|\phi\|_2^2.
]
The ratio \(D_\rho(\lambda)/\|\delta U_\lambda\|_2\) diverges like a positive constant times \(\lambda^{1/2}\), disproving a uniform energy-only estimate. \(\square\)

A concrete admissible observer is the shifted Gaussian
[
\rho(y)=\pi^{-3/2}e^{-|y-a|^2},\qquad a\ne0,
]
with \(y_0=0\), for which \(\rho\) is a smooth positive probability density and \(\nabla\rho(0)=2a\rho(0)\ne0\).

One explicit seed can be obtained from a product bump. Choose nonconstant \(b\in C_c^\infty((-1,1))\) with an interval on which both \(b\) and \(b'\) are nonzero, put \(\chi(x)=b(x_1)b(x_2)b(x_3)\), and set
[
\phi=\nabla\times(0,0,\chi)
=(\partial_2\chi,-\partial_1\chi,0).
]
Then \(\nabla\cdot\phi=0\). On an open subset where \(b\) and \(b'\) are nonzero, both \(\phi\) and \(\nabla\times\phi\) are nonzero, so \(C_\phi>0\).

This is a field-space obstruction. It is not a construction of a Navier–Stokes trajectory, and it does not show that the signed transport term has a positive lower bound: \(D_\rho\) is the absolute-value upper bound used in the Kato estimate.

## 3. Two valid conditional controls

The obstruction does not mean that \(D_\rho\) is uncontrollable under stronger hypotheses.

If \(\nabla\rho\in L^\infty\) and \(\eta,\delta U\in L^2\), Cauchy–Schwarz gives
[
D_\rho
\le \|\nabla\rho\|_\infty
     \|\eta\|_2\|\delta U\|_2.
\tag{3.1}
]
The product on the right is scale-invariant under Navier–Stokes scaling. It is an energy–enstrophy product, not a consequence of the kinetic-energy norm alone.

Lorentz Hölder gives the critical alternative
[
D_\rho
\le \|\delta U\|_{L^{3,\infty}}
     \bigl\{|\eta|\,|\nabla\rho|\bigr\|_{L^{3/2,1}}
\le \|\delta U\|_{L^{3,\infty}}
     \|\nabla\rho\|_\infty
     \|\eta\|_{L^{3/2,1}},
\tag{3.2}
]
whenever the displayed norms are finite. The Lorentz exponents are conjugate:
\(1/3+1/(3/2)=1\).

For \(\delta U_\lambda=\lambda\phi(\lambda\cdot)\) and
\(\eta_\lambda=\lambda^2(\nabla\times\phi)(\lambda\cdot)\),
[
\|\delta U_\lambda\|_{L^{3,\infty}}
=\|\phi\|_{L^{3,\infty}},\qquad
\|\eta_\lambda\|_{L^{3/2,1}}
=\|\nabla\times\phi\|_{L^{3/2,1}}.
]
Thus (3.2) is scale-critical. It identifies additional regularity needed to estimate the transport mismatch; it does not supply that regularity for an actual solution.

## 4. Exact scaling table

For a field with amplitude \(\lambda^a\) in three dimensions, its \(L^p\) or Lorentz \(L^{p,q}\) norm scales as \(\lambda^{a-3/p}\). The relevant exponents are:

| Quantity | Amplitude power | Norm/integral | Scaling exponent |
|---|---:|---:|---:|
| \(\delta U_\lambda\) | 1 | \(L^2\) | \(-1/2\) |
| \(\eta_\lambda\) | 2 | \(L^2\) | \(+1/2\) |
| \(\delta U_\lambda\) | 1 | \(L^{3,\infty}\) | 0 |
| \(\eta_\lambda\) | 2 | \(L^{3/2,1}\) | 0 |
| \(|\eta_\lambda||\delta U_\lambda|\) | 3 | \(L^1\) | 0 |
| \(\|\eta_\lambda\|_2\|\delta U_\lambda\|_2\) | — | product | 0 |

The accompanying exact-rational checker verifies these scaling exponents and the Lorentz conjugacy. It does not numerically evaluate the profile integral or replace the dominated-convergence proof above.

## 5. Consequence for the NS-90 closure

The NS-90 scalar damping condition must retain the observer-drift mismatch unless a trajectory-specific estimate or a structural cancellation is proved. Finite kinetic energy by itself cannot absorb the absolute-value term \(D_\rho\) over the full smooth divergence-free field class.

The next proof obligation is therefore one of:

1. establish a same-trajectory critical bound for \(\|\delta U\|_{L^{3,\infty}}\) and the observer-weighted vorticity factor;
2. establish a suitable energy–enstrophy product bound with integrability in similarity time; or
3. derive and justify a signed commutator cancellation before taking absolute values.

This result strengthens the adversarial audit of the conditional observer bridge. It does not prove existence of the reference profile, the same-trajectory damping gap, finite-time breakdown, or Navier–Stokes blow-up.
