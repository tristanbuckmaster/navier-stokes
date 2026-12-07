# Two distinct DSS tail thresholds: Laplacian energy versus full-ball momentum defect

Date: 2026-12-07
Status: exact conditional comparison; no profile existence or blow-up claim.

## 1. The two quantities

For a homogeneous degree -1 leading tail and a remainder
\[
W=W_{-1}+R,\qquad
|R|+r|\nabla R|+|\partial_sR|\lesssim r^{-1-\delta},
\]
the tail-to-Laplacian reduction uses the drift remainder
\[
\mathcal LR=\tfrac12(R+y\cdot\nabla R)=O(r^{-1-\delta}).
\]
Its square-integrability at infinity is equivalent to
\[
\int^\infty r^2r^{-2-2\delta}\,dr<\infty
\quad\Longleftrightarrow\quad \delta>\tfrac12.
\]
This is the threshold needed in the cited conditional argument to put \(\mathcal LR\) in \(L^2\), and then infer \(\Delta W\in L^2\) from the profile equation when its other terms and the similarity-time derivative are controlled.

The full-ball vector-momentum defect is a different functional. Its degree-one poloidal projection is
\[
M_R^{(1p)}=-\frac{2\pi}{3}R^3(Rf_1(R))'a,
\]
where \(f_1(r)\) is the radial coefficient of the degree-one poloidal mode. If the selected remainder coefficient has
\[
f_1(r)=a_0r^{-1-\delta}+o(r^{-1-\delta}),
\quad
(rf_1)'=-\delta a_0r^{-1-\delta}+o(r^{-1-\delta}),
\]
then
\[
M_R^{(1p)}=\frac{2\pi}{3}\delta a_0R^{2-\delta}a
+o(R^{2-\delta}).
\]
Vanishing therefore requires \(\delta>2\), or a separate cancellation/vanishing of the leading coefficient at the borderline.

## 2. The gap interval

There is a genuine interval
\[
\boxed{\tfrac12<\delta<2}
\]
in which the subleading tail is strong enough for the conditional Laplacian-energy reduction, but not strong enough by itself to make the degree-one full-ball momentum defect vanish.

At \(\delta=2\), a nonzero coefficient can leave a constant defect. At \(\delta>2\), the selected tail contribution decays. At \(1/2<\delta<2\), it generally grows like \(R^{2-\delta}\).

This is not a contradiction between the two lemmas: \(\Delta W\in L^2\) is a bulk Sobolev statement, while \(M_R\) is a boundary-sensitive vector trace functional. The smooth annular counterexample already shows why a global \(H^1\) bound cannot replace the needed trace control.

## 3. Interaction with a tangential homogeneous leading tail

If the leading homogeneous tail is tangent to spheres and divergence-free, its degree-one poloidal radial component is absent. The toroidal and higher angular modes have zero spherical vector mean. Thus the momentum defect's degree-one poloidal selector is controlled by the corresponding projection of the remainder, not automatically by the full leading tangential tail.

The tail-to-Laplacian hypothesis \(R=O(r^{-1-\delta})\), with the differentiated bound, transfers to that angular projection. It therefore yields the same \(R^{2-\delta}\) defect scale, but no stronger decay than the stated exponent.

## 4. Consequence for the proof plan

Do not use the \(\delta>1/2\) hypothesis from the Laplacian-energy reduction as if it closed the full-ball momentum flux argument. Keep two separate gates:

1. **Bulk elliptic gate:** \(\delta>1/2\), plus the similarity-time derivative and pressure hypotheses, to obtain \(\Delta W\in L^2\).
2. **Momentum trace gate:** control \((rf_1(R))'\) strongly enough that \(R^3(rf_1(R))'\to0\), or derive a cancellation in the complete stress-flux identity.

This identifies a precise missing estimate in any attempted chain from tail regularity to zero full-ball defect. It is a proof-audit refinement, not evidence for or against the claimed DSS profile.
