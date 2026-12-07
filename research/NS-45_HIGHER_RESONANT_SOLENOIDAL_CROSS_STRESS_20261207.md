# NS-45 — A nonzero quadrupole at the second DSS pressure resonance

Date: 2026-12-07
Base: canonical `main` at `0444a15ad1aeeee8b65edf413ea220bcdf4bc4e6`
Evidence: R1 exact homogeneous-field calculation; no profile or blow-up construction.

## Result

The NS-42 resonance ladder has a genuine nonlinear obstruction at its first higher rung. The degree-two resonance `delta=1` is **not** automatically cancelled by solenoidality of the leading and subleading velocity tails.

Let
`a(x,y,z)=(-y,x,0)`, `r=(x^2+y^2+z^2)^{1/2}`, and define
[
V=a/r^2,qquad U=a/r^3.
]
Then `V` is homogeneous of degree `-1`, `U` is homogeneous of degree `-2`, and both are divergence-free on (mathbb R^3\setminus\{0\}). For the velocity expansion (W=V+\epsilon U), the coefficient of `epsilon` in (W\otimes W) is (V\otimes U+U\otimes V=2a\otimes a/r^5).

Direct differentiation gives the cross-stress pressure source
[
\partial_i\partial_j(V_iU_j+U_iV_j)
=\frac{2(3x^2+3y^2-2z^2)}{r^7}
=r^{-5}\left(\frac83-\frac{20}{3}P_2(z/r)\right),
]
where (P_2(c)=(3c^2-1)/2). Thus the degree-two coefficient is
[
h_2=-20/3\ne0.
]
This source has radial exponent (r^{-5}=r^{-4-\delta}) with (\delta=1), exactly the NS-42 resonance (\delta=\ell-1) at (\ell=2).

With the convention (-\Delta q=\partial_i\partial_j(W_iW_j)), the resonant quadrupole pressure is therefore
[
q_{2,\mathrm{res}}=-\frac43 r^{-3}\log r\,P_2(z/r),
]
up to addition of a homogeneous harmonic (r^{-3}P_2) term. The logarithmic coefficient cannot be removed by that harmonic gauge freedom.

## Proof outline

1. (a\cdot x=0) and (\nabla\cdot a=0). Hence for every radial scalar (f(r)), (\nabla\cdot(f(r)a)=0); in particular (V) and (U) are solenoidal.
2. The cross stress is exactly (2a_i a_j r^{-5}). Applying the product rule twice yields the displayed source.
3. Since (P_2(z/r)=(3z^2/r^2-1)/2), the angular decomposition is (8/3-(20/3)P_2).
4. The radial spherical Laplacian identity differentiated in the exponent gives
[
-\Delta(r^{-(\ell+1)}\log r\,Y_\ell)
=(2\ell+1)r^{-(\ell+3)}Y_\ell.
]
For (ell=2), division of (h_2=-20/3) by (5) gives (-4/3).

## Why this matters

The degree-one annular-flux cancellation for a homogeneous (-1) tail does not generalize automatically to the first subleading quadrupole. A DSS tail certificate that allows a nonzero degree-two (r^{-2}) velocity correction must either:
- include and control the resulting (r^{-3}\log r) quadrupole pressure term;
- prove a stronger structural cancellation for the actual candidate profile; or
- impose a quantified vanishing condition on the resonant degree-two source coefficient.

This is a counterexample to a *generic automatic-cancellation assumption*, not a counterexample to the Alpöge–Buckmaster construction or to Navier–Stokes regularity. The chosen fields are homogeneous exterior model fields, singular at the origin, and are not smooth finite-energy initial data or a global DSS profile.

## Reproducible validation

`python3 research/test_ns45_quadrupole_resonance.py`

The checker evaluates the divergence identities, the double-divergence cross-stress formula, and the (P_2) decomposition at rational points with rational radius, using exact fractions. It also checks the resonant coefficient relation. The symbolic proof above supplies the identity for all (x\ne0).

## Limitations and next obligations

- Determine whether the actual candidate DSS profile has a degree-two (r^{-2}) velocity tail.
- Derive the coefficient from the full nonlinear profile equations, including all angular mode couplings and pressure gauge.
- Extend to the full higher resonance ladder ((\ell,\delta=\ell-1)), and characterize which solenoidal tail pairs can excite each resonant harmonic.
- Match the exterior pressure to the core and global Riesz pressure.
- No DSS profile or smooth-data finite-time blow-up solution is constructed.
