# NS-11-CURVATURE: absorb the whole quartic viscous debt into swirl curvature

Date: 2026-12-07 UTC

Task: NS-11-CURVATURE, coordinated by the master session alongside NS-11-SIGNED.

Source base: `33eaea687eddeae99d4c7a4acc0fb9e6c21a0a91`.

Evidence: R1 conditional analytic identity and sharp square completion; R2 exact-rational regressions. No PDE source budget or Navier–Stokes blowup is established.

## 1. Result and assumptions

Assume the same smooth, sufficiently decaying lifted axisymmetric system as
`Q5_QUARTIC_MOMENT_RICCATI_GLOBAL_WEIGHT_NO_GO_20261207.md`:

\[
D_t\eta+2A\eta=\nu\Delta_5\eta,\qquad
D_t A=-A^2+\eta^2-\Pi+\nu\Delta_5 A,\qquad
\operatorname{div}_5 U=2A.
\]

At each relevant time let

\[
Z=\int_{\mathbb R^5}\eta^4\,dY>0,\quad
\langle h\rangle=Z^{-1}\int h\eta^4\,dY,\quad m=-\langle A\rangle.
\]

All integrations by parts below require vanishing boundary terms and finite displayed integrals. Assume in particular that \(A\in L^2(\eta^4dY)\) and

\[
C=8\eta\Delta_5\eta+12|\nabla_5\eta|^2\in L^2(dY).
\]

Define the curvature observable, almost everywhere for the weighted measure,

\[
B=-\nu\frac{C}{\eta^2}\quad\hbox{on }\{\eta\ne0\},
\]

and assign any finite value on \(\{\eta=0\}\). This definition allows real, sign-changing \(\eta\). The result is

\[
\boxed{m'\ \ge\ m^2+\langle\Pi-\eta^2\rangle
 -\frac1{28}\operatorname{Var}(B).}
\tag{1}
\]

Both original viscous terms have been absorbed. No derivative of \(A\) remains in the debt on the right of (1). A bound on \(\operatorname{Var}(B)\) is an additional, unproved same-trajectory hypothesis; this is not a closure theorem.

## 2. Exact identity for the whole viscous contribution

Write \(A_c=A+m\), so \(\langle A_c\rangle=0\). The existing quartic identity is

\[
m'=m^2+7\operatorname{Var}(A)+P+\mathcal V,\qquad
P=\langle\Pi-\eta^2\rangle,
\]

\[
\mathcal V=\frac{8\nu}{Z}\int\eta^3\nabla A\cdot\nabla\eta
+\frac{12\nu}{Z}\int A_c\eta^2|\nabla\eta|^2.
\tag{2}
\]

Since \(\nabla A_c=\nabla A\), integrate the first term by parts onto \(\eta\):

\[
\begin{aligned}
8\nu\int\eta^3\nabla A_c\cdot\nabla\eta
&=-8\nu\int A_c\left(\eta^3\Delta_5\eta
+3\eta^2|\nabla\eta|^2\right).
\end{aligned}
\]

Adding the second term of (2) leaves

\[
\boxed{\mathcal V
=\frac{-\nu}{Z}\int A_c\eta^2
 (8\eta\Delta_5\eta+12|\nabla\eta|^2)
=\operatorname{Cov}(A,B).}
\tag{3}
\]

For strictly positive \(\eta\), the equivalent score notation is
\(B=-8\nu\Delta_5\log\eta-20\nu|\nabla_5\log\eta|^2\).
The definition through \(C\) is preferable at zeros and for sign-changing swirl.

## 3. Sharp square completion

Let \(B_c=B-\langle B\rangle\). Direct expansion gives

\[
\boxed{7\operatorname{Var}(A)+\operatorname{Cov}(A,B)
=7\left\langle\left(A_c+\frac{B_c}{14}\right)^2\right\rangle
-\frac{\operatorname{Var}(B)}{28}.}
\tag{4}
\]

Dropping the nonnegative square proves (1). The constant \(1/28\) is sharp over the weighted algebraic class: equality holds when \(A_c=-B_c/14\). This does not assert that a Navier–Stokes trajectory realizes that equality.

More generally, for \(0<\theta\le7\), one may retain
\((7-\theta)\operatorname{Var}(A)\) and pay
\(\operatorname{Var}(B)/(4\theta)\). The default \(\theta=7\) gives the least curvature-only debt.

## 4. Division-free variance formula and the zero set

Another integration by parts gives

\[
\langle B\rangle
=\frac{12\nu}{Z}\int\eta^2|\nabla\eta|^2.
\]

Consequently,

\[
\boxed{\operatorname{Var}(B)
=\frac{\nu^2}{Z}\int
 (8\eta\Delta_5\eta+12|\nabla\eta|^2)^2
-\left(\frac{12\nu}{Z}\int\eta^2|\nabla\eta|^2\right)^2.}
\tag{5}
\]

