# NS-U01: Proposition 7.11 general intermediate-exponent bootstrap audit

**Status:** independent algebraic audit and parameterized sharpening of the smoothing estimates in Proposition 7.11. This note starts from the mild Stokes identity (paper equation (7.64)); it does not independently re-prove the weak-profile-to-mild-solution transformation, the bounded-mild-solution regularity theorem, or the Chae–Wolf DSS decay theorem.

## 1. Setup and exact input

Let \(\mathcal W\) be the nonzero periodic weak profile in Proposition 7.11, continuous in
\[
X=\dot H^1_{\mathrm{div}}(\mathbb R^3)\cap L^6(\mathbb R^3).
\]
Periodicity and continuity give
\[
A:=\sup_{\theta\in[0,1]}\|\mathcal W(\theta)\|_6<\infty.
\]
For the associated physical solution on \(t<1\), the Navier–Stokes scaling gives
\[
\|u(t)\|_6\le A(1-t)^{-1/4}.
\tag{1.1}
\]
Assume the mild identity established in the paper,
\[
u(t)=e^{(t-a)\Delta}u(a)
-\int_a^t\nabla\mathcal O_{t-s}*(u(s)\otimes u(s))\,ds,
\qquad a<t<1,
\tag{1.2}
\]
where \(\mathcal O_\tau=e^{\tau\Delta}\mathbb P\) is the Stokes kernel.

For the three-dimensional heat and Stokes kernels, the scaling estimates used below are
\[
\|e^{\ell\Delta}\|_{L^p\to L^q}
\le H_{p,q}\ell^{-\frac32(\frac1p-\frac1q)}
\quad (p\le q),
\]
and
\[
\|\nabla\mathcal O_\ell\|_{L^a}
\le K_a\ell^{-\beta(a)},\qquad
\beta(a):=2-\frac{3}{2a}.
\]
All constants \(H_{p,q},K_a\) are finite for the exponents used.

Set \(\ell=1-t\) and choose the same scale-adapted starting time as the paper,
\[
a=t-\ell=2t-1.
\]
For \(s\in[a,t]\), one has \(\ell\le1-s\le2\ell\), hence
\[
\|u(s)\|_6\le A\ell^{-1/4},
\qquad
\|u(a)\|_6\le A(2\ell)^{-1/4}.
\tag{1.3}
\]

## 2. A two-step bootstrap for every intermediate exponent \(r>6\)

The paper chooses \(r=12\). In fact, every finite \(r>6\) works.

### Step 1: \(L^6\to L^r\)

The nonlinearity belongs to \(L^3\), since \(u\in L^6\). Choose \(a_1\) by Young's convolution relation
\[
\frac1r=\frac13+\frac1{a_1}-1,
\qquad
a_1=\frac{3r}{2r+3}.
\]
The Stokes-kernel time exponent is
\[
\beta_1:=\beta(a_1)
=2-\frac{3}{2a_1}
=1-\frac{3}{2r}<1.
\]
The heat exponent is
\[
\alpha_1=\frac32\left(\frac16-\frac1r\right)
=\frac14-\frac{3}{2r}.
\]
Applying (1.2), Young's inequality, and (1.3),
\[
\begin{aligned}
\|u(t)\|_r
&\le H_{6,r}\ell^{-\alpha_1}\|u(a)\|_6
+K_{a_1}\int_a^t(t-s)^{-\beta_1}\|u(s)\|_6^2\,ds\\
&\le
\left(2^{-1/4}H_{6,r}A
+\frac{2r}{3}K_{a_1}A^2\right)
\ell^{-b_r},
\end{aligned}
\]
where
\[
b_r:=\frac12-\frac{3}{2r}>0,
\qquad
\frac1{1-\beta_1}=\frac{2r}{3}.
\]
Thus, with
\[
B_r:=2^{-1/4}H_{6,r}A+\frac{2r}{3}K_{a_1}A^2,
\]
we have
\[
\boxed{\|u(t)\|_r\le B_r(1-t)^{-b_r}.}
\tag{2.1}
\]

### Step 2: \(L^r\to L^\infty\)

