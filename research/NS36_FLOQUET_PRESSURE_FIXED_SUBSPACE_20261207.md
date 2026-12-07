# NS-36: Floquet solvability for the degree-one pressure mode

**Task:** NS-36
**Branch:** `research/NS-36-floquet-pressure-fixed-subspace-20261207`
**Status:** Conditional Floquet lemma and exact linear-algebra regression
**Purpose:** Clarify the pressure resonance for rotated/log-periodic DSS tails.

## 1. Setup and sign convention

Let (q) be the global pressure and write its degree-one far-field component as
[
q_1(r,\omega)=r^{-2}p(\xi)\cdot\omega,
\qquad \xi=\log r.
]
Let
[
\sigma_k(r)=\frac{3}{4\pi}\int_{S^2}(\Delta q)(r\omega)\omega_k\,d\omega,
\qquad H(\xi)=e^{4\xi}\sigma(e^\xi).
]
With this convention the radial degree-one Poisson equation is exactly
[
\boxed{p''(\xi)-3p'(\xi)=H(\xi).}
]
All signs below refer to (H=r^4(\Delta q)_1). If a source is instead defined using (-\Delta q), its sign must be reversed.

Assume (H:\mathbb R\to\mathbb R^3) is bounded and relatively periodic:
[
H(\xi+P)=R H(\xi),
\qquad R\in SO(3),\quad P>0.
]
We ask when there exists a bounded pressure coefficient with the same twist,
[
p(\xi+P)=R p(\xi).
]
This is the correct coefficient-level symmetry after factoring out the physical (r^{-2}) pressure scaling.

## 2. The bounded derivative solution

Put (z=p'). The equation becomes (z'-3z=H). The solution with no (e^{3\xi}) growing mode is
[
\boxed{
z(\xi)=-\int_0^\infty e^{-3t}H(\xi+t)\,dt.}
]
The integral converges for bounded (H), solves (z'-3z=H), and inherits the twist:
[
z(\xi+P)=Rz(\xi).
]
Thus the only remaining issue is whether this twisted derivative can be integrated to a twisted (p).

## 3. Fixed-subspace solvability theorem

Let
[
F=\operatorname{Fix}(R)=\ker(R-I),
\qquad P_F:\mathbb R^3\to F
]
be the orthogonal projector onto the fixed subspace. Since (R) is orthogonal,
[
\operatorname{Ran}(R-I)=F^\perp.
]

A twisted (p) must satisfy
[
(R-I)p(0)=\int_0^P z(\xi)\,d\xi.
]
Therefore it exists if and only if
[
P_F\int_0^P z(\xi)\,d\xi=0.
]
Integrating (z'-3z=H) over one period and using (z(P)=Rz(0)) gives
[
(R-I)z(0)-3\int_0^Pz(\xi)\,d\xi
=\int_0^P H(\xi)\,d\xi.
]
Projecting onto (F) eliminates the (R-I) term. Hence
[
P_F\int_0^Pz=-\frac13P_F\int_0^P H.
]
We obtain the exact criterion:
[
\boxed{
\text{A bounded (R)-twisted (p) exists}
\iff
P_F\int_0^P H(\xi)\,d\xi=0.}
]

When this condition holds, the component of (p(0)) in (F^\perp) is uniquely determined by inverting (R-I) on (F^\perp). Its component in (F) is free: it is the constant homogeneous pressure-dipole mode.

If the condition fails, the fixed-subspace component has a secular term. Writing
[
\overline H_F=\frac1P P_F\int_0^P H(\xi)\,d\xi,
]
the resonant part is
[
p_F(\xi)=-\frac13\overline H_F\,\xi+\text{bounded terms}.
]
Since (\xi=\log r), this produces an (r^{-2}\log r) pressure contribution.

## 4. Consequences for three-dimensional rotations

For a nontrivial (SO(3)) rotation about an axis (a), (F=\operatorname{span}\{a\}). The condition is only
[
\boxed{\int_0^P a\cdot H(\xi)\,d\xi=0.}
]
The two transverse mean components need not vanish. Requiring the full vector mean to be zero is too strong.

For (R=I), (F=\mathbb R^3), so the entire vector mean must vanish. For a half-turn, (R=\operatorname{diag}(-1,-1,1)), only the (z)-component of the mean is obstructed.

## 5. Exact half-turn examples

Take
[
R=\operatorname{diag}(-1,-1,1),\qquad P=\pi.
]
The fixed subspace is the (z)-axis.

**Transverse source with nonzero mean.** Let
[
H(\xi)=e_1\cos\xi.
]
Then (H(\xi+\pi)=RH(\xi)), and
[
\int_0^\pi H(\xi)\,d\xi=2e_1\ne0.
]
Nevertheless its fixed-axis projection is zero. The exact solution
[
p(\xi)=e_1\left(-\frac1{10}\cos\xi-\frac3{10}\sin\xi\right)
]
satisfies
[
p''-3p'=H,\qquad p(\xi+\pi)=Rp(\xi).
]
This explicitly disproves a full-vector mean-zero requirement for a nontrivial rotation.

**Fixed-axis resonant source.** Let (H(\xi)=e_3). Its fixed-axis mean is nonzero. The particular solution
[
p(\xi)=-\frac13\xi e_3
]
satisfies (p''-3p'=e_3), but is not twisted periodic. The resulting pressure contains the logarithmic term ( -\frac13r^{-2}\log r\,e_3\cdot\omega).

## 6. Separate tail Floquet symmetry from the global core dipole

The source (H) determines the derivative (p'), but not the constant homogeneous pressure dipole. Write the global coefficient schematically as
[
p(\xi)=\Pi+p_{\mathrm{part}}(\xi).
]
If the **entire global velocity and pressure** obey the same relative-periodic symmetry, covariance of the Riesz transform forces (\Pi\in F).

If only the **far-field velocity tail** is twisted, the smooth core need not share that symmetry. Its global Riesz-pressure moment can have (\Pi_\perp\ne0). Then the pressure has a twist defect ((I-R)\Pi), even though the tail source (H) is twisted. Tail symmetry alone must not be used to impose (\Pi\in F).

This distinction is consistent with the global pressure-dipole result in NS-35: the dipole is fixed by the global stress moment, not by the leading local source alone.

## 7. Research implications and limits

- For an exact spatially DSS profile with rotation, test the fixed-axis mean of the degree-one source over one log-radius period.
- A nonzero fixed-axis mean rules out a bounded pressure coefficient with the same twist and creates an (r^{-2}\log r) term.
- A nonzero transverse mean is not an obstruction; it can be absorbed by the transverse solution of the twisted boundary-value problem.
- If the tail is only asymptotically twisted, compute the global core dipole separately. Do not infer its fixed-subspace membership from the tail.
- This is a linear pressure-mode solvability result. It does not prove existence or nonexistence of a nonlinear DSS profile or a blow-up solution.

The exact checker is `research/check_ns36_floquet_pressure_fixed_subspace_20261207.py`.
## 8. Exact verification checklist

The checker verifies, using rational arithmetic:

1. For (R=\operatorname{diag}(-1,-1,1)), (F=\operatorname{span}(e_3)) and (\operatorname{Ran}(R-I)=\operatorname{span}(e_1,e_2)).
2. A nonzero transverse mean passes the fixed-subspace criterion.
3. A nonzero axial mean fails it.
4. For (R=I), the criterion reduces to full vector mean zero.
5. The exact transverse Fourier ansatz satisfies the coefficient equations for (p''-3p'=H).
6. The axial constant source has the secular solution (p=-\xi e_3/3).

The test is an exact linear-algebra/ODE regression, not a numerical profile computation.
