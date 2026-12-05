# Weighted spacetime lower bound from positive-trace DSS time sets

**Status:** conditional corollary of the positive-trace time-set transfer; no blowup theorem.

## Hypotheses

Fix A,P>0. Suppose that for every sufficiently large R there is a measurable set
\[
F_R\subset I_R=
[T-A^2R^{-2},\ T-A^2e^{-2P}R^{-2}]
\]
and constants c_t,c_u>0 independent of R such that
\[
|F_R|\ge c_t\frac{\log R}{R^{7/2}},
\qquad
H_A(t):=\int_{B_A}|u(t,x)|^3dx\ge c_u\log R
\quad(t\in F_R).
\]
These are exactly the type of conditional estimates obtained from a weak-DSS positive-trace profile and a uniform similarity-slice L6 cap.

## Theorem

For every q>0 and gamma≥0,
\[
\int_{I_R}(T-t)^{-\gamma}H_A(t)^q\,dt
\ge c_t c_u^q A^{-2\gamma}
(\log R)^{q+1}R^{2\gamma-7/2}.
\]
Indeed, on I_R one has T-t≤A²R^-2, hence (T-t)^-gamma≥A^-2gamma R^(2gamma); integrate this lower bound over F_R.

Choose R_k=R_0 exp(2Pk). The intervals I_{R_k} are pairwise disjoint: their distance-to-T ranges are [A²e^-2P/R_k²,A²/R_k²], while the next range is smaller by the factor e^-4P. Summing the preceding estimate over k therefore proves
\[
\boxed{
\int_{T-\epsilon}^{T}(T-t)^{-\gamma}H_A(t)^qdt=\infty
\quad\text{for every }\gamma\ge 7/4,\ q>0,
}
\]
provided the hypotheses hold for all sufficiently large R_k and epsilon contains the resulting terminal annuli.

At the endpoint gamma=7/4, each annular contribution is bounded below by a constant times (log R_k)^(q+1), which does not tend to zero. For gamma>7/4 it grows exponentially in k.

## Scope

- This is a weighted spacetime divergence consequence, conditional on the parent weak-DSS and positive-trace hypotheses.
- It does not contradict unweighted local spacetime L1 integrability: gamma=0 lies below the threshold 7/4, and the annular lower bounds are summable there.
- It supplies no upper bound for the weighted integral from the Navier–Stokes energy inequality.
- It does not construct a profile, certify a numerical solution, or establish smooth-data blowup.

## Verification

The companion exact-rational regression checks the critical exponent 7/4, the geometric annulus separation, and the sign of the geometric-series exponent on either side of the threshold.
