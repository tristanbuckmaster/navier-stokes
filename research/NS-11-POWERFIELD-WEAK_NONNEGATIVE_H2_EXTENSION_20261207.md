# NS-11-POWERFIELD-WEAK: nonnegative H2 spatial curvature control

Date: 2026-12-07 UTC. Task assigned by the master chat.

Base: `f23f8a5052c950ed0d03cfe56ff93220ad50db9d`.

Evidence: R1 analytic spatial theorem, with finite exact regression checks.
This note supplies no weak Navier--Stokes moment identity or evolution bound.

## 1. Theorem and attribution

Let d>=1 and let the real function psi belong to H2(R^d), with psi>=0
almost everywhere. Define

\[
\mathcal S(\psi)=\int_{\{\psi>0\}}
       \frac{|\nabla\psi|^4}{\psi^2}.
\]

The integrand is assigned zero on the zero set. Then

\[
\boxed{\mathcal S(\psi)\le9\|\Delta\psi\|_2^2<\infty.}
\tag{1}
\]

Thus separate finiteness of this singular fourth-gradient integral is not
needed. Strict positivity and C3 regularity are also unnecessary for this
spatial inequality. The zero function satisfies (1) with both sides zero.
Nonnegativity remains essential; a smooth-interior signed counterexample
appears below.

The constant 9 and the positive periodic inequality are existing mathematics:
Alazard--Bresch, *Functional inequalities and strong Lyapunov functionals for
free surface flows in fluid dynamics*, arXiv:2004.03440v1, Proposition 2.8
and Remark 2.9, pp. 11--12:
<https://arxiv.org/pdf/2004.03440>.
Their stated form is
`integral |grad sqrt(theta)|^4 <= (9/16) integral (Delta theta)^2`.
The factor 16 in the chain rule gives the constant 9 used here.
The contribution here is the explicit approximation argument on R^d and
the resulting weaker hypotheses for this repository's spatial receiver.

## 2. Approximation proof without assuming finiteness

First take a smooth positive periodic theta. With
`M=(grad theta tensor grad theta)/theta`, integration of

\[
\operatorname{div}\left(\theta^{-1}|\nabla\theta|^2\nabla\theta\right)
=-\frac{|\nabla\theta|^4}{\theta^2}
 +\frac{\Delta\theta\,|\nabla\theta|^2}{\theta}
 +2D^2\theta:M
\]

has no boundary flux. Write S for its fourth-gradient integral. Periodic
integration by parts gives `||D2 theta||_2=||Delta theta||_2`, so

\[
S\le\sqrt S\,\|\Delta\theta\|_2
   +2\sqrt S\,\|D^2\theta\|_2
=3\sqrt S\,\|\Delta\theta\|_2.
\]

Here S is finite by smoothness, positivity and compactness. Squaring after
division by sqrt(S), with S=0 treated separately, proves the periodic case.

Choose smooth cutoffs 0<=chi_R<=1, equal to one on B_R, supported in B_(2R),
with derivative bounds `|grad chi_R|<=C/R`, `|D2 chi_R|<=C/R^2`. Put
`u_R=chi_R psi`. These are nonnegative compactly supported H2 functions and
converge to psi in H2. In particular,

\[
\Delta u_R-\Delta\psi
=(\chi_R-1)\Delta\psi+2\nabla\chi_R\cdot\nabla\psi
 +\psi\Delta\chi_R\longrightarrow0\quad\hbox{in }L^2.
\tag{2}
\]

The first term tends to zero by the L2 tail of Delta psi; the other two are
bounded by `C||grad psi||_2/R` and `C||psi||_2/R^2`.

For fixed R, convolve u_R with nonnegative compactly supported smooth unit
mollifiers of radius delta<R. The functions u_(R,delta) are smooth,
nonnegative, supported strictly inside the cube (-3R,3R)^d, and converge to
u_R in H2 as delta decreases to zero. Periodize on that cube. There is no
seam term because the functions vanish in a neighborhood of its boundary.

On this torus apply the positive result to `theta=u_(R,delta)+epsilon`,
epsilon>0. Adding epsilon changes neither gradient nor Laplacian. Thus

\[
\int\frac{|\nabla u_{R,\delta}|^4}{(u_{R,\delta}+\epsilon)^2}
\le9\|\Delta u_{R,\delta}\|_2^2.
\]

Let epsilon decrease to zero. The integrands increase monotonically. At a
zero of the smooth nonnegative u_(R,delta), its gradient is zero, so the
limiting integrand there is zero. Monotone convergence proves (1) for each
u_(R,delta), without any prior singular-integral assumption.

Strong H2 convergence supplies a subsequence with both functions and first
derivatives converging almost everywhere. On `{u_R>0}`, the quotient
integrands converge to the desired integrand. On `{u_R=0}`, the assigned
value zero is no larger than their nonnegative lower limit. Fatou and the
strong convergence of Laplacians therefore give

\[
\mathcal S(u_R)\le9\|\Delta u_R\|_2^2.
\]

Finally, for almost every fixed point, u_R and its first derivatives equal
psi and its first derivatives once R is large enough. A second application
of Fatou, together with (2), proves (1). No step assumes S(psi) finite.

## 3. Zero-set derivatives and the centered spatial receiver

