# NS-56 — Exact resonance functional for axisymmetric toroidal tails

Publication base: canonical `main` at `881b6712d1a5ab39ab4ae85902828228f6a35d6a`. The earlier scratch draft was renumbered after task ID NS-51 was assigned to the merged finite-energy pressure-quadrupole result.
Evidence: R1 analytic functional identity; exact-rational polynomial regression.  
Scope: one axisymmetric toroidal cross-stress channel; not a DSS profile or blow-up construction.

## 1. Setup and theorem

Let \(r=|x|\), \(c=z/r\), and \(a(x,y,z)=(-y,x,0)\). For an integer
\(\ell\ge2\) and \(F\in C^1([-1,1])\), define
\[
V=\frac{a}{r^2},\qquad
U_\ell=\frac{aF(c)}{r^{\ell+1}}.
\]
Both fields are homogeneous, of degrees \(-1\) and \(-\ell\), and
divergence-free on \(\mathbb R^3\setminus\{0\}\). Indeed,
\[
\nabla\cdot a=0,\qquad a\cdot\nabla r=0,\qquad
a\cdot\nabla c=0,
\]
so every scalar multiplier \(f(r,c)a\) is solenoidal.

Use the incompressible pressure convention
\[
-\Delta p=\partial_i\partial_j(u_i u_j).
\]
The coefficient of the cross term in
\((V+\varepsilon U_\ell)\otimes(V+\varepsilon U_\ell)\) is
\[
T_{ij}=V_i(U_\ell)_j+(U_\ell)_iV_j
=2a_i a_jF(c)r^{-(\ell+3)}.
\]
Its double divergence is
\[
\partial_i\partial_jT_{ij}
=r^{-(\ell+3)}G_\ell[F](c),
\]
where
\[
G_\ell[F](c)
=2\left[(1-c^2)\{cF'(c)+(\ell+3)F(c)\}-2F(c)\right].
\]

Let \(P_j\) be the Legendre polynomials and define the Legendre
coefficients of \(F\) by
\[
f_j=\frac{2j+1}{2}\int_{-1}^1F(c)P_j(c)\,dc.
\]
The degree-\(\ell\) source coefficient is
\[
h_\ell[F]=\frac{2\ell+1}{2}
\int_{-1}^1G_\ell[F](c)P_\ell(c)\,dc.
\]
Then the exact resonance functional is
\[
\boxed{
h_\ell[F]=\frac{2\ell(\ell-1)}{2\ell-1}
\left(f_\ell-\frac{2\ell+1}{2\ell-3}f_{\ell-2}\right).
}
\]
In particular, **only the \(P_\ell\) and \(P_{\ell-2}\) coefficients of
the toroidal correction can affect this resonant projection**. All other
Legendre modes lie in the kernel of this single-rung functional.

## 2. Proof of the functional identity

Since \(a\cdot\nabla F(c)=a\cdot\nabla r=0\), the first divergence is
\[
\partial_jT_{ij}
=2(a\cdot\nabla)a_i\,F(c)r^{-(\ell+3)}
=-2x_{\perp,i}F(c)r^{-(\ell+3)},
\]
where \(x_\perp=(x,y,0)\) and
\((a\cdot\nabla)a=-x_\perp\). Also
\[
x_\perp\cdot\nabla r=r(1-c^2),\qquad
x_\perp\cdot\nabla c=-c(1-c^2).
\]
Taking the remaining divergence gives the stated \(G_\ell[F]\).

For the projection, integrate the \(F'\) term by parts. The boundary
term vanishes because of the factor \(1-c^2\), and
\[
\begin{aligned}
h_\ell[F]
&=(2\ell+1)\int_{-1}^1
F(c)(1-c^2)\{\ell P_\ell(c)-cP_\ell'(c)\}\,dc.
\end{aligned}
\]
The Legendre derivative identity
\[
(1-c^2)P_\ell'=\ell(P_{\ell-1}-cP_\ell)
\]
and recurrence
\[
cP_{\ell-1}
=\frac{\ell P_\ell+(\ell-1)P_{\ell-2}}{2\ell-1}
\]
reduce the kernel to
\[
(1-c^2)(\ell P_\ell-cP_\ell')
=\frac{\ell(\ell-1)}{2\ell-1}(P_\ell-P_{\ell-2}).
\]
Legendre orthogonality now gives the boxed formula.

## 3. Necessary and sufficient cancellation condition

For this cross-stress channel,
\[
h_\ell[F]=0
\quad\Longleftrightarrow\quad
\boxed{f_\ell=\frac{2\ell+1}{2\ell-3}f_{\ell-2}.}
\]
Thus solenoidality alone does not determine whether the resonance is
present. The two relevant angular coefficients must satisfy this exact
linear relation to cancel it. In particular,
\[
F=P_\ell+\frac{2\ell-3}{2\ell+1}P_{\ell-2}
\]
is a nonzero smooth toroidal correction whose degree-\(\ell\) resonant
projection vanishes, while either basis mode separately generally
excites it.

## 4. Sharp \(L^2\) bound

With the ordinary \(L^2(-1,1)\) inner product, the Riesz representer is
\[
K_\ell(c)=\frac{\ell(\ell-1)}{2\ell-1}
(P_\ell(c)-P_{\ell-2}(c)),
\qquad h_\ell[F]=(2\ell+1)\langle F,K_\ell\rangle.
\]
Orthogonality yields
\[
\|K_\ell\|_2^2
=\frac{4\ell^2(\ell-1)^2}
{(2\ell-1)(2\ell+1)(2\ell-3)}.
\]
Consequently the exact operator norm is
\[
\boxed{
|h_\ell[F]|
\le
2\ell(\ell-1)
\sqrt{\frac{2\ell+1}{(2\ell-1)(2\ell-3)}}\,
\|F\|_{L^2(-1,1)}.
}
\]
The constant is sharp, with equality precisely when \(F\) is a scalar
multiple of \(K_\ell\) (including the zero case).

## 5. Resonant pressure and relation to earlier witnesses

At the radial exponent \(r^{-(\ell+3)}\), the degree-\(\ell\) pressure
mode is resonant. The differentiated radial Laplacian identity is
\[
-\Delta\!\left(r^{-(\ell+1)}\log r\,P_\ell(c)\right)
=(2\ell+1)r^{-(\ell+3)}P_\ell(c).
\]
Therefore the forced logarithmic coefficient in this channel is
\[
q_{\ell,\mathrm{res}}
=\frac{h_\ell[F]}{2\ell+1}
r^{-(\ell+1)}\log r\,P_\ell(c),
\]
up to a homogeneous harmonic term. The harmonic gauge cannot remove
the logarithmic coefficient.

This functional unifies the axisymmetric examples:
- \(F=P_\ell\) gives \(h_\ell=2\ell(\ell-1)/(2\ell-1)\), the NS-46
  swirl family.
- \(F=P'_{\ell-1}\), whose \(P_{\ell-2}\) coefficient is \(2\ell-3\),
  gives \(h_\ell=-2\ell(\ell-1)(2\ell+1)/(2\ell-1)\), the NS-47 family.
- \(F=P_{\ell-2}\) gives
  \(h_\ell=-2\ell(\ell-1)(2\ell+1)/((2\ell-1)(2\ell-3))\).

The result complements prescribed-family angular multiplier estimates:
it identifies the exact two-mode cancellation kernel for a general
axisymmetric toroidal correction, rather than only estimating a
one-parameter family.

## 6. Limitations and next obligations

The theorem concerns one frozen-slice, axisymmetric toroidal
degree-\(-1\)/degree-\(-\ell\) cross interaction. Other poloidal,
non-axisymmetric, time-dependent, and correction-correction terms in
the full profile pressure source may add to or cancel this coefficient.
The result does not show that the actual DSS candidate contains this
tail, that its two modal coefficients satisfy or violate the cancellation
relation, or that a global pressure/core matching exists.

Next, extract \(f_\ell(s)\) and \(f_{\ell-2}(s)\) from the actual
candidate's angular tail equations or certificate, sum all bilinear
channels, and match the resulting logarithmic pressure modes to the
global Riesz pressure. No smooth finite-energy initial data, actual
Navier–Stokes trajectory, or finite-time blow-up theorem is established.

## 7. Reproducible validation

Run:
```sh
python3 -B research/test_ns51_axisymmetric_resonance_functional.py
python3 -B -O research/test_ns51_axisymmetric_resonance_functional.py
python3 -B -OO research/test_ns51_axisymmetric_resonance_functional.py
```
The checker uses only standard-library exact rational polynomial
arithmetic. It verifies the projection functional, the two-mode kernel,
the cancellation hyperplane, the sharp \(L^2\) norm, and the pressure
logarithm coefficient for a finite range of degrees. It is an algebraic
regression, not a certificate for the candidate profile.
