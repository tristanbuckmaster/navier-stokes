# NS-07-S20: optimize the compact-core DSS-to-BKM lower bound

Date: 2026-12-06 19:40 UTC
Task: NS-07-S20 (proposed new subtask; check live task ledger before publication)
Evidence level: R1 conditional analytic improvement
Parent: `research/DSS_CRITICAL_VORTICITY_NORM_LOWER_BOUNDS_20261206.md`, merged PR #1096
Storage: unique X48 scratch directory; not yet a repository change

## 1. Result

PR #1096 proves a positive vorticity L2 mass in a fixed similarity ball by retaining at least (3/4) of the profile's total enstrophy and then transferring half of that lower bound through homogeneous-H1 tracking.

The fixed (3/4) split and the radius (R_0=\max\{1,32\pi C_W^2/m^2\}) are convenient but not optimal. The exact radial tail integral allows the core radius and retained enstrophy fraction to be optimized jointly.

No new profile assumptions are needed. The result uses exactly the profile bounds and positive homogeneous-H1 lower bound already used by PR #1096.

## 2. Existing hypotheses

Let (W(s,y)) be the nonzero smooth DSS profile from the parent construction. Assume, as in PR #1096,
[
\nabla\cdot W=0,\qquad
\sup_s\|\nabla W(s)\|_2\ge m>0
]
with the periodic/isometric return implying
[
\inf_s\|\nabla W(s)\|_2=m>0.
]
Assume the uniform decay
[
|W(s,y)|\le\frac{C_W}{1+|y|},\qquad
|\nabla W(s,y)|\le\frac{C_W}{(1+|y|)^2}.
]
The Hodge identity used in PR #1096 gives
[
\|\nabla\times W(s)\|_2^2=\|\nabla W(s)\|_2^2\ge m^2.
]
The exact tracked finite-energy solution satisfies
[
\|\nabla(U(s)-W(s))\|_2\longrightarrow0.
]

## 3. Exact radial tail mass

Pointwise,
[
|\nabla\times W|^2\le2|\nabla W|^2
\le\frac{2C_W^2}{(1+r)^4}.
]
Hence, for every (R\ge1),
[
\begin{aligned}
\int_{|y|>R}|\nabla\times W(s,y)|^2dy
&\le8\pi C_W^2\int_R^\infty\frac{r^2}{(1+r)^4}dr\\
&=8\pi C_W^2\left(
\frac1{1+R}-\frac1{(1+R)^2}
+\frac1{3(1+R)^3}\right)\\
&=\frac{8\pi C_W^2}{3}
\left[1-\left(\frac{R}{1+R}\right)^3\right].
\end{aligned}
]
The exact integral is strictly smaller than (1/R), so this also strictly improves the conservative tail estimate used in PR #1096.

Define the dimensionless ratio
[
\beta:=\frac{8\pi C_W^2}{3m^2}>0,
\qquad r:=\frac{R}{1+R}\in[1/2,1).
]
Then
[
\int_{|y|>R}|\nabla\times W|^2dy
\le m^2\beta(1-r^3),
]
and therefore
[
\boxed{
\int_{B_R}|\nabla\times W(s)|^2dy
\ge m^2[1-\beta(1-r^3)].
}
]
The admissible radii are those for which (1-\beta(1-r^3)>0).

## 4. Optimize the BKM coefficient

Homogeneous-H1 tracking gives
[
\|\nabla\times(U-W)\|_2
\le\sqrt2\|\nabla(U-W)\|_2\to0.
]
For each fixed admissible (R), at sufficiently large (s),
[
\|\nabla\times U(s)\|_{L^2(B_R)}
\ge\frac m2\sqrt{1-\beta(1-r^3)}.
]
After the physical similarity rescaling, the shrinking ball has volume
[
\frac{4\pi}{3}R^3(T-t)^{3/2}.
]
Thus
[
\|\omega(t)\|_\infty
\ge c(R)(T-t)^{-1},
]
where
[
c(R)^2=\frac{3m^2}{16\pi}F_\beta(r),
\qquad
F_\beta(r):=[1-\beta(1-r^3)]\frac{(1-r)^3}{r^3}.
]
It remains to maximize (F_\beta) on its admissible domain (r\in[1/2,1)).

