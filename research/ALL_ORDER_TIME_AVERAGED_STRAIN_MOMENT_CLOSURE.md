# All-order time-averaged strain-excess closure

**Date:** 2026-12-05
**Status:** exact necessary inequalities under the stated smooth-profile hypotheses; exact scalar time-average optimization. This is not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Setup

Let (W(y,s)) be a smooth, divergence-free, spatially decaying three-dimensional profile, periodic in similarity time. Set
[
S=	frac12(
abla W+
abla W^{\mathsf T}),quad
K=	frac12(
abla W-
abla W^{\mathsf T}),quad
Omega=
abla\times W,quad
lambda=lambda_{\max}(S).
]
Let the overbar denote the average over one similarity period, including spatial integration where indicated, and define
[
A=\overline{\|\nabla\Omega\|_2^2}>0,qquad
B=\overline{\|\Omega\|_2^2}>0.
]
For each time put
[
X(s)=\|\nabla W(s)\|_2,quad
Y(s)=\|\Delta W(s)\|_2,quad
X_*=\sup_sX(s),quad Y_*=\sup_sY(s).
]
Assume (X_*,Y_*<\infty), the averaged enstrophy identity
[
\overline{\int\Omega\cdot S\Omega}=\nu A+\tfrac14B,
]
and the decay/integration-by-parts hypotheses needed for this identity.

For divergence-free decaying fields, Plancherel gives
[
\overline{X^2}=B,qquad \overline{Y^2}=A.
]
## 2. All-order lower moment

For every (q\ge2), the Rayleigh bound and the averaged identity imply, for (t\ge0),
[
\overline{\int(\lambda-\tfrac14-t)_+|\Omega|^2}
\ge \nu A-tB.
]
Multiply by (t^{q-2}), integrate over (0\le t\le\delta), and use
[
\int_0^\delta t^{q-2}(z-t)_+\,dt
\le \int_0^z t^{q-2}(z-t)\,dt
=\frac{z^q}{q(q-1)}.
]
Tonelli's theorem yields
[
\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}
\ge q\nu A\delta^{q-1}-(q-1)B\delta^q.
]
The right side is maximized at (delta=\nu A/B), so
[
\boxed{\quad
M_q:=\overline{\int(\lambda-\tfrac14)_+^q|\Omega|^2}
\ge \frac{(\nu A)^q}{B^{q-1}}.
\quad} \tag{1}
]
No global pointwise strain cap is used.

## 3. Sharp pointwise symmetric/skew coefficient

Because (S) is trace-free and symmetric,
[
(\lambda)_+^2\le\tfrac23|S|_F^2.
]
Write (s=|S|_F^2), (k=|K|_F^2). Orthogonality and the curl convention give
[
|\nabla W|_F^2=s+k,\qquad |\Omega|^2=2k.
]
For (q\ge2),
[
(\lambda-\tfrac14)_+^q|\Omega|^2
\le 2(\tfrac23)^{q/2}s^{q/2}k.
]
At fixed (s+k), the maximum of (s^{q/2}k) occurs at (s/(s+k)=q/(q+2)). Hence the sharp algebraic coefficient is
[
\boxed{\quad
C_q=\frac4{q+2}
\left(\frac{2q}{3(q+2)}\right)^{q/2},
\qquad
(\lambda-\tfrac14)_+^q|\Omega|^2
\le C_q|\nabla W|_F^{q+2}.
\quad} \tag{2}
]
It is sharp using only the trace-free strain bound and the symmetric/skew decomposition; the (1/4) shift means equality is approached in a large-strain limit.
For the three integer moments:
[
C_2=\tfrac13,\qquad
C_3=\tfrac45(\tfrac25)^{3/2},\qquad
C_4=\tfrac{32}{243}.
]
In particular, the previously used quartic coefficient (8/9) can be reduced to (32/243), a factor (27/4) improvement.

## 4. Sobolev interpolation

