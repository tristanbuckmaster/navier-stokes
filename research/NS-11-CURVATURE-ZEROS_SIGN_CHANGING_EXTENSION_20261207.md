# NS-11-CURVATURE-ZEROS: moment identities across swirl zeros

Date: 2026-12-07 UTC. Base: `966f670d4a07e538b20a5cc96c2cd62b5f8c0d33`.
Evidence: R1 conditional extension and independent exact integration checks.
No Navier--Stokes trajectory, time budget or blow-up certificate is supplied.

## Contribution

The general-power curvature result in merged PR #1548, commit
`63bb252b9d1a4804d7db6581bf088ac55827dc7c`, assumes strictly positive swirl
quotient eta. The earlier quartic result #1536 treats zeros at p=4.
This note extends the integer-power statement to nonnegative eta at every
integer p>=4, and to real sign-changing eta at every even integer p>=4.
It does not add another general-power calculator: the regressions use the
merged `q5_power_curvature.py` implementation.

The distinction matters when testing smooth compactly supported swirl seeds:
strict positivity on all of R^5 excludes compact support. The extension
removes that unnecessary restriction for these moment powers while keeping
the actual integrability and boundary hypotheses.

## Statement and hypotheses

Let smooth lifted fields eta,A,U,Pi satisfy on a time interval

\[
D_t\eta+2A\eta=\nu\Delta_5\eta,\quad
D_t A=-A^2+\eta^2-\Pi+\nu\Delta_5 A,\quad
\operatorname{div}_5U=2A,\quad\nu>0.
\]

Choose integer p>=4. Require eta>=0 if p is odd; no sign restriction is
needed if p is even. Assume

\[
0<Z_p=\int\eta^p<\infty,\qquad
\int A^2\eta^p<\infty,\qquad
\int\eta^{p-4}C_p^2<\infty,
\quad C_p=2p\eta\Delta_5\eta+p(p-1)|\nabla_5\eta|^2.
\]

Also assume finiteness of all displayed differentiated moments,
differentiation under the integral, and vanishing exhaustion boundary fluxes
for U eta^p, U A eta^p, eta^(p-1) grad eta,
A eta^(p-1) grad eta, and eta^p grad A. Compact support can suffice for
spatial fluxes, but this does not prove that an NS solution preserves compact
support. It also does not identify arbitrary lifted fields with a physical
axisymmetric finite-energy solution.

Set rho_p=eta^p/Z_p, m_p=-E_p A and A_c=A+m_p. Define

\[
B_p=-\nu C_p/\eta^2\quad\hbox{on }\{\eta\ne0\},
\]

and assign any finite value on the zero set. Then the complete moment identity
and curvature receiver from #1548 remain valid:

\[
m_p'=m_p^2+(2p-1)\operatorname{Var}_p(A)
 +\langle\Pi-\eta^2\rangle_p+\operatorname{Cov}_p(A,B_p),
\]

\[
m_p'\ge m_p^2+\langle\Pi-\eta^2\rangle_p
 -\frac{\operatorname{Var}_p(B_p)}{4(2p-1)}.
\tag{1}
\]

The spatial variance uses ordinary polynomial integrands:

\[
I_p=\int\eta^{p-2}|\nabla\eta|^2,\qquad
\operatorname{Var}_p(B_p)
=\nu^2\frac{\int\eta^{p-4}C_p^2}{Z_p}
-\left[p(p-1)\nu I_p/Z_p\right]^2.
\tag{2}
\]

## Proof of the zero-set passage

All integrations used to differentiate Z_p and N_p=int A eta^p involve
nonnegative integer powers of eta, so the product rule holds across zeros.
Before introducing B_p, the full viscous block has the unambiguous form

\[
\frac{2p\nu}{Z_p}\int\eta^{p-1}\nabla A\cdot\nabla\eta
 +\frac{p(p-1)\nu}{Z_p}\int A_c\eta^{p-2}|\nabla\eta|^2.
\]

Integrating its first term by parts makes the sum

\[
-\frac{\nu}{Z_p}\int A_c\eta^{p-2}C_p.
\]

This is Cov_p(A,B_p) off the zero set, and both expressions vanish in
weighted measure on it. The weighted mean of B_p similarly equals
p(p-1)nu I_p/Z_p. It remains to check its second moment.

For p>4, eta^(p-4) C_p^2 is zero wherever eta=0. For p=4 split the zero set
into its regular part, where grad eta!=0, and its singular part, where
grad eta=0. The regular part is locally a codimension-one C1 graph by the
implicit-function theorem and has Lebesgue measure zero; a countable cover
gives the same global conclusion. On the singular part C_4=0. Thus
eta^(p-4) C_p^2 agrees almost everywhere with eta^p(C_p/eta^2)^2, with any
finite zero-set assignment for B_p. This proves (2).

The probability measure is nonnegative by the parity/sign assumption.
The square-completion identity, with c=2p-1 and B_c=B_p-E_pB_p,

\[
c\operatorname{Var}_p(A)+\operatorname{Cov}_p(A,B_p)
=c\left\langle\left(A_c+B_c/(2c)\right)^2\right\rangle_p
-\operatorname{Var}_p(B_p)/(4c)
\]

then proves (1). Equality in this last algebraic bound means
A_c=-B_c/(2c) almost everywhere in the weighted measure. No PDE realization
of that equality is asserted.

## Boundaries of the extension

- An odd power of a sign-changing eta is a signed density and cannot support
  this variance argument. For an odd eta on a symmetric domain, Z_p can even
  vanish for every odd p.
- The threshold p>=4 is a convenient sufficient condition, not a necessary
  classification of all possible zeros. At a simple one-dimensional zero
  eta(x)=x, C_2=2 and the second-moment integrand is 4/x^2, which is not locally
  integrable. At p=4 it is 144, and at p=6 it is 900x^2. Higher-order zeros can
  behave differently below p=4; extra hypotheses are then necessary.
- No claim is made for arbitrary noninteger powers of a sign-changing field.
- The p=365 application permits zeros only for a nonnegative eta. The
  preservation of that sign, Z_p>0 and useful normalized time estimates still
  belongs to the PDE argument.
- An exact nonnegative number from the moment calculator does not verify
  that its supplied moments arise from any field satisfying these hypotheses.

## Independent regression

`test_q5_zero_set_curvature.py` performs exact polynomial integration using
the merged general-power module. Compact test profiles
eta=(1-x^2)^3 and eta=x(1-x^2)^3, extended by zero, have enough regularity
and zero boundary terms for the displayed snapshot integrations. They are
not presented as smooth NS trajectories.

The tests compare the original two gradient terms with the covariance after
integration by parts, and independently compute the time derivative of
-N_p/Z_p directly from polynomial lifted-system right-hand sides with
U'=2A. This one-dimensional fixture checks the product/transport algebra,
not the physical three-dimensional axisymmetric lift. Further controls
exhibit the odd signed-weight obstruction and the simple-zero threshold.

```sh
python3 -B research/test_q5_zero_set_curvature.py -v
python3 -B -O research/test_q5_zero_set_curvature.py -v
python3 -B -OO research/test_q5_zero_set_curvature.py -v
```

All four tests pass. The unique contribution is the zero-set scope and
independent differential/integration checks; the general positive-field
theorem and its Gaussian formulas remain attributed to #1548.
