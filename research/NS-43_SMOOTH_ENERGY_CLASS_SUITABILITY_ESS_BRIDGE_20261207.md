# Smooth finite-energy DSS realizations are suitable: closing the ESS bridge

Date: 2026-12-07
Task: NS-43
Evidence: R1 conditional regularity bridge. This is not a profile construction or blow-up theorem.

## Hypotheses

Let T>0 and let W(s,y) be a smooth backward DSS profile whose physical realization
[
u(t,x)=(T-t)^{-1/2}W\left(-\log(T-t),\frac{x}{\sqrt{T-t}}\right)
]
is a classical solution of the unforced incompressible Navier–Stokes equations on [0,T), with canonical Leray pressure
[
p=\mathcal R_i\mathcal R_j(u_i u_j).
]
Assume
[
\sup_{s\ge s_0}\|W(s)\|_2\le M_2,\qquad
\sup_{s\ge s_0}\|\nabla W(s)\|_2\le M_1,\qquad
\sup_{s\ge s_0}\|W(s)\|_6\le M_6.
]
Assume the initial slice W(s0) is H1 and the physical realization agrees with the mild solution generated from its rescaled H1 initial datum (the good-slice/mild matching obligation in PR #1216).

## Theorem

Under these hypotheses, u is a suitable finite-energy weak solution on [0,T), and
[
u\in L^\infty(0,T;L^3(\mathbb R^3)).
]
Therefore the Escauriaza–Seregin–Šverák endpoint criterion implies regularity through T. If W is a nontrivial DSS orbit, this contradicts the backward DSS recurrence, because regularity at T implies
[
\sqrt{T-t}\,u(t,\sqrt{T-t}\,y)\longrightarrow0
]
locally uniformly in y, whereas a nonzero twisted DSS orbit cannot converge to zero.

## Proof

Put tau=T-t and s=-log(tau). Direct scaling gives
[
\|u(t)\|_2^2=\tau^{1/2}\|W(s)\|_2^2,\qquad
\|\nabla u(t)\|_2^2=\tau^{-1/2}\|\nabla W(s)\|_2^2,
\qquad
\|u(t)\|_3=\|W(s)\|_3.
]
Consequently
[
\|u\|_{L^\infty_tL^2_x}^2\le T^{1/2}M_2^2,
\qquad
\int_0^T\|\nabla u(t)\|_2^2dt
\le M_1^2\int_0^T(T-t)^{-1/2}dt
=2T^{1/2}M_1^2.
]
Thus u is in the finite-energy class. Interpolation gives
[
\|u(t)\|_3\le\|u(t)\|_2^{1/2}\|u(t)\|_6^{1/2}
=\|W(s)\|_2^{1/2}\|W(s)\|_6^{1/2}
\le M_2^{1/2}M_6^{1/2}.
]

The energy class also gives u in L^{10/3}((0,T) x R3): pointwise interpolation yields
[
\|u(t)\|_{10/3}^{10/3}
\le\|u(t)\|_2^{4/3}\|u(t)\|_6^2,
]
and Sobolev bounds the time integral of the right side by the energy norms. Hence u tensor u is in L^{5/3}, and the canonical Riesz pressure is in L^{5/3}. Holder gives pu and |u|^3 in L^{10/9}; all flux terms in the local energy identity are locally integrable.

Since u is classical on every compact subinterval of [0,T), the pointwise local energy identity holds there. Multiplying by a nonnegative compactly supported test function and integrating gives local energy equality, hence the suitable local energy inequality. The H1 initial trace and finite-energy bounds give the required initial trace/energy class. Thus u is suitable on [0,T). This step uses the canonical pressure; adding an arbitrary harmonic pressure gradient is not allowed.

The L-infinity-in-time L3 bound now meets the ESS endpoint hypothesis. Regularity through T forces the rescaled physical velocity to tend to zero on compact similarity-space sets. This contradicts nontrivial DSS recurrence.

## What this removes, and what it does not

This removes the separate suitability assumption in the zero-characteristic-limit contradiction **for the smooth classical profile class** once the L2 slice, uniform L2/L6/gradient bounds, canonical pressure, and physical mild matching are established.

It does not prove these hypotheses for the Alpöge–Buckmaster candidate. In particular, the weak Lean profile alone is not automatically classical; the actual certificate-to-smooth-profile implication and the good-slice identification remain separate gates. The argument does not address the nonzero moving-tail branch, where the global pressure dipole and solenoidal detector analysis applies.

## Exact exponent regression

Run `python3 research/test_dss_smooth_energy_suitability_exponents.py`. The test checks the self-similar scaling exponents, the energy time integral, the L2/L6-to-L3 interpolation exponents, and the pressure/flux Holder exponents using rational arithmetic. It is a consistency check, not a proof of the PDE local energy identity.
