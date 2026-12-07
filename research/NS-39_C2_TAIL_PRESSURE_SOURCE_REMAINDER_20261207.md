# C2 homogeneous-tail pressure-source remainder from a solenoidal asymptotic expansion

Date: 2026-12-07
Task: NS-39
Evidence: R1 conditional analytic lemma with an R2 exact-rational non-axisymmetric regression. This is not a candidate profile estimate or blow-up theorem.

## Theorem

Let W be a smooth divergence-free field on {|x|>R0} and suppose
[
W(r,\omega)=W_0(r,\omega)+R(r,\omega),\qquad
W_0(r,\omega)=r^{-1}V(\omega),
]
where V is smooth, W0 is divergence-free, and for some delta>0
[
|\nabla^k R(x)|\le M_k |x|^{-1-\delta-k},\qquad k=0,1,2.
]
Let N(W)=(W\cdot\nabla)W=div(W\otimes W), and define the degree-one pressure-source coefficient
[
h_a(r)=\frac{3}{4\pi}\int_{S^2}(a\cdot\omega)\,div N(W)(r\omega)\,d\omega
]
for a fixed unit vector a. Then
[
\boxed{h_a(r)=O(r^{-4-\delta}).}
]

## Proof

Write N0=N(W0)=r^-3 G(omega), so G is the angular coefficient of the homogeneous convective field. The leading field W0 is divergence-free and homogeneous of degree -1. Set T=W0 tensor W0; then T is homogeneous of degree -2 and N0_i=partial_j T_ij.

For any R1<R2, the divergence theorem on the annulus gives
[
\int_{R_1<|x|<R_2}N_{0,i}\,dx
=\int_{S_{R_2}}T_{ij}\omega_j\,dS
-\int_{S_{R_1}}T_{ij}\omega_j\,dS=0,
]
because the boundary integral equals \(\int_{S^2}V_i(V\cdot\omega)d\omega\), independent of radius. On the other hand, homogeneity gives
[
\int_{R_1<|x|<R_2}N_{0,i}\,dx
=\log(R_2/R_1)\int_{S^2}G_i(\omega)\,d\omega.
]
Therefore \(\int_{S^2}G\,d\omega=0\).

The polar divergence formula for \(N_0=r^{-3}G\) is
[
div N_0=r^{-4}(-G_r+div_{S^2}G_{tan}).
]
Since \(a=(a\cdot\omega)\omega+\nabla_{S^2}(a\cdot\omega)\), integration by parts on the sphere yields
[
\int_{S^2}(a\cdot\omega)\,r^4 div N_0\,d\omega
=-a\cdot\int_{S^2}G\,d\omega=0.
]
Thus the leading homogeneous pressure source has exactly zero degree-one projection, including when V has a nonzero radial component.

Finally,
[
N(W)-N(W_0)=R\cdot\nabla W_0+W_0\cdot\nabla R+R\cdot\nabla R.
]
The assumed k=0,1,2 bounds imply
\(|N(W)-N(W_0)|=O(r^{-3-\delta})\) and
\(|\nabla(N(W)-N(W_0))|=O(r^{-4-\delta})\).
Its divergence is therefore O(r^-4-delta). The leading term has zero degree-one projection, proving the stated bound.

## Why this matters for the global pressure dipole

The global Green-function identity in PR #1241 assumes the degree-one source remainder \(h_a(r)=O(r^{-4-\delta})\). This theorem derives that assumption from a concrete C2 differentiated velocity-tail bound, together with the exact homogeneous solenoidal cancellation. It therefore identifies the precise regularity input needed to connect a velocity asymptotic expansion to the global pressure-dipole limit.

## Exact-rational regression

The companion checker uses the non-axisymmetric degree-two spherical harmonics phi=xy and psi=xz, with
\(A=6phi\), \(B=grad_S phi+omega\times grad_S psi\), and \(V=A omega+B\). This profile has nonzero radial component A and is exactly solenoidal. It computes the homogeneous convective coefficient \(G=-AV+B\cdot\nabla V\) and verifies all three exact spherical means vanish. The regression also checks coordinate-permuted witnesses. The test additionally constructs a divergence-free toroidal remainder \(R=r^{-2}T(omega)\), with \(T=omega\times grad_S(yz)\). The exact degree-one projection of the cross term in \(div N(W_0+R)\) is \(r^{-5}(0,-2,0)\). Thus the \(r^{-4-delta}\) source remainder rate is attained for delta=1 by an explicit non-axisymmetric solenoidal example; the exponent cannot generally be improved without stronger cancellation assumptions.

## Limitations

The theorem is conditional on the C2 differentiated remainder. It does not derive this bound from the Alpöge–Buckmaster certificate, prove it for an actual DSS profile, or control the global core-generated harmonic dipole. A relative-periodic candidate requires uniformity in the co-rotating phase. No profile existence or finite-time blow-up follows.
