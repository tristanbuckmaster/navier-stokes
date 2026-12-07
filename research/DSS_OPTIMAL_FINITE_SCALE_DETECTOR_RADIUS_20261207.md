[Reading 88 lines from start (total: 86 lines, 0 remaining)]

# Optimal finite-scale DSS detector radius with the tail remainder retained

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_WEAK_PROFILE_MOVING_TAIL_INDEPENDENT_AUDIT_20261207.md`  
**Status:** exact optimization of the conditional detector error budget; not a certificate evaluation or blow-up theorem.

## 1. The full error budget

The weak-DSS moving-tail argument gives a certificate-checkable sufficient condition
[
|langle R_0U(s_0,R_0\cdot),\Phi
angle|
>aR_0^{1/2}+bR_0^{-1/2},
]
where
[
a=C_S\epsilon\|\Phi\|_{6/5},\qquad
b=\frac{\sqrt P F_2}{1-\lambda^{-1/2}}\|\Phi\|_2.
]
If the approximate profile's detector signal has a certified tail expansion
[
|langle R U(s_0,R\cdot),\Phi
angle|
\ge |K|-C_U R^{1-\beta},\qquad \beta>1,
]
then the sufficient margin is positive when
[
|K|>E(R):=C_U R^{1-\beta}+aR^{1/2}+bR^{-1/2}.
	ag{1}
]
Optimizing only the last two terms at (R=b/a) is not generally optimal because it omits the decreasing tail-remainder term.

## 2. Exact characterization of the optimal scale

Put (x=\sqrt R). Then
[
E(x^2)=C_Ux^{-2(\beta-1)}+ax+bx^{-1}.
]
For (a>0), (b,C_U\ge0), and \(\beta>1\), an interior minimizer satisfies
[
a-bx^{-2}-2(\beta-1)C_Ux^{-(2\beta-1)}=0,
]
or equivalently
[
\boxed{a x^{2\beta-1}-b x^{2\beta-3}-2(\beta-1)C_U=0.}
	ag{2}
]
There is exactly one positive root when (C_U>0). Define
[
g(x)=a x^{2\beta-1}-b x^{2\beta-3}-2(\beta-1)C_U.
]
If (1<\beta\le3/2), then (g) is strictly increasing for (x>0) (with the (b=0) case immediate), starts at a negative value or at (-\infty), and tends to (+\infty). If \(\beta>3/2\), then
[
g'(x)=x^{2\beta-4}\big((2\beta-1)a x^2-(2\beta-3)b\big),
]
so (g) first decreases (when (b>0)) and then increases strictly; since it starts negative and tends to (+\infty), it crosses zero exactly once. Since (E'(x)) has the sign of (g(x)), this root is the unique global minimizer.

The optimized detector criterion is therefore
[
\boxed{|K|>E(x_*^2),\quad
a x_*^{2\beta-1}-b x_*^{2\beta-3}=2(\beta-1)C_U.}
	ag{3}
]
This is a sharper finite-scale target than the previous two-term balance (R=b/a).

## 3. Quadratic tail-rate case

For \(\beta=2\), equation (2) is the cubic
[
a x^3-bx-2C_U=0,qquad R_*=x_*^2.
]
There is one positive root. It can be enclosed by rational bisection, which is straightforward to implement with outward-rounded interval arithmetic. There is no quadratic formula in (R); the earlier tempting expression obtained by treating (x^2) as the unknown would be incorrect because the cubic contains both (x^3) and (x).

Substitution into (1) gives
[
E_*=C_U/R_*+a\sqrt{R_*}+b/\sqrt{R_*}.
]
A certificate can check this using an interval bracket for (x_*), then interval evaluation of (E_*).

## 4. Proof interpretation

- (a) measures the profile-stability error and grows with radius.
- (b) measures the moving-tail convergence error and decays with radius.
- (C_U R^{1-\beta}) is the candidate-profile tail truncation error and also decays with radius.
- The optimal radius is not generally the geometric mean of the first two errors alone.
- If (a=0), the displayed finite minimizer need not exist; this degenerate case must be treated separately rather than dividing by (a).

No values for (K,a,b,C_U,\beta) are asserted here. The missing numerical certificate and its interval verifier are still required to turn (3) into a positive numerical margin.