# NS-47 — An explicit solenoidal family excites every higher DSS pressure resonance

Date: 2026-12-07
Base: canonical `main` at `70a54bbe0890686fa3416b1b428643044d8ae8c2`
Evidence: R1 exact family identity; no profile or blow-up construction.

## Theorem

For every integer `ell >= 2`, there are smooth-on-the-punctured-space divergence-free homogeneous vector fields (V) and (U_\ell), of degrees (-1) and (-\ell), whose cross-stress pressure source has a nonzero degree-`ell` spherical-harmonic coefficient at the exact NS-42 resonance `delta=ell-1`.

Let
[
a(x,y,z)=(y,-x,0),\quad r=|x|,\quad c=z/r,
]
and let (P_n) denote the Legendre polynomial. Define
[
V=\frac{a}{r^2},\qquad
U_\ell=\frac{a P'_{\ell-1}(c)}{r^{\ell+1}}.
]
Both fields are homogeneous of the stated degrees and divergence-free on (mathbb R^3\setminus\{0\}).

With (F=P'_{\ell-1}) and (k=\ell+3), the cross-stress source is
[
\partial_i\partial_j(V_i(U_\ell)_j+(U_\ell)_iV_j)
=r^{-\ell-3}G_\ell(c),
]
where
[
G_\ell(c)=2\left[(1-c^2)(cF'(c)+(\ell+3)F(c))-2F(c)\right].
]
Using the Legendre differential equation and recurrence,
[
\boxed{
G_\ell(c)=
-\frac{2\ell(\ell-1)(2\ell+1)}{2\ell-1}P_\ell(c)
+\frac{4\ell(\ell-1)}{2\ell-1}P_{\ell-2}(c).
}
]
In particular, the resonant degree-`ell` source coefficient is
[
h_\ell=-\frac{2\ell(\ell-1)(2\ell+1)}{2\ell-1}\ne0.
]
Since (r^{-\ell-3}=r^{-4-\delta}) for (\delta=\ell-1), this is precisely the ((\ell,\delta=\ell-1)) resonance from NS-42.

Under the convention (-\Delta q=\partial_i\partial_j(W_iW_j)), the corresponding resonant pressure term is
[
\boxed{
q_{\ell,\mathrm{res}}=
-\frac{2\ell(\ell-1)}{2\ell-1}
r^{-\ell-1}\log r\,P_\ell(z/r).
}
]
The logarithmic coefficient cannot be removed by adding a homogeneous harmonic (r^{-\ell-1}P_\ell) term.

## Proof

The vector (a) satisfies (\nabla\cdot a=0), (a\cdot x=0), and (a\cdot\nabla c=0). Thus (\nabla\cdot(f(r,c)a)=0) for every smooth scalar (f), proving solenoidality of (V) and (U_\ell).

The cross stress is (2a_i a_jF(c)r^{-k}). Since (a\cdot\nabla F=0) and (a\cdot\nabla r=0), its first divergence is
[
\partial_j(2a_i a_jF r^{-k})
=2(a\cdot\nabla)a_iF r^{-k}
=-2(x,y,0)_iF r^{-k}.
]
Taking one more divergence and using
[
(x,y,0)\cdot\nabla c=-c(1-c^2),\quad
(x,y,0)\cdot\nabla r=r(1-c^2),
]
gives the displayed (G_\ell).

The Legendre ODE
[
(1-c^2)P''_{\ell-1}-2cP'_{\ell-1}
+\ell(\ell-1)P_{\ell-1}=0
]
and identity
[
(1-c^2)P'_{\ell-1}
=(\ell-1)(P_{\ell-2}-cP_{\ell-1})
]
reduce (G_\ell) to the stated two-mode expression; the standard three-term recurrence for (cP_{\ell-1}) gives its coefficients. Finally, the differentiated radial Laplacian identity
[
-\Delta(r^{-\ell-1}\log r\,P_\ell)
=(2\ell+1)r^{-\ell-3}P_\ell
]
gives the pressure coefficient.

## Why this matters

NS-45 gave the first higher-rung example at `ell=2`. This family proves that the issue is systematic: every higher rung of the scalar pressure resonance ladder can be excited by some divergence-free leading/subleading tail pair. Therefore, solenoidality alone does not remove any of the higher resonances.

For a candidate DSS profile, the relevant (P'_{\ell-1}) correction may or may not occur. The actual nonlinear profile equations must determine its coefficient. A valid tail certificate must either include and control the corresponding logarithmic pressure modes or prove the required mode-by-mode cancellation.

This is an exterior model family. (U_\ell) is singular at the origin for (\ell\ge2); these fields are not smooth finite-energy initial data or a global DSS profile.

## Reproducible validation

`python3 research/test_ns47_general_resonance_family.py`

The checker builds Legendre polynomials with exact rational coefficients, verifies the angular source identity and its (P_\ell/P_{\ell-2}) decomposition, and checks the nonzero resonant coefficient for `ell=2,...,14`.

## Limitations and next obligations

- Derive the actual candidate profile's subleading (P'_{\ell-1}) coefficients from its nonlinear equations/certificate.
- Establish uniform estimates for the full infinite angular resonance family, not just each fixed mode.
- Match the logarithmic pressure tails to the global Riesz pressure and the smooth core.
- No DSS profile or smooth-data finite-time blow-up solution is constructed.
