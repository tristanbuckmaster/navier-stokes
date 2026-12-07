# Fourier multipliers for laboratory averages of rotation-twisted DSS coefficients

Date: 2026-12-07
Task: NS-85
Evidence: R1 exact conditional Fourier identity; finite-mode numerical regressions only.

## 1. Setup and hypotheses

Let \(P>0\), and let \(Q\in SO(3)\) be a nonidentity rotation with principal
angle \(\theta\in(0,\pi]\) and oriented unit axis \(e\). Define
\(Jx=e\times x\), so \(J^T=-J\), \(Je=0\), and
\(J^2=-P_{e^\perp}\). Choose the principal skew logarithm
\[
\Omega=\frac{\theta}{P}J,\qquad e^{P\Omega}=Q.
\]

Suppose a real vector coefficient \(F:\mathbb R\to\mathbb R^3\) satisfies
the rotation-twisted period law
\[
F(s+P)=QF(s).
\]
Its co-rotating representative
\[
\widetilde F(s)=e^{-s\Omega}F(s)
\]
is \(P\)-periodic. Assume \(\widetilde F\in L^2_{\rm per}(0,P;\mathbb R^3)\).
Define its complex Fourier coefficients by
\[
\widehat F_n=\frac1P\int_0^P
\widetilde F(s)e^{-2\pi i n s/P}\,ds,\qquad n\in\mathbb Z.
\]
The laboratory-frame one-period mean is
\[
\overline F_{\rm lab}=\frac1P\int_0^P F(s)\,ds.
\]

The principal-log convention fixes the Fourier indexing. A change of
logarithm is addressed in Section 4.
## 2. Exact Fourier-multiplier theorem

Let \(P_\parallel=e\otimes e\) and \(P_\perp=I-P_\parallel\). On the
complexification of the transverse plane choose circular eigenvectors
\(v_\pm\) with \(Jv_\pm=\pm i v_\pm\). Define
\[
M_n=\int_0^1 e^{t(\theta J+2\pi i n I)}\,dt.
\]
Then
\[
\boxed{\quad
\overline F_{\rm lab}=\sum_{n\in\mathbb Z}M_n\widehat F_n.
\quad} \tag{1}
\]

The multipliers are explicit:
\[
M_n e=\begin{cases}e,&n=0,\\0,&n\ne0,\end{cases}
\]
and
\[
M_n v_\pm=m_n^\pm(\theta)v_\pm,\qquad
m_n^\pm(\theta)=
\frac{e^{\pm i\theta}-1}{i(2\pi n\pm\theta)}. \tag{2}
\]
In particular,
\[
|m_n^\pm(\theta)|
=\frac{2\sin(\theta/2)}{|2\pi n\pm\theta|}. \tag{3}
\]
For \(n\ne0\), the principal-angle bound \(\theta\le\pi\) gives
\[
\|M_nP_\perp\|
\le \frac{2\sin(\theta/2)}{\pi|n|}. \tag{4}
\]
For \(n=0\), \(\|M_0P_\perp\|=2\sin(\theta/2)/\theta\le1\).

The series in (1) converges absolutely for every periodic \(L^2\)
co-rotating coefficient. Indeed, Parseval and Cauchy--Schwarz yield
\[
\sum_{n\ne0}\|M_nP_\perp\widehat F_n\|
\le \frac{2\sin(\theta/2)}{\sqrt3}
\left(\frac1P\int_0^P|\widetilde F_\perp(s)|^2\,ds\right)^{1/2}.
\tag{5}
\]
More generally, the discarded transverse tail beyond mode \(N\ge1\)
obeys the explicit truncation estimate
\[
\sum_{|n|>N}\|M_nP_\perp\widehat F_n\|
\le
\frac{2\sqrt2\sin(\theta/2)}{\pi\sqrt N}
\left(\frac1P\int_0^P|\widetilde F_\perp(s)|^2\,ds\right)^{1/2}.
\tag{5a}
\]
This follows from (4), Cauchy--Schwarz, and
\(\sum_{|n|>N}n^{-2}\le2/N\). The axis contribution is exactly \(P_\parallel\widehat F_0\).

## 3. Proof

Since \(F(s)=e^{s\Omega}\widetilde F(s)\), substitute the \(L^2\)
Fourier expansion of \(\widetilde F\) into the bounded linear functional
\(P^{-1}\int_0^P e^{s\Omega}(\cdot)\,ds\). With \(t=s/P\), the multiplier
of mode \(n\) is
\[
\frac1P\int_0^P e^{s\Omega}e^{2\pi i n s/P}\,ds
=\int_0^1e^{t(\theta J+2\pi i nI)}\,dt=M_n.
\]
The Fourier series may be integrated in \(L^2\); estimate (5) then shows
that the resulting multiplier series is absolutely convergent.

