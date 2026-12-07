# NS-48 — A solenoidal swirl family excites every higher DSS pressure resonance

Date: 2026-12-07
Base: `31f84e448caa9bd4255a67c56e5f79a33dea215b`
Evidence: R1 exact homogeneous-field calculation with an exact-rational Legendre projection checker. No smooth profile or blow-up construction.

## Result

The degree-two example in NS-45 extends to every resonance rung \\(\ell\ge2\\). Let
[
a(x,y,z)=(-y,x,0),\quad r=|x|,\quad c=z/r,
]
and define
[
V=r^{-2}a,\qquad U_\ell=r^{-(\ell+1)}P_\ell(c)a,
]
where (P_\ell) is the Legendre polynomial. Both fields are homogeneous, divergence-free on (r>0), and the correction (U_\ell) has degree (-\ell), i.e. tail gap (\delta=\ell-1).

The cross stress is
[
V\otimes U_\ell+U_\ell\otimes V
=2P_\ell(c)\,a\otimes a\,r^{-(\ell+3)}.
]
Writing (p=\ell+3), direct differentiation gives
[
S_\ell:=\partial_i\partial_j(V_iU_{\ell,j}+U_{\ell,i}V_j)
=2r^{-p}\left[-2P_\ell+c(1-c^2)P_\ell'
+p(1-c^2)P_\ell\right].
]
The complete angular expansion is a three-mode coupling:
\[
G_\ell(c)= -\frac{2(\ell+1)(\ell+2)}{2\ell+1}P_{\ell+2}(c)
+\frac{2\ell(\ell-1)}{2\ell-1}P_\ell(c)
-\frac{4\ell(\ell-1)}{(2\ell-1)(2\ell+1)}P_{\ell-2}(c).
\]
Thus the same solenoidal pair excites the resonant degree-\(\ell\) mode together with explicit nonresonant neighbors at degrees \(\ell-2\) and \(\ell+2\).

The degree-\(\ell\) Legendre coefficient is exactly
[
oxed{h_\ell=\frac{2\ell(\ell-1)}{2\ell-1}>0\quad(\ell\ge2).}
]
Thus every higher resonance (\delta=\ell-1) can be excited by a solenoidal leading/subleading swirl pair. The first rung (\ell=1) vanishes, consistent with the leading degree-one cancellation.

For the convention (-\Delta q=S_\ell), the resonant pressure component is
[
q_{\ell,\mathrm{res}}=
\frac{2\ell(\ell-1)}{(2\ell-1)(2\ell+1)}
r^{-(\ell+1)}\log r\,P_\ell(c),
]
up to addition of a homogeneous harmonic (r^{-(\ell+1)}P_\ell(c)) term.

At (\ell=2), this family has (h_2=4/3) and logarithmic pressure coefficient (4/15). This is a different angular-tail witness from the NS-45 constant-swirl example and from the NS-47 derivative-Legendre family, which has (h_2=-20/3).

## Derivation

Since (a=Ax) with (A^T=-A), (\nabla\cdot a=0), (a\cdot x=0), and (a\cdot\nabla c=0). Therefore both (r^{-2}a) and (r^{-(\ell+1)}P_\ell(c)a) are divergence-free.

Also (A^2x=(-x,-y,0)). In the first divergence of the cross stress, derivatives falling on (P_\ell(c)) or (r^{-p}) vanish when contracted with (a), leaving (2P_\ell(c)A^2x,r^{-p}). The second divergence uses
[
\nabla\cdot(A^2x)=-2,\quad
(A^2x)\cdot\nabla c=c(1-c^2),\quad
(A^2x)\cdot\nabla r^{-p}=p(1-c^2)r^{-p},
]
which yields (S_\ell) above.

For the projection, let
[
I_0=\int_{-1}^1P_\ell^2dc=\frac{2}{2\ell+1},\quad
I_2=\int_{-1}^1c^2P_\ell^2dc
=\frac{2(4\ell^3+6\ell^2-1)}
{(2\ell+1)^2(2\ell+3)(2\ell-1)}.
]
Integration by parts gives
[
\int_{-1}^1c(1-c^2)P_\ell'P_\ell dc
=-\frac12I_0+\frac32I_2.
]
Substitution into (h_\ell=(2\ell+1)\int[-2P_\ell^2+c(1-c^2)P_\ell'P_\ell+p(1-c^2)P_\ell^2]dc) simplifies to the boxed coefficient.

Finally,
[
-\Delta(r^{-(\ell+1)}\log r\,P_\ell(c))
=(2\ell+1)r^{-(\ell+3)}P_\ell(c),
]
giving the logarithmic pressure coefficient.

## Implication for candidate-profile auditing

A generic solenoidal-tail argument cannot assume all higher resonant source coefficients vanish. If the actual DSS profile has a degree-(\ell) subleading swirl component of this form, the corresponding pressure coefficient must be computed and matched. A certificate must either control the coefficient, prove an additional cancellation for its actual profile, or include the resonant logarithmic pressure term in its tail model.

This does not show that the Alpöge–Buckmaster candidate contains this component. The constructed fields are singular at the origin and do not define smooth finite-energy initial data or a global DSS solution. This is a model obstruction to automatic cancellation, not a blow-up theorem.

## Validation and limitations

The exact-rational checker constructs (P_\ell) by recurrence, computes the angular source polynomial, integrates it exactly on ([-1,1]), and verifies the closed coefficient for (1\le\ell\le16). It also checks the resonant logarithmic coefficient and the first-rung cancellation.

Outstanding: derive the actual candidate's angular tail coefficients, control all cross-mode interactions, match the core/global pressure, and verify the one-period regularity bounds. No certificate or blow-up conclusion is established.
