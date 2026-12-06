# Variable-gap Lorentz divergence criterion

**Date:** 2026-12-06
**Status:** conditional theorem; exact-rational finite-window checker.
**Scope:** a refinement of the variable-shell critical Lorentz obstruction. This is not a Navier–Stokes profile construction or a blow-up theorem.

## Theorem

Fix an integer q >= 1. Let (E_k) be pairwise disjoint measurable subsets of R^3 with finite positive measures V_k, strictly increasing for k >= 0. Write

    rho_k = V_(k-1) / V_k in (0,1).

Suppose there are numbers a_k > 0 and a fixed c > 0 such that

    |W(x)| >= a_k on E_k,
    a_k V_k^(1/3) >= c.

If

    sum_k (1 - rho_k^(q/3)) = infinity,

then W is not in L^(3,q), under the convention

    ||W||_(L^(3,q))^q
      = integral_0^infinity [t^(1/3) W*(t)]^q dt/t.

More precisely, for every finite consecutive index set K,

    ||W||_(L^(3,q))^q
      >= (3/q) c^q sum_(k in K) (1 - rho_k^(q/3)).

### Proof

Since |W| >= a_k on a set of measure V_k, its decreasing rearrangement obeys W*(t) >= a_k for 0 < t < V_k. The intervals [V_(k-1), V_k) are pairwise disjoint. Therefore

    integral_[V_(k-1),V_k)
       [t^(1/3) W*(t)]^q dt/t
    >= a_k^q integral_[V_(k-1),V_k) t^(q/3 - 1) dt
    = (3/q) a_k^q (V_k^(q/3)-V_(k-1)^(q/3))
    >= (3/q) c^q (1-rho_k^(q/3)).

Summing over K proves the finite-window estimate. If the gap series diverges, the Lorentz integral is infinite.

No uniform bound rho_k <= rho < 1 is needed. The earlier uniform-gap criterion is recovered because each summand is then bounded below by 1-rho^(q/3) > 0.

## Interpretation

This separates the Lorentz divergence mechanism from geometric or log-periodic shell spacing. For example, ratios may approach one, provided their cumulative deficits remain non-summable. The theorem applies to irregular annuli and adaptive shells when the full-set amplitude lower bounds and volume ratios are rigorously certified.

The criterion is conditional: it does not produce the sets E_k, prove the amplitude lower bounds for a Navier–Stokes profile, or control pressure, cutoff, transport, and matching errors.

## Proof obligations for a PDE application

1. Construct pairwise disjoint physical or profile-space sets E_k.
2. Prove |W| >= a_k on each entire set, not only at sample points.
3. Verify a_k V_k^(1/3) >= c uniformly.
4. Prove divergence of the variable-gap series.
5. Establish that W is the relevant velocity or profile quantity in the exact function-space formulation.
6. Control all PDE matching, pressure, and cutoff errors before drawing any conclusion about a solution.

## Exact numerical verification

The companion checker uses rational ratios and a certified rational upper bound for rho_k^(q/3). It verifies finite-window lower bounds only. A positive lower bound from a finite window is not itself a proof that the infinite series diverges; the divergence argument must be supplied analytically for the ratio sequence.
