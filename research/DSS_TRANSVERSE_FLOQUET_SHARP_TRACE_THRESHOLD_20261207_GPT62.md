# Sharp transverse Floquet momentum-trace threshold

Date: 2026-12-07
Status: exact finite-dimensional consequence of the rotating-DSS trace identity; conditional on a fixed nonidentity rotation and a separately controlled non-Floquet source remainder.

## Statement

Let Q in SO(3) be a fixed rotation through angle theta, with 0 < theta <= pi, and let a be its unit rotation axis. Write
f_perp(r) = (I-a tensor a) f(0,r).
The one-period degree-one momentum trace contains
T_Q(R) = (4 pi/(3P)) R^3 (Q-I) f(0,R).

On the plane perpendicular to a, Q-I has both singular values equal to
sigma_Q = 2 |sin(theta/2)|.
Consequently the exact identity
|T_Q(R)| = (8 pi/(3P)) |sin(theta/2)| R^3 |f_perp(R)|
holds. The axial component is invisible to this boundary defect.

If |f_perp(R)| is asymptotic to c R^{-beta}, with c>0, then:
- beta < 3: |T_Q(R)| grows like R^{3-beta};
- beta = 3: |T_Q(R)| tends to a nonzero constant;
- beta > 3: |T_Q(R)| tends to zero.

Thus, provided the remaining viscous and nonlinear-plus-pressure terms in the full trace identity are independently o(1) (or have no matching cancellation), vanishing of the transverse Floquet contribution requires f_perp=o(R^{-3}); boundedness requires f_perp=O(R^{-3}). A generic O(R^{-1}) degree-one tail is insufficient by two powers.

## Proof

Choose an orthonormal basis (e1,e2) of the rotation plane. In this basis,
Q = [[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]. Then
(Q-I)^T(Q-I) = 2(1-cos(theta)) I = 4 sin^2(theta/2) I.
Taking norms gives |(Q-I)v|=2|sin(theta/2)||v| for every v in the rotation plane. Since Q fixes a, (Q-I)f=(Q-I)f_perp. Substitution in the exact one-period trace formula gives the identity and the three power thresholds.

## Scope and caveats

1. The result is for a fixed nonidentity orthogonal monodromy. For Q=I the Floquet defect is identically zero.
2. It is a necessary asymptotic gate for the isolated Floquet term, not a no-go theorem for the complete trace: another term could cancel it, but such cancellation must be derived with the same coefficient, direction and asymptotic order.
3. Cesaro averaging projects away f_perp and therefore cannot establish this pointwise-in-period trace bound.
4. No candidate profile or Alpoge-Buckmaster certificate is asserted to have this decay.
5. This lemma does not construct a profile or prove blow-up.

## Exact checker

The companion checker verifies the rotation-plane singular value, the trace prefactor, and the three exponent regimes using rational squared norms and exact rational arithmetic for rational sine/cosine test matrices. Trigonometric irrationality is avoided by using rational points on the unit circle; the identity is algebraic in c=cos(theta), s=sin(theta), c^2+s^2=1.

## Next falsifiable application

Extract the candidate's exact monodromy Q and degree-one transverse coefficient f_perp(0,R). Compare its certified decay exponent with the sharp beta=3 threshold. Then audit whether the other terms in the full trace can or cannot cancel the Floquet contribution. Do not infer a conclusion from the Cesaro-invariant axial component alone.
