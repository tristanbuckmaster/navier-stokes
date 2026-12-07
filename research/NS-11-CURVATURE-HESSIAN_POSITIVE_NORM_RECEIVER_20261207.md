# NS-11-CURVATURE-HESSIAN: a positive Hessian formula and explicit norm debt

Date: 2026-12-07 UTC. Task: NS-11-CURVATURE-HESSIAN, coordinated by the master session.

Dependency: the whole-viscosity identity in PR #1536, merge
`a43073d9473473ad1b50ecf9db5f526ab5ce14c4`,
`NS-11-CURVATURE_WHOLE_VISCOUS_VARIANCE_DEBT_20261207.md`.

Evidence: R1 conditional analytic identities and inequalities; R2 exact-rational integration controls. No trajectory norm budget or blowup is proved.

## 1. Positive Hessian identity

Let real \(\eta\) be smooth on \(\mathbb R^d\), with sufficient decay for the following integrals and integrations by parts. Schwartz functions suffice. Put

\[
I_1=\int\eta^2(\Delta\eta)^2,\quad
I_2=\int\eta\Delta\eta|\nabla\eta|^2,\quad
I_3=\int|\nabla\eta|^4,\quad
H=\int\eta^2|D^2\eta|_F^2.
\]

Here \(|D^2\eta|_F\) is the Frobenius norm of the Hessian, including both off-diagonal entries. Then

\[
\boxed{\int(8\eta\Delta\eta+12|\nabla\eta|^2)^2
=64H+80I_3.}
\tag{1}
\]

This identity is dimension independent and allows sign changes and zeros of \(\eta\). Both terms on its right are nonnegative.

### Proof

Write \(K=\int\eta D^2\eta(\nabla\eta,\nabla\eta)\). Integration by parts gives

\[
I_2=-I_3-2K.
\tag{2}
\]

Integrating the divergence of \(\eta^2D^2\eta\nabla\eta\) gives

\[
\int\eta^2\nabla\Delta\eta\cdot\nabla\eta=-H-2K.
\]

One more integration by parts therefore yields

\[
I_1=-2I_2-\int\eta^2\nabla\Delta\eta\cdot\nabla\eta
=-2I_2+H+2K=H-3I_2-I_3.
\tag{3}
\]

Expand the left side of (1) as \(64I_1+192I_2+144I_3\), and substitute (3). The mixed term cancels, leaving \(64H+80I_3\).

## 2. Exact curvature variance and directed enclosures

In the quartic Q5 setting of the dependency, use \(d=5\),
\(Z=\int\eta^4>0\), and \(I=\int\eta^2|\nabla\eta|^2\). The curvature observable is

\[
B=-\nu(8\eta\Delta_5\eta+12|\nabla_5\eta|^2)/\eta^2
\quad\hbox{for the weighted measure }\eta^4dY/Z.
\]

The dependency justifies its zero-set interpretation. Combining its variance formula with (1) gives

\[
\boxed{\operatorname{Var}_4(B)
=\frac{\nu^2}{Z}(64H+80I_3)
-\left(\frac{12\nu I}{Z}\right)^2.}
\tag{4}
\]

This separates the required second-derivative and fourth-gradient integrals. The identity does not establish upper bounds on either integral along a solution.

Suppose certified enclosures provide
\(0<Z_-\le Z\le Z_+\), \(H\le H_+\), \(I_3\le G_+\), and \(I\ge I_-\ge0\), with nonnegative upper bounds. Then

\[
\boxed{\operatorname{Var}_4(B)
\le \frac{\nu^2}{Z_-}(64H_++80G_+)
-\left(\frac{12\nu I_-}{Z_+}\right)^2.}
\tag{5}
\]

The two denominators have different directions because the second term is subtracted. An upper estimate for \(I\) must not be used to claim the favorable subtraction. With no lower Fisher integral, use \(I_-=0\). If the computed right side is negative, the supplied enclosures and analytic hypotheses cannot all be valid, since a variance is nonnegative. The exact-rational implementation rejects this inconsistency. It does not certify the enclosures themselves.

