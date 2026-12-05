# Derivative mixed-norm scaling: higher-order criticality audit

**Date:** 2026-12-05  
**Status:** exact dimensional calculation with rational regression tests; conditional on profile bounds  
**Scope:** extend the existing zeroth-order mixed-norm scaling audit to arbitrary spatial derivative order.

## 1. Similarity ansatz

Let tau=T-t, s=-log(tau), y=x/sqrt(tau), and u(t,x)=tau^(-1/2) W(s,y) in dimension d. For a spatial multi-index alpha with |alpha|=k, differentiation at fixed t gives

D_x^alpha u(t,x)=tau^(-(k+1)/2) (D_y^alpha W)(s,y).

Since dx=tau^(d/2)dy, whenever the indicated norms are finite,

||D^k u(t)||_Lp = tau^(-a_{d,k,p}) ||D^k W(s)||_Lp,

a_{d,k,p} = (k+1)/2 - d/(2p), with 1/p=0 for p=infinity.

This is the exact scaling identity; it does not depend on a PDE estimate.

## 2. Terminal-time integrability

Assume the profile derivative norm is bounded above and below by positive constants over the relevant similarity-time period. Then for finite q>0, the terminal-time integral is comparable to integral_0^epsilon tau^(-q a_{d,k,p}) d tau. It is finite iff q a_{d,k,p}<1, logarithmically divergent iff equality holds, and power divergent iff q a_{d,k,p}>1.

For the borderline equality, the critical scaling relation is

2/q + d/p = k+1.

At k=0 and d=3 this is the familiar Serrin line 2/q+3/p=1. At k=1 it becomes 2/q+3/p=2; at k=2 it becomes 2/q+3/p=3.

This is a scaling classification, not a new regularity criterion. The divergence conclusion requires a nonzero lower bound for the profile derivative norm; if that norm vanishes or is not uniformly comparable, the integral classification need not follow.

## 3. Important distinctions

- The k=0, p=3 endpoint has a_(3,0,3)=0: the similarity scaling alone gives a bounded L-infinity_t L3_x norm, not a time-power divergence. This is why the endpoint L3 criterion must be treated separately.
- For p below the scaling threshold d/(k+1), a is nonpositive; no terminal power divergence follows from this ansatz.
- A far-field profile tail can make the Lp norm infinite. The identity is only meaningful when the profile derivative belongs to the stated Lp space.
- The critical line is not a proof that the actual Navier–Stokes profile attains these bounds.

## 4. Regression coverage

The script check_derivative_mixed_norm_scaling.py uses exact Fraction arithmetic and checks reduction to the k=0 Serrin scaling, first- and second-derivative critical lines, the L-infinity case, the dimension-d generalization, and the nonpositive-exponent regime.

Run with python3 research/check_derivative_mixed_norm_scaling.py.

## 5. Proof obligations not discharged

1. Establish existence and smoothness of the proposed profile.
2. Prove the relevant D^k W Lp upper and positive lower bounds over a similarity period.
3. Reconcile profile tail behavior with each selected p.
4. Connect any such profile estimate to the actual solution class and continuation theorem.

**Conclusion:** higher derivatives obey a uniform scaling law with critical line 2/q+d/p=k+1. This adds a reusable consistency check for any candidate self-similar construction, but does not independently establish a singular solution.