For any w in H1(R^d), its weak gradient vanishes almost everywhere on
`{w=0}`. One proof uses the Lipschitz truncations
`T_epsilon(w)=max(-epsilon,min(w,epsilon))`. They tend to zero in L2,
whereas their gradients tend in L2 to `1_{w=0} grad w` by dominated
convergence (choose truncation levels avoiding the at most countably many
positive-measure exceptional level sets). Distributional differentiation
then identifies that limit as zero.

Apply this first to psi, then to each H1 function `partial_j psi`. It follows
that both grad psi and every second weak derivative vanish almost everywhere
on `{psi=0}`. This also justifies the zero-set convention in (1).

Assume now `Z=||psi||_2^2>0`, and use the probability density `rho=psi^2/Z`.
On its positive set define

\[
R=\Delta\psi/\psi,\quad G=|\nabla\psi|^2/\psi^2,\quad
Q=\|\Delta\psi\|_2^2/Z,\quad I=\|\nabla\psi\|_2^2/Z.
\]

Assign arbitrary finite values to R and G on the rho-null zero set.
The preceding derivative result and weak H2 integration by parts imply

\[
\mathbb ER=-I,\quad\mathbb EG=I,\quad
\mathbb ER^2=Q,\quad\mathbb EG^2=\mathcal S(\psi)/Z\le9Q.
\tag{3}
\]

In particular R,G are in L2(rho), and I^2<=Q. For p>=2 and nu>=0 define
the spatial random variable `B_tilde=-4 nu(R+G/p)`. The centered Young
inequality with parameter 3/p, applied to (3), gives the same receiver as
NS-11-POWERFIELD:

\[
\boxed{\operatorname{Var}_\rho(\widetilde B)
\le16\nu^2\left[\frac{(p+3)^2}{p^2}Q
 -\frac{3p^2+10p+3}{3p^2}I^2\right].}
\tag{4}
\]

The repository's exact arithmetic API needs no change. For a weak powered
field, (4) is a spatial statement about the explicitly defined B_tilde.
Identification with the full viscous curvature of eta when
`psi=eta^(p/2)` still requires the relevant chain rules and spatial moment
identity. Differentiating those moments in time on a Navier--Stokes solution
requires separate hypotheses. This note does not infer them from H2(psi),
and it does not extend any weak PDE evolution theorem.

## 4. Boundary regularity, sharp limiting family, and a sign counterexample

For a>3/2, let `psi_a(x)=(1-x^2)^a` on (-1,1) and zero outside.
Both the function and its first derivative vanish at the endpoints, and
the square of its second derivative is integrable exactly for a>3/2.
Thus psi_a belongs to H2(R), including a=2, whose second derivative jumps
at the endpoints and which is not C2.

Put beta=2a-4>-1 and
`J_k=integral_(-1)^1 x^(2k)(1-x^2)^beta dx`. Integration of the derivative
of `x^(2k+1)(1-x^2)^(beta+1)` gives

\[
J_1/J_0=1/(4a-5),\qquad
J_2/J_0=3/[(4a-5)(4a-3)].
\]

Direct differentiation gives

\[
\mathcal S(\psi_a)=16a^4J_2,\qquad
\|\psi_a''\|_2^2
=4a^2[J_0-2(2a-1)J_1+(2a-1)^2J_2].
\]

Consequently their ratio is `a^2/(a-1)^2<9` and tends to 9 as a decreases
to 3/2. The endpoint a=3/2 has a logarithmically divergent H2 seminorm
and is excluded. This family shows sharpness of the dimension-independent
constant, already connected to the one-dimensional Bernis inequality in
the cited primary source; no new universal constant is claimed.

Nonnegativity cannot be dropped. The compactly supported signed H2 function
`f(x)=x(1-x^2)^2` on (-1,1), zero outside, satisfies for 0<|x|<=1/4:
`|f(x)|<=|x|` and `f'(x)=1-6x^2+5x^4>=1/2`. Hence

\[
\frac{|f'|^4}{f^2}\ge\frac1{16x^2},
\]

whose integral diverges at zero although `||f''||_2` is finite.

## 5. Reproduction, dependencies and remaining work

Run from the repository root:

```sh
PYTHONPATH=research python3 -B -m unittest research.test_q5_powerfield_weak -v
```

Five checks passed in 0.003 seconds on the local development host. They
integrate the C1/H2 compact profile and its tensor products
exactly, audit the near-critical family through independently derived
moment recurrences, verify the signed obstruction, and compare the centered
weak-field moment calculation with the existing spatial arithmetic receiver.
They are finite analytic regressions; the approximation proof is above.

Pinned existing receiver: `q5_powerfield_budget.py`, blob
`b21175acf8af6d4c24215e63a1a2484fc6fe5046`; positive-field proof note
`NS-11-POWERFIELD_POWERED_SWIRL_H2_RECEIVER_20261207.md`, blob
`587b7835232f67bedd8db95621faad56d2ed8c0c`, both in the stated source base.

The remaining dynamical obligation is still a bound on the actual powered
H2 energy, with a positive normalizer and complete pressure/source control
on one common interval. The theorem removes an extra spatial integrability
premise; it supplies none of those evolution estimates or a blowup solution.