Let
[
\alpha=\frac{4-q}{2},\qquad
\beta=\frac{3q}{2},\qquad 2\le q\le4.
]
Then (alpha+\beta=q+2) and
[
\frac1{q+2}=\frac{\alpha}{2(q+2)}+
\frac{\beta}{6(q+2)}.
]
Interpolation between (L^2) and (L^6), followed by the sharp scalar Sobolev inequality and Kato's inequality, gives
[
\|\nabla W\|_{q+2}^{q+2}
\le X(s)^\alpha
\|\nabla W\|_6^\beta
\le C_S^\beta X(s)^\alpha Y(s)^\beta,
quad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
]
Here (\|\nabla^2W\|_2=\|\Delta W\|_2) follows componentwise from Plancherel. Thus, with (c_q=C_qC_S^{3q/2}),
[
M_q\le c_q\,\overline{X^\alpha Y^\beta}. \tag{3}
]

## 5. Exact time-average optimization

Normalize (x=X/X_*), (y=Y/Y_*), (a=A/Y_*^2), and (b=B/X_*^2). Then (0\le x,y\le1), (\overline{x^2}=b), and (\overline{y^2}=a).

Since (\beta\ge2),
[
\overline{x^\alpha y^\beta}\le\overline{y^2}=a.
]
Also (2\beta/(2-\alpha)=6). Hölder and (y^6\le y^2) give
[
\overline{x^\alpha y^\beta}
\le b^{\alpha/2}
\left(\overline{y^6}\right)^{(2-\alpha)/2}
\le b^{\alpha/2}a^{1-\alpha/2}.
]
Both bounds are sharp among measurable pairs satisfying only these scalar constraints. If (b\ge a), put time-mass (a,b-a,1-b) at ((1,1),(1,0),(0,0)). If (b<a), put mass (a) at ((\sqrt{b/a},1)) and the remainder at ((0,0)).
Returning to dimensional variables gives the exact supremum
[
\boxed{\quad
\overline{X^\alpha Y^\beta}
\le
\min\left\{
X_*^\alpha Y_*^{\beta-2}A,;
Y_*^q A^{q/4}B^{(4-q)/4}
\right\}.
\quad} \tag{4}
]
Combining (1), (3), and (4),
[
\boxed{\quad
\frac{(\nu A)^q}{B^{q-1}}
\le c_q\min\left\{
X_*^\alpha Y_*^{\beta-2}A,;
Y_*^q A^{q/4}B^{(4-q)/4}
\right\}.
\quad} \tag{5}
]
The second term yields a peak-Laplacian obstruction:
[
\boxed{\quad
Y_*\ge \nu C_q^{-1/q}C_S^{-3/2}
\left(\frac AB\right)^{3/4}.
\quad} \tag{6}
]

## 6. Which moment gives the strongest pure (Y_*) bound?

A direct differentiation gives
[
\frac{d}{dq}\log(C_q^{1/q})
=-\frac1{q^2}\log\left(\frac4{q+2}\right)\ge0
\qquad(2\le q\le4).
]
Therefore (C_q^{1/q}) is nondecreasing, and (q=2) gives the strongest pure (Y_*) lower bound within this family. Since (C_2=1/3), (6) becomes
[
\boxed{\quad
Y_*\ge\frac{3\pi}{2}\,
\nu\left(\frac AB\right)^{3/4}.
\quad}
]
Higher moments still provide the mixed (X_*,Y_*) constraints in (5), but do not improve this pure Laplacian bound using only the stated scalar averages and suprema.

## 7. Limitations and next mathematical gap

These are necessary constraints on a smooth, decaying, similarity-periodic profile satisfying the exact averaged identity. They do not construct a profile, prove dynamical accessibility, or establish finite-time blow-up. The time-distribution extremizers prove sharpness of the scalar optimization only; they are not asserted to be Navier–Stokes profiles.

The remaining obstruction is low frequency: on (\mathbb R^3), the ratio (A/B) has no scale-independent positive lower bound from Plancherel alone. A genuine blow-up or profile-exclusion argument must extract additional information from the similarity-profile equation, far-field asymptotics, or a justified modulation/low-frequency constraint. Do not import a periodic Poincaré gap into the whole-space problem.

## 8. Reproducibility

Run:
`python3 -B research/check_all_order_time_averaged_strain_moment_closure.py`

The companion checker uses exact rational arithmetic for integer (q=2,3,4), the pointwise coefficient optimization, interpolation exponents, lower-moment optimization, time-average inequalities, and sharp scalar extremizers. It does not verify the analytic profile hypotheses or any numerical certificate.
