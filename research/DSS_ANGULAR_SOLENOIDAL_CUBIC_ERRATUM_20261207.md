# Independent audit: degree-minus-one angular solenoidality and cubic budget

Date: 2026-12-07  
Status: conditional identities for a smooth stationary homogeneous exterior ansatz; no profile existence or blow-up theorem.

## Correct constraint

For a degree-minus-one field on \(\mathbb R^3\setminus\{0\}\),
\[
U(r,\theta)=r^{-1}A(\theta),\qquad A=a(\theta)\theta+B(\theta),\quad B\cdot\theta=0,
\]
spherical divergence gives
\[
\operatorname{div}U=r^{-2}(a+\operatorname{div}_{S^2}B).
\]
Thus incompressibility requires
\[
\boxed{\operatorname{div}_{S^2}B=-a,}
\]
not zero unless the radial coefficient vanishes. Integrating shows \(\int_{S^2}a=0\). This correction is essential: the incorrect zero-divergence constraint discards the entire poloidal sector.

## Correct angular identities

For the stationary homogeneous profile equation with viscosity \(\nu>0\), the radial/tangential split is
\[
B\cdot\nabla a-|B|^2-a^2-2q=\nu\Delta_{S^2}a,
\]
\[
\nabla^S_BB+\nabla_{S^2}q
=\nu(2\nabla_{S^2}a+\Delta^\nabla B-B),
\qquad \operatorname{div}_{S^2}B=-a.
\]
Here \(\Delta^\nabla\) is the nonpositive rough Laplacian. The pressure mean and integrated energy identity are
\[
\int_{S^2}q=-\frac12\int_{S^2}|B|^2,
\qquad
\nu\int_{S^2}|D_{S^2}A|^2
=\frac12\int_{S^2}a(|A|^2+2q).
\]
Using the radial equation and the solenoidal constraint gives
\[
\nu\int|D_{S^2}A|^2
=\frac14\int a^3+\frac{\nu}{2}\int|\nabla a|^2.
\]
The spherical Hodge identity then yields the necessary cubic condition
\[
\boxed{\int_{S^2}a^3
=4\nu\left(\frac12\int|\nabla a|^2-\int a^2
+\int|\operatorname{curl}_{S^2}B|^2\right)\ge0.}
\]
Nonnegativity follows from \(\int a=0\) and the first nonzero eigenvalue \(2\) of \(-\Delta_{S^2}\). Equality forces \(a\) to be degree one and the toroidal component to vanish. Substitution into the full tangential equation leaves residual \(-\tfrac32 a\nabla a\), so equality is only the zero field. Therefore any nonzero smooth stationary homogeneous profile in this ansatz must have \(\int a^3>0\).

This is not a no-go theorem for general DSS profiles: the reduction assumes a stationary homogeneous leading tail. Applying it to a time-periodic DSS profile requires a separate proof of tail stationarity and of all asymptotic hypotheses.

## Exact low-mode audit

For \(a=P_2(\cos\theta)=(3\cos^2\theta-1)/2\), choosing \(B=\nabla a/6\) enforces \(\operatorname{div}B=-a\). Normalized spherical averages are
\[
\langle a^2\rangle=1/5,\quad
\langle|\nabla a|^2\rangle=6/5,\quad
\langle a^3\rangle=2/35,\quad
\langle|B|^2\rangle=1/30.
\]
The scalar integrated identity is compatible at \(\nu=1/28\), but this pair is not asserted to solve the full angular PDE. The \(P_1\) equality case has zero cubic moment and fails the tangential equation by the residual above.

Regression: `check_dss_angular_solenoidal_erratum_20261207.py`. The checker uses exact fractions and explicit exceptions, so checks remain active under Python `-O` and `-OO`. It verifies algebraic/mode identities only, not a PDE solution or certificate.
