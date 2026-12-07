# Sharpness of the DSS pressure-core STF moment obstruction

**Date:** 2026-12-07
**Classification: exact angular algebra conditional on the pressure asymptotic in the companion note; not a profile or blow-up result.

## Theorem

Let (S) be a real symmetric trace-free (3	imes3) matrix and
[
Phi_S(omega)=rac{3}{4pi},omega^TSomega,
qquad omegainmathbb S^2.
]
For the double-Riesz kernel
[
K(x)=rac{3widehat xotimeswidehat x-I}{4pi|x|^3},
]
the following identities hold:
[
sup_{omegainmathbb S^2}|Phi_S(omega)|
=rac{3}{4pi}max{|lambda_{min}(S)|,|lambda_{max}(S)|},
]
and
[
|Phi_S|_{L^2(mathbb S^2)}^2
=rac{3}{10pi}|S|_F^2.
]
In particular, (Phi_Sequiv0) if and only if (S=0). Thus a nonzero trace-free core moment produces a genuinely nonzero (r^{-3}) pressure multipole; no uniform (o(r^{-3})) improvement is possible.

## Proof

The extremal Rayleigh quotient of a real symmetric matrix gives
[
sup_{|omega|=1}|omega^TSomega|
=max{|lambda_{min}|,|lambda_{max}|}.
]
For the (L^2) identity, use the spherical fourth-moment formula
[
int_{mathbb S^2}omega_iomega_jomega_komega_ell,domega
=rac{4pi}{15}
(delta_{ij}delta_{kell}+delta_{ik}delta_{jell}
+delta_{iell}delta_{jk}).
]
Contracting against (S_{ij}S_{kell}), symmetry and (operatorname{tr}S=0) leave
[
int_{mathbb S^2}(omega^TSomega)^2,domega
=rac{8pi}{15}|S|_F^2.
]
Multiplication by (9/(16pi^2)) yields (3/(10pi)). The (L^2) identity also proves the iff statement.

## Consequence for the canonical pressure expansion

If
[
q(romega)=r^{-2}Q_infty(log r,omega)
+r^{-3}rac{3}{4pi}omega^TM^circomega
+O(r^{-3-eta}),
]
with a uniform remainder, then the core multipole is removable at this order exactly when (M^circ=0). Otherwise its spherical (L^2) amplitude is exactly
[
r^{-3}sqrt{rac{3}{10pi}}|M^circ|_F.
]
For a time-dependent DSS core moment, apply the identity at each similarity phase; a period-averaged cancellation does not imply phasewise vanishing.

This gives a sharp certificate target: enclose the five independent components of (M^circ(s)) uniformly in phase. A small but nonzero enclosure gives a quantitative pressure-tail floor; an exact zero identity removes this multipole. It does not show that the actual profile has either property.

## Verification boundary

The companion exact-rational checker tests the fourth-moment contraction on a symmetric trace-free basis and checks the eigenvalue extremum on diagonal examples. It is an algebraic regression, not a numerical certificate for a DSS profile.
