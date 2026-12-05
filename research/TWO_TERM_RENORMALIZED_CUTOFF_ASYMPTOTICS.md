# Two-term renormalized cutoff asymptotics

**Date:** 5 December 2026

**Depends on:** CUTOFF_PROFILE_ENERGY_IDENTITY.md and BORDERLINE_AND_INTEGRABLE_TAILS.md.
**Status:** conditional asymptotic theorem and candidate-profile diagnostic; not an existence or blow-up theorem.

## 1. The combined amplitude–dilation kernel

Let \(\chi\in C_c^\infty([0,\infty))\) be radial, equal to one on \([0,1]\), and zero on \([2,\infty)\). Define
\[
h(\rho)=\frac{d}{d\rho}\bigl(\rho\chi(\rho)^2\bigr)
       =\chi(\rho)^2+\rho(\chi^2)'(\rho).
\]
Then
\[
\int_0^2h(\rho)\,d\rho=[\rho\chi(\rho)^2]_0^2=0.
\]

For a smooth profile \(W(s,r\theta)\), put
\[
m_s(r)=r^2\int_{\mathbb S^2}|W(s,r\theta)|^2\,d\theta.
\]
With \(E_R=\int\chi_R^2|W|^2\) and
\(D_R=\int |W|^2y\cdot\nabla(\chi_R^2)\), polar coordinates give the exact identity
\[
E_R(s)+D_R(s)=\int_0^{2R}h(r/R)m_s(r)\,dr.
\]
Since \(\int_0^{2R}h(r/R)\,dr=0\), any constant radial-mass tail \(M_0(s)\) can be subtracted:
\[
E_R+D_R=\int_0^{2R}h(r/R)\bigl(m_s(r)-M_0(s)\bigr)\,dr.
\]

If \(W(s,r\theta)=r^{-1}A(s,\theta)+o(r^{-1})\) uniformly in angle and similarity time, then
\(m_s(r)\to M_0(s):=\int_{\mathbb S^2}|A(s,\theta)|^2\,d\theta\).
Under the uniform bound \(|W|\lesssim(1+r)^{-1}\), the radial masses \(m_s\) are uniformly bounded; dominated convergence implies
\[
\frac{E_R+D_R}{R}
=\int_0^2h(\rho)\bigl(m_s(R\rho)-M_0(s)\bigr)\,d\rho
\longrightarrow0.
\]
Thus \(E_R\sim R I_\chi M_0(s)\) and \(D_R\sim-R I_\chi M_0(s)\), where \(I_\chi=\int_0^2\chi^2\). The order-\(R\) terms cancel in the **combined** energy identity. The dilation flux must not be assessed in isolation.

## 2. Radial-mass expansion and exact coefficient formula

Let an overline denote the average over one similarity period. Assume the averaged radial mass has the expansion
\[
\overline{m_s(r)}
=M_0+c_1r^{-\delta}+c_2r^{-2\delta}+o(r^{-2\delta}),
\qquad \delta>0,
\]
with uniform remainder control sufficient to integrate against \(h(r/R)\). For a fixed matching radius \(r_0>0\) and \(R\ge r_0\),
\[
\overline{E_R+D_R}
=C_{\rm core}+c_1I_\delta(R;r_0)+c_2I_{2\delta}(R;r_0)+\mathcal R_R,
\]
where
\[
C_{\rm core}=\int_0^{r_0}\bigl(\overline{m_s(r)}-M_0\bigr)\,dr,
\qquad
I_\beta(R;r_0)=\int_{r_0}^{2R}r^{-\beta}h(r/R)\,dr.
\]
The integrated remainder \(\mathcal R_R\) has the order implied by the stated little-\(o\) hypothesis.