Now \(u\otimes u\in L^{r/2}\). Choose \(a_2\) so that
\[
0=\frac2r+\frac1{a_2}-1,
\qquad
a_2=\frac{r}{r-2}.
\]
The Stokes-kernel exponent is
\[
\beta_2:=\beta(a_2)
=2-\frac{3}{2a_2}
=\frac12+\frac3r.
\]
This is integrable in time exactly when \(r>6\). The heat exponent from \(L^r\) to \(L^\infty\) is
\[
\alpha_2=\frac{3}{2r}.
\]
Using (2.1) on \([a,t]\) in (1.2) gives
\[
\begin{aligned}
\|u(t)\|_\infty
&\le H_{r,\infty}\ell^{-\alpha_2}\|u(a)\|_r
+K_{a_2}\int_a^t(t-s)^{-\beta_2}\|u(s)\|_r^2\,ds\\
&\le
\left(2^{-b_r}H_{r,\infty}B_r
+\frac{2r}{r-6}K_{a_2}B_r^2\right)\ell^{-1/2},
\end{aligned}
\]
because
\[
\alpha_2+b_r=\frac12,
\qquad
2b_r-(1-\beta_2)=\frac12,
\qquad
\frac1{1-\beta_2}=\frac{2r}{r-6}.
\]
Writing
\[
D_r:=2^{-b_r}H_{r,\infty}B_r
+\frac{2r}{r-6}K_{a_2}B_r^2,
\]
we obtain
\[
\boxed{\|u(t)\|_\infty\le D_r(1-t)^{-1/2}.}
\tag{2.2}
\]

The bound is finite uniformly on every interval \(( -\infty,b]\) with \(b<1\). This is the boundedness needed to invoke the bounded-mild-solution regularity result in Proposition 7.11 and conclude smoothness strictly before \(t=1\). It is not a uniform bound as \(t\uparrow1\).

## 3. Why an intermediate exponent is essential

A direct \(L^6\to L^\infty\) estimate would put \(u\otimes u\in L^3\) against \(\nabla\mathcal O_\tau\in L^{3/2}\). Its time exponent is
\[
\beta(3/2)=2-\frac{3}{3}=1,
\]
so the time integral is logarithmically nonintegrable. The two-step route avoids this endpoint.

The admissible range is exactly the open interval \(6<r<\infty\):
- At \(r=6\), the second kernel has \(\beta_2=1\).
- As \(r\to\infty\), the first kernel approaches \(\beta_1=1\).
- For every finite \(r>6\), both \(\beta_1\) and \(\beta_2\) lie strictly below one.

## 4. Balanced choice: \(r=9\)

The two time singularities are
\[
\beta_1(r)=1-\frac{3}{2r},
\qquad
\beta_2(r)=\frac12+\frac3r.
\]
The first increases with \(r\); the second decreases. Their maximum is minimized where they agree:
\[
1-\frac{3}{2r}=\frac12+\frac3r
\quad\Longleftrightarrow\quad r=9.
\]
At this value,
\[
a_1=a_2=\frac97,
\qquad
\beta_1=\beta_2=\frac56,
\qquad
b_9=\frac13,
\]
and both time-integral coefficients are six:
\[
\frac1{1-\beta_1}=\frac1{1-\beta_2}=6.
\]
Thus the symmetric alternative is
\[
L^6\longrightarrow L^9\longrightarrow L^\infty,
\]
with
\[
\|u(t)\|_9\le B_9(1-t)^{-1/3},
\qquad
\|u(t)\|_\infty\le D_9(1-t)^{-1/2}.
\]
It also minimizes the maximum of the two integral coefficients
\[
\frac{2r}{3},\qquad \frac{2r}{r-6},
\]
within this two-stage family: the first increases, the second decreases, and they agree at \(r=9\).

For comparison, the paper's \(r=12\) choice gives
\[
a_1=\frac43,\quad a_2=\frac65,\quad
\beta_1=\frac78,\quad\beta_2=\frac34,
\quad b_{12}=\frac38,
\]
with time-integral coefficients eight and four. Both choices are valid. The \(r=9\) choice improves the worst time-integrability margin and balances the coefficients, but does not automatically minimize the full constants \(H_{p,q}\) and \(K_a\), which also depend on the exponents.

## 5. Proof-chain boundary

This audit validates the exponent algebra and the admissible intermediate-exponent family, not the full analytic theorem. The remaining external dependencies are:

1. The weak profile equation and transformed test-function argument giving the mild identity (paper equations (7.40)–(7.64)).
2. The stated heat and Stokes kernel bounds.
3. The bounded-mild-solution regularity theorem cited in Proposition 7.11.
4. The Chae–Wolf DSS theorem used after smoothness to obtain the pointwise spatial decay.
5. Pressure recovery and the final passage back to the smooth profile.

The repository's Lean scope audit correctly treats these as separate proof-to-formalization obligations. This note closes only the quantitative exponent audit in the smoothing bootstrap.

## References

- L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026), Proposition 7.11, especially equations (7.63)–(7.66), and the surrounding proof.
- The upstream `tristanbuckmaster/navier-stokes` repository, `lean/README.md`, for the distinction between the formal weak-profile result and the paper's subsequent smoothness/decay argument.