For smooth real \(\eta\), the zero-set points at which \(\nabla\eta\ne0\) lie locally on smooth hypersurfaces and form a Lebesgue-null set (use a countable cover of coordinate neighborhoods). At all other zero-set points, \(C=0\). Thus \(C=0\) almost everywhere on \(\{\eta=0\}\), which justifies replacing the integral over \(\{\eta\ne0\}\) by the full integral in (5). The assumed \(C\in L^2\) puts \(B\) in weighted \(L^2\) and makes the covariance in (3) legitimate by Cauchy–Schwarz. Merely writing a quotient at \(\eta=0\) would not have justified this step.

Formula (5) avoids division by small swirl values in the spatial integrands. With approximate rather than exact integrals, interval enclosures must be propagated in the correct direction; subtracting two rounded numbers is not a certified variance bound. The accompanying code accepts exact rationals only and does not certify numerical quadrature or PDE fields.

## 5. Correction to the proposed global positive barrier

Section 5 of `NS-11-S5_QUARTIC_VISCOUS_COVARIANCE_POINTWISE_OBSTRUCTION_20261207.md` gives a valid pointwise completed square under \(A+m>0\). However, a **uniform positive lower bound on the whole weighted support**,
\(A+m\ge a_0>0\), is impossible here:

\[
0=\langle A+m\rangle\ge a_0.
\]

Even \(A+m\ge0\) almost everywhere for the weighted measure forces \(A+m=0\) there. Thus the earlier global-barrier route is vacuous for this centered quartic mean. A localized positive region would require separately estimating the complementary region and any cutoff terms. Identity (3) and inequality (1) do not impose that impossible global barrier.

## 6. Exact Gaussian check, including saturation

For \(\eta(Y)=c\exp(-\alpha|Y|^2/2)\), \(\alpha>0\), in dimension \(d\), the normalized quartic measure has covariance \((4\alpha)^{-1}I_d\). Direct differentiation gives

\[
B=8d\nu\alpha-20\nu\alpha^2|Y|^2,
\quad \langle B\rangle=3d\nu\alpha,
\quad\operatorname{Var}(B)=50d\nu^2\alpha^2.
\]

In dimension five the curvature debt is \(125\nu^2\alpha^2/14\). For
\(A=a_0+a_2|Y|^2\), direct evaluation of the two gradient terms in (2) gives
\(\mathcal V=-(5d/2)\nu a_2\). The choice
\(a_2=(10/7)\nu\alpha^2\) saturates (4). These polynomial/Gaussian fields are a weighted-integration diagnostic, not an admissible finite-energy NS solution. The tests also check quartic radial \(A\), where direct gradient integration agrees with the covariance route.

Under the NS scaling \(\eta_\lambda(Y)=\lambda^2\eta(\lambda Y)\), \(B\) scales by \(\lambda^2\) and \(\operatorname{Var}(B)\) by \(\lambda^4\), matching \(m^2\). No bound for this derivative-sensitive debt in terms of mass or covariance data is proved here.

## 7. Interface to the signed Picone receivers

Let \(f=P-\operatorname{Var}(B)/28\). On a time cell, suppose a future same-trajectory estimate supplies

\[
\int P\ge p,\qquad \int P_-\le n,\qquad
\int\operatorname{Var}(B)\le v,\quad n,v\ge0.
\]

Then the rigorously valid source data are

\[
\boxed{\int f\ge L=p-v/28,\qquad
\int f_-\le D=n+v/28.}
\tag{6}
\]

The second implication uses \((P-C)_-\le P_-+C\) for \(C\ge0\). These are time-integrated masses, so no extra time-cell width belongs in (6). They can be passed directly to `signed_picone_integrated.py`; global rather than separate cell caps require the global-budget receiver. No part of the conversion establishes the input estimates.

For a synthetic regression, \(p=17/32,n=1/32,v=7/8\) gives \(L=1/2,D=1/16\). On each half of \([0,1]\), with \(a=1\), the witness \(\phi=(1,1/2,0)\) has cost \(15/16\). An initial lower bound \(m(0)\ge19/20\) gives strict conditional margin \(1/80\). These supplied numbers are not measurements of a Navier–Stokes solution.

## 8. Validation and remaining obligation

Run from `research/`:

```bash
python3 -B -m unittest test_q5_curvature_debt.py
python3 -OO -B -m unittest test_q5_curvature_debt.py
```

Eight tests pass in each mode, covering exact sharpness, shift invariance, independent direct Gaussian-gradient integration, division-free moments, invalid input, and the existing integrated Picone receiver. Tests check the finite algebra and adapter; the analytic proof above carries the integration-by-parts argument.

The next PDE obligation is now explicit: bound the pressure/swirl average and the time-integrated curvature variance (5) along one actual smooth finite-energy solution, establish the observable and endpoint regularity needed by Picone, and obtain a strict receiver certificate from those verified bounds. None of those trajectory estimates or a blowup solution is constructed here.
