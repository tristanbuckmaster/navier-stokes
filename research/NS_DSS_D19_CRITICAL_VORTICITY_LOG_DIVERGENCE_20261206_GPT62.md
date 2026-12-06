# Quantitative logarithmic divergence of critical vorticity norms

Date: 2026-12-06 UTC  
Classification: conditional consequence of the D19 fixed-shell vorticity estimate.  
Parent: NS_DSS_D19_SYMMETRY_IMPROVED_VORTICITY_GAP_20261206_GPT62.md

## 1. Result

The D19 symmetry improvement gives a positive leading curl floor m_D19 and, after the profile-to-solution tracking estimate, a fixed similarity shell on which the physical vorticity has a quantitative lower bound.

This note records the time-integrated consequence explicitly. For every critical vorticity pair

\[
\frac2p+\frac3q=2,\qquad 2\le q\le\infty,
\]

the vorticity integral on a shrinking parabolic shell diverges at least logarithmically in the inverse remaining time, with an explicit coefficient. The global-space critical integral is at least as large.

This is a necessary singularity signature of the proposed tracked solution, conditional on the exact profile and tracking theorem. It is not a new profile-existence argument.

## 2. Constants and fixed shell

Use the D19 quantities

\[
E_{\rm BP}(M)=\exp(\exp(M^{1025})),
\]

\[
m_{\rm D19}=e^{-S/2}
\left(\frac{72S}{7C_WE_{\rm BP}(M)}\right)^{1/2},
\]

\[
R_0=\max\left\{R_{\rm tail},\frac{2C_{\rm tail}}{m_{\rm D19}}\right\},
\qquad
A_{R_0}=\{R_0<|y|<e^S R_0\}.
\]

Let

\[
V_A=|A_1|=\frac{4\pi}{3}(e^{3S}-1),
\qquad
|A_{R_0}|=V_A R_0^3.
\]

If the tracking estimate is

\[
\|\nabla(U(s)-W(s))\|_2\le C_{\rm tr}e^{-\kappa s},
\]

then for

\[
s\ge s_*=
\max\left\{s_0,
\kappa^{-1}\log\left(
\frac{4\sqrt2 C_{\rm tr}\sqrt{R_0}}{m_{\rm D19}}
\right)\right\}
\]

the physical solution satisfies

\[
\|\omega(t)\|_{L^2(E_t)}
\ge c_2(T-t)^{-1/4},
\qquad
c_2=\frac{m_{\rm D19}}{4\sqrt{R_0}},
\]

where

\[
E_t=x_0+\sqrt{T-t}\,A_{R_0}.
\]

## 3. Every critical vorticity norm on the same moving shell

The shell volume is

\[
|E_t|=V_A R_0^3(T-t)^{3/2}.
\]

For 2<=q<=infinity, finite-measure Holder gives

\[
\|\omega(t)\|_{L^q(E_t)}
\ge |E_t|^{1/q-1/2}\|\omega(t)\|_{L^2(E_t)}.
\]

Consequently

\[
\boxed{
\|\omega(t)\|_{L^q(E_t)}
\ge c_q(T-t)^{-1+3/(2q)},
}
\]

with

\[
c_q=c_2(V_A R_0^3)^{1/q-1/2}>0.
\]

For a critical pair, \(2/p+3/q=2\), one has

\[
p\left(1-\frac{3}{2q}\right)=1.
\]

Therefore

\[
\|\omega(t)\|_{L^q(E_t)}^p
\ge c_q^p(T-t)^{-1}.
\]

Let t_0 be any time sufficiently close to T that s(t_0)>=s_*. For every 0<epsilon<T-t_0,

\[
\boxed{
\int_{t_0}^{T-\epsilon}
\|\omega(t)\|_{L^q(E_t)}^p\,dt
\ge
c_q^p\log\left(\frac{T-t_0}{\epsilon}\right).
}
\tag{3.1}
\]

Since the global L^q norm dominates the norm on E_t, the same lower bound holds with E_t replaced by all of R^3.

The endpoints include:

- BKM: (p,q)=(1,infinity), with coefficient \(c_\infty=c_2(V_A R_0^3)^{-1/2}\).
- Enstrophy endpoint: (p,q)=(4,2), with coefficient \(c_2^4\).
- Energy-critical vorticity pair: (p,q)=(2,3), with coefficient \(c_3^2\).

Equation (3.1) quantifies the divergence: the lower bound grows linearly in log((T-t_0)/epsilon), not merely to infinity without a rate.
## 4. Interpretation and limitations

1. The shell E_t moves with the singular point and shrinks at the parabolic scale sqrt(T-t). The lower bound is localized; it does not assert that the vorticity maximum occurs at a fixed spatial point.
2. The critical time integral is global-space lower bounded by the moving-shell integral. No assumption that the shell center is a global maximizer is needed.
3. The coefficient c_q depends on the certified profile constants, the Barker--Prange parameter M, the tail constants and the tracking constants. It is explicit symbolically but may be extremely small.
4. The result is conditional on exact C_19 and R_* symmetry, the missing profile certificate, and the profile-to-solution tracking theorem. If R_* is not preserved, replace m_D19 by the weaker universal m_BP from the parent note.
5. This is compatible with the BKM continuation criterion: a smooth solution approaching T must have a divergent vorticity integral. The new information is a quantitative lower rate and spatial localization, not a contradiction to the criterion.

## 5. Verification boundary

The companion regression checks the critical exponent identity, endpoint pairs, shell-volume scaling, logarithmic integration, and the D19-to-universal constant ratio. It does not verify the PDE profile, exact symmetries, Barker--Prange theorem hypotheses, certificate, or tracking theorem.

## References

- Alpöge--Buckmaster, “Finite-time blow-up for the Navier--Stokes equations,” 2026, Theorems 1.1 and 7.1 and Appendix C.1.
- Barker--Prange, “Quantitative Regularity for the Navier--Stokes Equations Via Spatial Concentration,” Communications in Mathematical Physics 385 (2021), 717--792.
- Beale--Kato--Majda, “Remarks on the breakdown of smooth solutions for the 3-D Euler equations,” Communications in Mathematical Physics 94 (1984), 61--66.

## Status

Conditional quantitative corollary. If the exact D19 profile and the tracking theorem are valid, every critical vorticity time integral diverges at least logarithmically with the explicit coefficient in (3.1). No unconditional blow-up result is claimed.