Using \(h=(\rho\chi^2)'\) and integrating by parts gives the exact formula
\[
I_\beta(R;r_0)
=-r_0^{1-\beta}
+\beta R^{1-\beta}\int_{r_0/R}^{2}\rho^{-\beta}\chi(\rho)^2\,d\rho.
\]

Define \(C_\beta=\int_0^2\rho^{-\beta}\chi(\rho)^2\,d\rho\) when \(0<\beta<1\). Since \(\chi=1\) on \([0,1]\), \(C_\beta>0\). The three regimes are
\[
I_\beta(R;r_0)=
\begin{cases}
\beta C_\beta R^{1-\beta}+o(R^{1-\beta}),&0<\beta<1,\\[2mm]
\log(R/r_0)+C_\chi+o(1),&\beta=1,\\[2mm]
r_0^{1-\beta}/(\beta-1)+o(1),&\beta>1,
\end{cases}
\]
where \(C_\chi=-1+\int_1^2\chi(\rho)^2\,d\rho/\rho\).

## 3. Necessary cancellation conditions from the energy identity

Use the viscosity-normalized \(\nu=1\) convention of CUTOFF_PROFILE_ENERGY_IDENTITY.md. For general viscosity \(\nu>0\), replace \(4G\) below by \(4\nu G\). Assume the hypotheses needed to period-average the localized velocity-energy identity, with
\(\overline{E_R'}=0\), \(\int\chi_R^2|\nabla W|^2\to
G:=\overline{\|\nabla W\|_2^2}<\infty\), and the convection, pressure, and diffusion-cross cutoff terms tending to zero. The exact identity then requires
\[
\overline{E_R+D_R}\longrightarrow4G.
]
Consequently the averaged radial-mass expansion cannot contain a nonzero coefficient multiplying a divergent \(I_\beta\).

| Decay exponent | First correction \(c_1I_\delta\) | Second correction \(c_2I_{2\delta}\) | Necessary condition |
|---|---|---|---|
| \(0<\delta<1/2\) | power divergence | power divergence | \(c_1=c_2=0\) |
| \(\delta=1/2\) | power divergence | logarithmic divergence | \(c_1=c_2=0\) |
| \(1/2<\delta<1\) | power divergence | finite limit | \(c_1=0\) |
| \(\delta=1\) | logarithmic divergence | finite limit | \(c_1=0\) |
| \(\delta>1\) | finite limit | finite limit | no divergent-coefficient condition |

Here \(c_1,c_2\) are the **period-averaged radial-mass coefficients**. If \(c_1\ne0\), its term dominates the \(c_2\) term whenever \(\delta<1\). If \(c_1=0\), the \(c_2\) term still diverges when \(2\delta\le1\), unless \(c_2=0\). These are cancellation conditions, not contradictions by themselves.

For a vector expansion \(W=r^{-1}A+r^{-1-\delta}B+\cdots\), one has
\(c_1=2\overline{\int_{\mathbb S^2}A\cdot B\,d\theta}\).
The coefficient \(c_2\) is the coefficient of \(r^{-2\delta}\) in the **full** radial-mass expansion. If no further vector term contributes at that order, it is
\(\overline{\int_{\mathbb S^2}|B|^2\,d\theta}\); if a term
\(r^{-1-2\delta}C\) is present, it also contains
\(2\overline{\int_{\mathbb S^2}A\cdot C\,d\theta}\).
Do not infer \(c_2\ge0\) without checking this next coefficient. In particular, the divergence-free constraint alone has not been shown here to force \(c_1=0\).

## 4. Finite-part energy identity

If the averaged radial-mass defect is absolutely integrable,
\[
\overline{m_s(\cdot)}-M_0\in L^1(0,\infty),
\]
then \(h(r/R)\to1\) for each fixed \(r\), \(h\) is bounded and supported in \(0\le r/R\le2\), and dominated convergence yields
\[
\lim_{R\to\infty}\overline{E_R+D_R}
=\int_0^\infty\bigl(\overline{m_s(r)}-M_0\bigr)\,dr.
\]
Combining this with the averaged energy identity gives the renormalized necessary condition
\[
\boxed{\displaystyle
\int_0^\infty\bigl(\overline{m_s(r)}-M_0\bigr)\,dr
=4\,\overline{\|\nabla W\|_2^2}.}
\]
This is written in the paper's \(\nu=1\) normalization; for general viscosity, multiply the right-hand side by \(\nu\). A nontrivial profile has a positive right-hand side. Therefore a rigorously nonpositive finite part rules out a profile in this class. A positive finite part is only a consistency condition, not an existence proof.

The \(L^1\) hypothesis holds, for example, when the first nonzero averaged radial-mass correction decays faster than \(r^{-1}\). It can also hold after a period-averaged cancellation of a slower coefficient; pointwise-in-\(s\) cancellation is not implied by a zero period average.

## 5. Relation to the two-term velocity ansatz

The expansion \(W=r^{-1}A+r^{-1-\delta}B+o(r^{-1-\delta})\) alone controls the first cross correction \(2A\cdot B\,r^{-\delta}\), as recorded in BORDERLINE_AND_INTEGRABLE_TAILS.md. It does **not** by itself determine the coefficient at order \(r^{-2\delta}\): the vector remainder may contribute through its cross term with \(A\). The radial-mass expansion in Section 2 is therefore stated separately and is the correct hypothesis for the second cancellation condition.

For a proposed profile, the next task is to derive \(c_1,c_2\) from its actual far-field expansion, including the incompressibility constraints and any rotation-period averaging. No angular orthogonality is assumed.

## 6. Exact-rational regression and scope

For the compactly supported quintic cutoff
\[
\chi(\rho)=
\begin{cases}
1,&0\le\rho\le1,\\
1-10z^3+15z^4-6z^5,&z=\rho-1\in[0,1],\\
0,&\rho\ge2,
\end{cases}
\]
polynomial integration gives \(I_\chi=643/462\) and
\(\int_0^2h(\rho)\,d\rho=0\). The regression script also checks the exact finite-part model
\(\delta m(r)=c\,r^2(1-r)^4\mathbf1_{[0,1]}(r)\), for which
\(\int_0^\infty\delta m(r)\,dr=c/105\) and
\(\int h(r/R)\delta m(r)\,dr=c/105\) for every \(R\ge1\).

Run:
    python3 -B research/check_two_term_renormalized_cutoff_asymptotics.py

The script checks one-dimensional cutoff algebra only; it does not evaluate a Navier–Stokes profile.

**Conclusion:** the leading \(r^{-1}\) velocity tail cancels between the amplitude and dilation terms. A slower correction can still make the renormalized cutoff energy diverge, and finite-energy profile identities then force explicit period-averaged radial-mass cancellations. The actual profile's far-field coefficients and remainders must be established from the paper, formal statements, and certificate before applying these conditions. This is a necessary-condition audit, not a blow-up theorem.
