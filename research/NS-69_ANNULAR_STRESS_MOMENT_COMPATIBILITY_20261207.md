# Annular stress-moment identity for invariant DSS pressure-source compatibility

Date: 2026-12-07
Task: NS-69
Evidence: R1 exact annular integration-by-parts identity; R2 exact polynomial and rational-moment regression.
Scope: compatibility theorem for the scalar DSS pressure multipole. The counterexample is a divergence-free DSS test field, not a Navier–Stokes solution.

## 1. Pressure multipole and the zero-Floquet obstruction

For incompressible flow, the pressure Poisson source is
\[
-\Delta p=F,\qquad F=\partial_i\partial_jT_{ij},
\]
with \(T_{ij}=u_i u_j\) for the full quadratic stress, or a symmetric stress coefficient/cross-term in a multiscale expansion.

Let \(Y_{\ell m}\) be a spherical harmonic and
\[
P_{\ell m}(x)=r^\ell Y_{\ell m}(\omega),\qquad s=\log r.
\]
For the pressure multipole
\[
p_{\ell m}(r,\omega)=r^{-\ell-1}Q_{\ell m}(s)Y_{\ell m}(\omega),
\]
the radial Laplacian identity is
\[
\Delta p_{\ell m}
=r^{-\ell-3}\bigl(Q_{\ell m}''-(2\ell+1)Q_{\ell m}'\bigr)Y_{\ell m}.
\]
Writing
\[
F_{\ell m}(r)=\int_{S^2}\overline{Y_{\ell m}(\omega)}F(r\omega)\,d\omega,
\qquad
H_{\ell m}(s)=e^{(\ell+3)s}F_{\ell m}(e^s),
\]
gives
\[
Q_{\ell m}''-(2\ell+1)Q_{\ell m}'=-H_{\ell m}.
\]

If the monodromy fixes this harmonic mode, its zero Floquet frequency is present. A periodic \(Q_{\ell m}\) can exist only if
\[
\boxed{\int_0^P H_{\ell m}(s)\,ds=0.}
\]
This is the exact zero-mode source-compatibility condition required by the NS-67 pressure-value resolvent. It is not a choice of pressure gauge: a nonzero mean is an obstruction to a periodic pressure coefficient.

## 2. Exact annular stress-moment identity

Let
\[
A_P=\{x\in\mathbb R^3:1<|x|<e^P\}
\]
and assume \(T\) is a sufficiently smooth symmetric tensor on its closure. Changing variables \(r=e^s\) gives
\[
\int_0^P H_{\ell m}(s)\,ds
=\int_1^{e^P}r^{\ell+2}F_{\ell m}(r)\,dr
=\int_{A_P}\overline{P_{\ell m}(x)}\,\partial_i\partial_jT_{ij}(x)\,dx.
\]
Two integrations by parts yield the exact identity
\[
\boxed{
\begin{aligned}
\int_0^P H_{\ell m}(s)\,ds
={}&
\int_{\partial A_P}
\left[
\overline{P_{\ell m}}\,(\partial_jT_{ij})n_i
-(\partial_i\overline{P_{\ell m}})T_{ij}n_j
\right]dS\\
&+\int_{A_P}T_{ij}\,\partial_i\partial_j\overline{P_{\ell m}}\,dx.
\end{aligned}
}
\]
Define the boundary flux \(B_{\ell m}(T)\) as the first term and the annular stress moment
\[
M_{\ell m}(T)=
\int_{A_P}T:\nabla^2\overline{P_{\ell m}}\,dx.
\]
Then the compatibility condition is exactly \(B_{\ell m}(T)+M_{\ell m}(T)=0\).

### DSS boundary cancellation

Suppose the tensor has the resonant DSS covariance
\[
T(e^P R x)=e^{-(\ell+1)P}R\,T(x)R^\top
\]
for a rotation \(R\), and the harmonic polynomial is invariant:
\[
P_{\ell m}(Rx)=P_{\ell m}(x).
\]
Then:
- \(P_{\ell m}\) scales by \(e^{\ell P}\).
- \(\nabla P_{\ell m}\) scales by \(e^{(\ell-1)P}\).
- \(\partial_jT_{ij}\) scales by \(e^{-(\ell+2)P}\).
- \(T\) scales by \(e^{-(\ell+1)P}\).
- Surface measure scales by \(e^{2P}\).

Both boundary integrands therefore have net scaling exponent zero. The outer and inner boundary integrals have opposite orientations and cancel. Consequently,
\[
\boxed{
\int_0^P H_{\ell m}(s)\,ds
=M_{\ell m}(T)
=\int_{A_P}T:\nabla^2\overline{P_{\ell m}}\,dx.
}
\]
The invariant-mode compatibility condition is precisely the vanishing of this annular stress moment.

If \(T\) is supported away from the two boundary spheres, the boundary term vanishes directly, without needing the DSS boundary-matching argument.

## 3. Which angular degrees are automatic?

Because \(P_{\ell m}\) is harmonic, \(\operatorname{tr}(\nabla^2P_{\ell m})=0\). Thus only the trace-free anisotropic part of the stress contributes:
\[
T:\nabla^2P_{\ell m}
=\operatorname{TF}(T):\nabla^2P_{\ell m}.
\]
In particular, an isotropic stress \(T=\varphi I\) has zero moment.

For \(\ell=0\), \(P_{\ell m}\) is constant. For \(\ell=1\), it is linear. In both cases its Hessian vanishes, so compatibility follows from the boundary cancellation.

For every \(\ell\ge2\), the Hessian is nonzero. The compatibility condition is then a genuine stress-multipole cancellation. Symmetry of \(T\), incompressibility of a velocity generating \(T=u\otimes u\), and DSS covariance do not by themselves force this moment to vanish.

## 4. Explicit divergence-free DSS test field with nonzero moment

Take the invariant degree-three harmonic polynomial
\[
P_3(x)=x_1^3-3x_1x_2^2,
\qquad \Delta P_3=0.
\]
Choose an even smooth compactly supported function \(\phi\) on \(\mathbb R\), and positive widths
\[
A=2\varepsilon,\qquad B=C=\varepsilon
\]
with \(\varepsilon\) sufficiently small. Put
\[
\psi(x)=
\phi\!\left(\frac{x_1-2}{A}\right)
\phi\!\left(\frac{x_2}{B}\right)
\phi\!\left(\frac{x_3}{C}\right),
\qquad
u=(\partial_2\psi,-\partial_1\psi,0).
\]
The support lies inside \(1<|x|<e\) for sufficiently small \(\varepsilon\), and
\[
\nabla\cdot u=\partial_1\partial_2\psi-\partial_2\partial_1\psi=0.
\]
Let \(I_0=\int_{\mathbb R}\phi^2>0\) and \(I_1=\int_{\mathbb R}(\phi')^2>0\). Direct separation of variables gives
\[
\int u_1^2\,dx=\frac{AC}{B}I_0^2I_1,\qquad
\int u_2^2\,dx=\frac{BC}{A}I_0^2I_1.
\]
Evenness and \(\int\phi\phi'=0\) give
\[
\int x_2u_1u_2\,dx=0,\qquad
\int x_1(u_1^2-u_2^2)\,dx
=2C I_0^2I_1\left(\frac AB-\frac BA\right).
\]
Since
\[
\nabla^2P_3=
\begin{pmatrix}
6x_1&-6x_2&0\\
-6x_2&-6x_1&0\\
0&0&0
\end{pmatrix},
\]
the stress moment is
\[
\begin{aligned}
M_{30}(u\otimes u)
&=\int (u\otimes u):\nabla^2P_3\,dx\\
&=12C I_0^2I_1\left(\frac AB-\frac BA\right)\\
&=18\varepsilon I_0^2I_1>0.
\end{aligned}
\]
The normalization of \(Y_{30}\) only multiplies this by a nonzero constant.

Now repeat this compactly supported field on logarithmic annuli with period \(P=1\), using
\[
u(e^k x)=e^{-2k}u(x),\qquad k\in\mathbb Z.
\]
The copies are smooth across annulus boundaries because the support is separated from those boundaries. The field is divergence-free on the punctured space. Its stress scales as \(e^{-4P}\), and its double divergence scales as \(e^{-6P}\). These are exactly the resonant exponents \(\ell+1=4\) and \(\ell+3=6\) for \(\ell=3\), so \(H_{30}(s)\) is periodic. The boundary term is zero on the fundamental annulus, but the stress moment is strictly positive. Therefore the invariant zero-frequency source has nonzero mean and the periodic pressure-value equation has no solution.

This is an algebraic counterexample to automatic compatibility from divergence-free structure and resonant DSS scaling alone. It is not a Navier–Stokes solution and makes no claim of blow-up.

## 5. Secular alternative if compatibility fails

Let
\[
\overline H_{\ell m}=\frac1P\int_0^P H_{\ell m}(s)\,ds.
\]
Averaging the pressure ODE over a period gives
\[
-(2\ell+1)\,\overline{Q_{\ell m}'}
=-\overline H_{\ell m}.
\]
Thus any solution with nonzero source mean must contain the secular term
\[
Q_{\ell m}(s)=
\frac{\overline H_{\ell m}}{2\ell+1}s
+\widetilde Q_{\ell m}(s),
\]
where \(\widetilde Q_{\ell m}\) can be periodic after solving the zero-mean equation. In physical radius this creates a pressure contribution proportional to
\[
r^{-\ell-1}\log r\,Y_{\ell m}(\omega).
\]
Hence a nonzero stress moment either rules out the pure DSS pressure ansatz or requires an explicitly enlarged logarithmic-resonance ansatz.

## 6. Consequences for the blow-up programme

For every eigenvector fixed by the spatial monodromy, the candidate profile must satisfy the corresponding annular stress-moment cancellation. For rational rotations this applies to every invariant harmonic in the fixed subspace; for irrational rotations it applies to the invariant subspace that remains, including the axisymmetric mean mode. The condition must be checked separately at each resonant expansion order.

The next mathematical tasks are:
1. Identify the actual stress coefficient at each resonant order of the candidate profile.
2. Compute its invariant harmonic moments, including all core and outer contributions.
3. Determine whether the Navier–Stokes equations impose additional cancellations beyond incompressibility and DSS covariance.
4. If a moment is nonzero, decide whether the candidate is excluded or a controlled logarithmic resonance can be incorporated without breaking the remaining profile and stability estimates.

This result sharpens the NS-67 zero-mode compatibility obligation. It does not verify the Alpöge–Buckmaster construction, establish a candidate profile, or prove unforced finite-time blow-up.

## 7. Validation

Run:
- python3 -B -W error -m unittest research.test_ns69_annular_stress_moment_compatibility -v
- python3 -B -O research/test_ns69_annular_stress_moment_compatibility.py
- python3 -B -OO research/test_ns69_annular_stress_moment_compatibility.py

The checker verifies the degree-three harmonic and Hessian, the divergence-free stream-function identity, the exact positive anisotropic moment coefficient, the resonant scaling exponents, the boundary-flux scaling cancellation, and the secular slope formula. The analytic annular identity is proved above; the test field is explicitly not claimed to solve Navier–Stokes.