For the normalized five-dimensional \(\eta=e^{-|Y|^2/2}\) diagnostic,
\(H/Z=75/16\), \(I_3/Z=35/16\), \(I/Z=5/4\), and \(\nu=1\). Formula (4) gives \(475-225=250\), agreeing with the independent curvature calculation.

## 3. A coarse but explicit Sobolev norm receiver

Let \(M=\|\eta\|_\infty\) and \(S=\|D^2\eta\|_2\), with the preceding decay and integrability hypotheses. Clearly \(H\le M^2S^2\). Also, by integrating \(\operatorname{div}(\eta|\nabla\eta|^2\nabla\eta)\),

\[
I_3=-\int\eta\Delta\eta|\nabla\eta|^2
-2\int\eta D^2\eta(\nabla\eta,\nabla\eta).
\]

Cauchy–Schwarz and the pointwise Frobenius estimate give

\[
I_3\le M\bigl(\|\Delta\eta\|_2+2S\bigr)\sqrt{I_3}.
\]

For full Euclidean space with the stated boundary decay,
\(\|\Delta\eta\|_2=S\): expand the squared Laplacian and integrate mixed second derivatives by parts, or use its Fourier multiplier. Thus, if \(I_3>0\), divide by \(\sqrt{I_3}\); the case \(I_3=0\) is immediate. We obtain

\[
I_3\le9M^2S^2,
\qquad 64H+80I_3\le784M^2S^2.
\tag{6}
\]

Drop the favorable squared mean in (4), divide by 28, and use (6):

\[
\boxed{\frac{\operatorname{Var}_4(B)}{28}
\le\frac{28\nu^2}{Z}\|\eta\|_\infty^2\|D^2\eta\|_2^2.}
\tag{7}
\]

The constant 28 is explicit but is not asserted to be optimal. This bound is available only under the stated spatial hypotheses. It does not follow from finite three-dimensional kinetic energy alone, and no uniform or time-integrated control of the norms is supplied here.

## 4. Precise time-budget target

The quartic receiver can consequently use

\[
m'\ge m^2+P-E,\quad P=\langle\Pi-\eta^2\rangle_4,\quad
E=\frac{28\nu^2}{Z}\|\eta\|_\infty^2\|D^2\eta\|_2^2\ge0.
\tag{8}
\]

For example, if the same trajectory obeys \(Z(t)\ge z_*>0\),
\(\|\eta(t)\|_\infty\le M_*\), and
\(\int_J\|D^2\eta(t)\|_2^2dt\le K_J\), then

\[
\int_J E\le28\nu^2M_*^2K_J/z_*.
\tag{9}
\]

Combined with \(\int_J P\ge p_J\) and \(\int_J P_-\le n_J\), the signed source \(f=P-E\) has

\[
\int_J f\ge p_J-e_J,\qquad \int_J f_-\le n_J+e_J,
\quad e_J=28\nu^2M_*^2K_J/z_*.
\]

These quantities fit the already merged signed-source and global-budget Picone receivers. A global rather than separately allocated time budget must be handled as a global constraint. If one uses the exact variance-based adapter instead, its variance upper input is \(v_J=28e_J\); do not divide by 28 twice.

Under NS scaling in five lifted dimensions, \(Z\) scales by \(\lambda^3\), \(M\) by \(\lambda^2\), and \(S^2\) by \(\lambda^3\). The right side of (7) scales by \(\lambda^4\), as required for the Riccati source.

## 5. Validation and next obligation

```bash
python3 -B -m unittest test_q5_curvature_hessian.py
```

Five tests pass. Three compact, separable two-dimensional polynomial fields are integrated exactly over their support, including a sign-changing case; the independent derivative integrals verify both weighted Bochner and the positive Hessian identity. Their boundary values and first derivatives vanish, which suffices for the displayed integrations by parts. Other controls check the Gaussian variance, directed interval bounds, invalid data, and NS scaling.

The code only maps supplied exact norm/moment bounds to a scalar upper bound. The next research task is to prove or rigorously enclose the norm and pressure budgets on an actual canonical trajectory with its observer and normalization reconciled. Smoothness on a finite interval makes many expressions finite; it does not imply that their budget is small enough for Picone or prove that such a bound persists to a prospective singular time. No blowup is claimed.