Differentiation gives
[
\frac{F_\beta'(r)}{F_\beta(r)}
=\frac{3[\beta-1-\beta r^4]}
{r(1-r)[1-\beta+\beta r^3]}.
]
The denominator is positive on the admissible domain, so the sign is exactly the sign of
[
\beta-1-\beta r^4.
]

### Case I: (0<\beta\le16/15)

For every (r\ge1/2),
[
\beta-1-\beta r^4
\le\frac{15\beta}{16}-1\le0.
]
Therefore (F_\beta) is nonincreasing and its maximum occurs at (r=1/2), i.e. (R=1):
[
\boxed{
R_{\rm opt}=1,\qquad
F_{\rm opt}(\beta)=1-\frac{7\beta}{8}.
}
]
This is positive throughout the case, with minimum (1/15) at (\beta=16/15).

### Case II: (\beta\ge16/15)

There is a unique critical point in the admissible interval:
[
r_{\rm opt}=\left(1-\frac1\beta\right)^{1/4}\ge\frac12.
]
The derivative is positive before this point and negative afterwards, so it is the global maximizer. The optimal radius is
[
\boxed{
R_{\rm opt}=\frac{r_{\rm opt}}{1-r_{\rm opt}}.
}
]
Using (\beta=1/(1-r_{\rm opt}^4)), the optimized value simplifies to
[
\boxed{
F_{\rm opt}(\beta)
=\frac{(1-r_{\rm opt})^3}
{1+r_{\rm opt}+r_{\rm opt}^2+r_{\rm opt}^3}.
}
]
The two cases agree at (\beta=16/15).

### Optimized BKM bound

Combining the cases,
[
\boxed{
\|\omega(t)\|_\infty
\ge c_{\rm opt}(m,C_W)(T-t)^{-1},
\qquad
c_{\rm opt}^2
=\frac{3m^2}{16\pi}F_{\rm opt}(\beta)>0.
}
]
This optimizes the explicit lower bound over every admissible similarity-ball radius (R\ge1).

## 5. Strict comparison with the merged PR #1096 constant

PR #1096 uses
[
R_{\rm old}=\max\{1,12\beta\},\qquad
F_{\rm old}=\frac{3}{4R_{\rm old}^3},
]
giving (c_{\rm old}^2=\frac{3m^2}{16\pi}F_{\rm old}).

At (R_{\rm old}\), the exact tail integral is strictly smaller than the coarse (1/R) estimate used to select that radius. Therefore the exact retained core fraction at this same radius is strictly greater than (3/4):
[
F_\beta(r_{\rm old})>F_{\rm old}.
]
Since (F_{\rm opt}\) is the maximum over all admissible radii,
[
\boxed{F_{\rm opt}(\beta)>F_{\rm old}(\beta)
\quad\text{for every }\beta>0.}
]
Thus the new coefficient is strictly stronger for every admissible ratio (C_W/m), not just asymptotically.

For large (\beta),
[
r_{\rm opt}=1-\frac1{4\beta}+O(\beta^{-2}),
\qquad
F_{\rm opt}\sim\frac1{256\beta^3}.
]
Meanwhile
[
F_{\rm old}\sim\frac1{2304\beta^3}.
]
Consequently,
[
\boxed{
\frac{c_{\rm opt}^2}{c_{\rm old}^2}\longrightarrow9,
\qquad
\frac{c_{\rm opt}}{c_{\rm old}}\longrightarrow3.
}
]
The optimized estimate asymptotically triples the BKM constant (ninefold improvement in its square) in the large-tail-ratio regime.

## 6. What this does and does not establish

This is a quantitative improvement to the already merged compact-core argument. It:
- Uses the exact radial tail integral rather than (I(R)\le1/R).
- Optimizes the core radius and retained enstrophy fraction jointly.
- Gives a closed-form piecewise optimizer with threshold (\beta=16/15).
- Strictly improves the previous BKM coefficient for every (\beta>0).
- Requires no new profile regularity, no new numerical certificate, and no derivative of the far-field remainder.

It remains conditional on the parent profile existence, its stated decay, positivity of (m), and same-trajectory homogeneous-H1 tracking. It does not independently construct a profile or prove the underlying blow-up theorem.

## 7. Validation

Companion checker: `test_dss_compact_core_bkm_optimization_20261206.py`.

The checker uses exact rational arithmetic to verify the radial integral identity, derivative-sign numerator, both optimizer branches at rational test points, the strict improvement over the old radius choice, and the high-(\beta) comparison identity. It does not validate the PDE or profile hypotheses.
