# Rotating-DSS monodromy forces the first three degree-one tail jets into the fixed subspace

Date: 2026-12-07
Status: exact conditional asymptotic consequence of the one-period Floquet identity; no profile is constructed.

## Setup

Let Q be a fixed orthogonal 3x3 matrix, P>0, and let f(s,r) be the degree-one poloidal radial coefficient of a smooth profile satisfying the twisted recurrence f(s+P,r)=Q f(s,r). Its exact one-period identity is

$$
(r\bar f)'=2\nu(\bar f''+4r^{-1}\bar f')-2(\bar n+\bar q_1')-\frac{2}{P}(Q-I)f(0,r).
$$

The corresponding full-ball momentum defect contains the monodromy contribution

$$
M_R^{\rm mon}=\frac{4\pi}{3P}R^3(Q-I)f(0,R).
$$

This term is not controlled by the decay of the averaged nonlinear-pressure source.

## Tail-jet theorem

Assume a finite asymptotic expansion

$$
f(0,R)=\sum_{j=1}^{N}c_jR^{-j}+\rho_N(R),
\qquad \rho_N(R)=O(R^{-N-1}),
$$

where the coefficient vectors c_j are independent of R. Then

$$
R^3(Q-I)f(0,R)
=\sum_{j=1}^{N}(Q-I)c_jR^{3-j}
+O(R^{2-N}).
$$

Consequently:

1. If N>=3 and the monodromy defect is bounded as R tends to infinity, then (Q-I)c_1=(Q-I)c_2=(Q-I)c_3=0.
2. If N>=3 and the monodromy defect tends to zero, the same three fixed-subspace conditions are necessary; after they hold, the remainder is O(R^{2-N}), hence tends to zero for N>=3.
3. In particular, for a nonidentity proper rotation in three dimensions, each of c_1,c_2,c_3 must be parallel to its rotation axis. For an orthogonal Q with no fixed vector, all three coefficients must vanish.

The proof of necessity is successive comparison of the distinct powers R^2, R^1 and R^0. The O(R^{-1}) remainder when N=3 cannot cancel any of those powers. No derivative estimate on rho_N is needed for this particular monodromy conclusion.

## Stronger threshold for a remainder-only tail

If only f(0,R)=R^{-1}c+O(R^{-1-\delta}) is known, then

$$
R^3(Q-I)f(0,R)
=R^2(Q-I)c+O(R^{2-\delta}).
$$

Thus boundedness first requires Qc=c. After this cancellation the remaining bound is only O(R^{2-delta}); it proves decay only when delta>2. A value-level O(R^{-1-delta}) remainder with 0<delta<=2 is not enough to close the monodromy defect. Further tail coefficients or an independent cancellation estimate are required.

This quantifies why the leading-tail fixed-subspace lemma alone does not close the rotating momentum-trace gate: it removes the R^2 term but says nothing about the next two tail jets.

## Proof

Apply Q-I to the finite expansion and multiply by R^3. Since Q is fixed and bounded, the remainder remains O(R^{-N-1}) before multiplication and O(R^{2-N}) afterwards. If the resulting expression is bounded, its R^2 coefficient must vanish, so (Q-I)c_1=0. Subtract that term; boundedness then forces (Q-I)c_2=0. Subtract again; boundedness forces (Q-I)c_3=0. Conversely, if these three coefficients are fixed and N>=3, the displayed expression is O(R^{2-N}), which tends to zero for N>=3. The fixed subspace of Q is ker(Q-I). For a proper rotation in SO(3), this is its axis unless Q=I.

## Falsifiable application to a candidate profile

The certificate/paper interface must supply either:
- a degree-one radial tail expansion through R^{-3} with an O(R^{-4}) value remainder; or
- a direct bound on R^3(Q-I)f(0,R).

Then extract Q exactly and test each coefficient c_1,c_2,c_3 against ker(Q-I). If the candidate supplies only a leading R^{-1} bound, the monodromy contribution is not controlled. Do not replace an exact symmetry action by a floating-point angle test.

## Scope

This is a necessary asymptotic compatibility condition for the exact twisted one-period identity. It does not establish the required tail expansion for any candidate, control the nonlinear/pressure/viscous terms, construct a DSS profile, or prove blow-up.