On the axis, \(J e=0\), so the integral is
\(\int_0^1e^{2\pi i nt}dt\), which equals \(1\) for \(n=0\) and \(0\)
otherwise. On \(v_\pm\), the matrix exponential is the scalar
\(e^{i(2\pi n\pm\theta)t}\), giving (2) and (3). For \(n\ne0\),
\[
|2\pi n\pm\theta|\ge 2\pi|n|-\theta\ge\pi|n|,
\]
which proves (4). Finally,
\(\sum_{n\ne0}|n|^{-2}=\pi^2/3\), giving (5).

### A real zero-mode counterexample

Take the rotation axis \(e=e_3\) and
\[
\widetilde F(s)=
R(-2\pi s/P)e_1,
\]
where \(R(\varphi)\) is planar rotation about \(e_3\). Then
\(\overline{\widetilde F}=0\), but
\[
F(s)=R((\theta-2\pi)s/P)e_1
\]
and
\[
\overline F_{\rm lab}
=\left(
\frac{\sin\theta}{\theta-2\pi},
\frac{1-\cos\theta}{\theta-2\pi},
0
\right)\ne0. \tag{6}
\]
Thus no estimate of the laboratory mean by the co-rotating zero mode
alone can hold for all smooth twisted coefficients.
## 4. Two useful corollaries

### Repeated-period Cesàro mean

The one-period laboratory mean is not the repeated-period mean. The
twist law gives
\[
\frac1{NP}\int_0^{NP}F(s)\,ds
=\frac1N\sum_{k=0}^{N-1}Q^k\overline F_{\rm lab}
\longrightarrow P_\parallel\overline F_{\rm lab}. \tag{7}
\]
For a nonidentity three-dimensional rotation, the fixed subspace is its
axis. Equation (7) does not say that the one-period transverse mean
vanishes.

### Independence of the chosen logarithm

For the same oriented axis, another real logarithm is
\(\Omega_k=(\theta+2\pi k)J/P\). Its co-rotating coefficient is
\(\widetilde F_k(s)=R(-2\pi k s/P)\widetilde F(s)\), which shifts the
transverse Fourier indices by \(k\). The corresponding multipliers are
shifted by the opposite index:
\[
m_n^\pm(\theta+2\pi k)=m_{n\pm k}^\pm(\theta)
\]
with the sign determined by the \(v_\pm\) convention. The sum in (1)
is therefore unchanged. The zero Fourier mode is not invariant under
this gauge change, whereas the laboratory mean is.

## 5. Consequence for the Navier--Stokes source closure

The NS-78 identity distinguishes the laboratory-frame average from the
co-rotating average. This theorem makes the distinction quantitative.
For any covariant degree-one coefficient \(G\), including the nonlinear
and canonical-pressure coefficients, provided they obey the same twist
law, define \(\widetilde G=e^{-s\Omega}G\). Its laboratory mean is
\[
\overline G_{\rm lab}=\sum_n M_n\widehat{\widetilde G}_n,
\]
not merely \(M_0\widehat{\widetilde G}_0\). Every transverse co-rotating
harmonic contributes when \(Q\ne I\), with a \(1/|n|\) multiplier tail.

Consequently, a laboratory-frame pressure/nonlinear source estimate
cannot be inferred from only the co-rotating zero-mode estimate. A
candidate profile must supply either its full relevant Fourier spectrum
or a quantitative Fourier-tail bound for the velocity, nonlinear
coefficient, and canonical-pressure coefficient. The same conclusion
applies to the laboratory average of the momentum-defect equation.

For \(\widetilde F\in H^1_{\rm per}\), the derivative identity also gives
the endpoint check
\[
\frac1P\int_0^P\partial_sF\,ds
=\frac{Q-I}{P}F(0).
\]
In Fourier variables this follows modewise from
\[
M_n\left(\Omega+\frac{2\pi i n}{P}I\right)
=\frac{Q-I}{P},
\]
followed by Fourier reconstruction at \(s=0\). This is consistent with,
but does not replace, the zero-mode equation in the co-rotating gauge.

## 6. Proof boundary and next obligation

**Established:** the exact multiplier formula, the transverse \(1/|n|\)
bound, absolute convergence for periodic \(L^2\) coefficients, the
zero-mode counterexample, the repeated-period projection, and
logarithm-branch covariance. The proof uses only the stated twist law
and Fourier analysis.

**Not established:** existence of a nonzero twisted DSS profile, decay
or summability of its actual nonlinear/pressure Fourier coefficients,
a convergent full-ball momentum defect, smooth finite-energy core
matching, or finite-time blow-up.

**Next decisive obligation:** obtain a candidate profile and prove a
same-profile, phase-uniform Fourier-tail estimate for the complete
degree-one source
\(\widetilde N_1+\partial_r\widetilde q_1\). Insert that estimate into
the NS-78 co-rotating or laboratory momentum identity without dropping
any Floquet mode. Until this is done, NS-85 is a conditional profile
identity, not a blow-up result.

Validation is provided by
research/check_ns85_twisted_dss_fourier_average_20261207.py. Its
floating-point quadrature is a regression for the formula, not an
interval certificate and not a PDE computation.
