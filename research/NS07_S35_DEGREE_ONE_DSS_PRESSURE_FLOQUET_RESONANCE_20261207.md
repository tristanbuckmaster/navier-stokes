# NS-07-S35 — Degree-one zero-Floquet resonance in the DSS pressure tail

**Date:** 2026-12-07
**Parent:** NS-07
**Evidence level:** R1 exact spherical-harmonic/Floquet ODE / R2 exact-rational regression
**Related:** NS-07-S31 pressure far-field decay; NS-07-S34 pressure logarithm barrier

## Objective

Refine the S34 pressure condition for a discretely self-similar (DSS) tail. The logarithm is not caused by every degree-one angular component separately: it is caused by the **zero log-frequency / phase-average degree-one component** of the leading pressure Poisson source.

This gives a sharp, profile-specific certificate target that is weaker than requiring a finite first absolute moment.

## 1. Leading DSS pressure source

Assume, at a fixed similarity time \(s\), the pressure Poisson source has the asymptotic form
\[
f(s,r,\omega)
=r^{-4}F(\phi,\omega)+O(r^{-4-\varepsilon}),
\qquad \phi=s-2\log r,
\tag{1}
\]
where \(F(\phi,\omega)\) is smooth and periodic in \(\phi\) with period \(S\), and the remainder has enough uniform angular/derivative control for its Newtonian potential to contribute no \(r^{-2}\log r\) term.

Decompose the angular source into spherical harmonics. Its degree-one component is uniquely
\[
F_1(\phi,\omega)=b(\phi)\cdot\omega,
\qquad
b(\phi)=\frac{3}{4\pi}\int_{S^2}\omega F(\phi,\omega)\,d\omega.
\]
Let
\[
\bar b=\frac1S\int_0^S b(\phi)\,d\phi.
\]

## 2. Exact resonant radial equation

For the degree-one pressure component, seek
\[
q_1(s,r,\omega)=r^{-2}Q(\phi)\cdot\omega.
\]
Using \(\phi=s-2\log r\) and the spherical Laplacian eigenvalue \(-2\) for degree one, direct differentiation gives
\[
\Delta q_1
=r^{-4}(4Q''+6Q')\cdot\omega.
\]
Therefore the equation \(-\Delta q=f\) reduces exactly to
\[
\boxed{-4Q''(\phi)-6Q'(\phi)=b(\phi).}
\tag{2}
\]

The operator on the left annihilates constants. Integrating (2) over one period shows that a periodic solution exists only if
\[
\boxed{\bar b=0.}
\tag{3}
\]
Conversely, if \(\bar b=0\), the periodic ODE has a periodic solution, unique after fixing its additive constant. Its nonzero Fourier modes are obtained by dividing by the nonvanishing Floquet multipliers.

If \(\bar b\ne0\), write \(b=\bar b+(b-\bar b)\). The zero mode has the secular solution
\[
Q_{\rm sec}(\phi)=-\frac{\bar b}{6}\phi.
\]
Since \(\phi=s-2\log r\), this yields
\[
\boxed{
q_{1,\rm sec}(s,r,\omega)
=\frac13(\bar b\cdot\omega)r^{-2}\log r
+O_s(r^{-2}).
}
\tag{4}
\]
The remaining zero-mean periodic modes contribute bounded log-periodic \(O(r^{-2})\) pressure terms.

Thus the coefficient of the S31 logarithm is exactly the zero log-frequency degree-one component of the leading DSS pressure source.

## 3. Fourier resolvent and exact multiplier

For a Fourier mode \(e^{i\xi_n\phi}\), \(\xi_n=2\pi n/S\), the operator in (2) has multiplier
\[
\boxed{m_n=4\xi_n^2-6i\xi_n.}
\]
For every \(n\ne0\), \(m_n\ne0\), so the periodic zero-mean component is invertible mode by mode. At \(n=0\), the multiplier vanishes; this is the unique resonant obstruction.

For period \(2\pi\), if
\[
b(\phi)=a\cos(n\phi)+c\sin(n\phi),
\]
and
\[
Q(\phi)=A\cos(n\phi)+B\sin(n\phi),
]
then (2) is equivalent to
\[
\begin{pmatrix}
4n^2&-6n\\
6n&4n^2
\end{pmatrix}
\begin{pmatrix}A\\B\end{pmatrix}
=
\begin{pmatrix}a\\c\end{pmatrix}.
\]
Its determinant is \(16n^4+36n^2>0\). This gives an explicit rational checker when the Fourier coefficients are rational and \(n\) is an integer.

## 4. Consequence for the S34 Case-B pressure requirement

S34 showed that the S31 envelope \(|\nabla q|=O(r^{-3}\log r)\) becomes \(O(\log R)\) in the moving frame and therefore does not establish Case B.

Under (1), condition (3) removes the leading secular logarithm. With the stated remainder control and the decaying Newtonian normalization, the pressure then has
\[
q=O(r^{-2}),\qquad \nabla q=O(r^{-3}),
\]
so the rescaled pressure gradient is uniformly \(O(1)\) on the fixed moving annulus.

This is a sharper DSS-specific sufficient condition than finite first absolute moment of the entire source: the leading degree-one mode may be nonzero at individual phases, provided its phase average vanishes. The actual candidate must still be checked for the uniform remainder and pressure normalization.

## 5. Direct certificate request for the candidate profile

Given the leading tail \(A(\phi,\omega)\), compute
\[
F(\phi,\omega)
=\lim_{r\to\infty}r^4
\partial_iW_j\partial_jW_i
\]
using the same characteristic phase \(\phi=s-2\log r\). Then evaluate
\[
\boxed{
\bar b=
\frac{3}{4\pi S}
\int_0^S\int_{S^2}
\omega F(\phi,\omega)\,d\omega\,d\phi.
}
\]
A rigorous proof that \(\bar b=0\), together with a uniform integrable remainder, removes the leading pressure logarithm. A certified nonzero component gives its exact secular coefficient through (4).

## Scope

This is an exact pressure-resonance classification under the explicit DSS asymptotic expansion (1). It does not establish that the candidate profile has that expansion, that \(\bar b\) vanishes, or that the remaining Laplacian/gluing/stability obligations close. It is not a blow-up theorem.
