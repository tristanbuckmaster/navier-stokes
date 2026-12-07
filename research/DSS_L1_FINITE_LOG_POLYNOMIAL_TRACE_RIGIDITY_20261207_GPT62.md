# DSS degree-one finite log-polynomial tail rigidity

Date: 2026-12-07
Status: exact conditional asymptotic identity; not a profile construction.

Assume the projected degree-one radial coefficient has the finite log-polyhomogeneous expansion
[
f(r)=A r^{-1}+r^{-3}P(log r),
]
where P is a real polynomial. Under the degree-one source and momentum-trace identities
[
S=
u(partial_r^2+4r^{-1}partial_r)f-	frac12(rf)',
qquad
M_R=-	frac{2pi}{3}R^3(Rf(R))',
]
the exact formulas are
[
S(r)=-2
u A r^{-3}
+
u r^{-5}(P''-3P')
+r^{-3}(P-	frac12P')(log r),
]
and
[
M_R=	frac{4pi}{3}P(log R)-	frac{2pi}{3}P'(log R).
]

Here P' and P'' denote derivatives of the polynomial argument.

## Consequence

If P is nonzero of degree d, then 4P-2P' is also a nonzero polynomial of degree d: its leading coefficient is four times that of P. Hence M_R is a nonzero polynomial in log R and cannot tend to zero as R tends to infinity.

Therefore, within this finite log-polynomial ansatz, decay of the full-ball degree-one momentum-trace defect forces P=0. This is stronger than checking only a single r^-3 log r coefficient: no finite polynomial in log r at the r^-3 level can evade the trace obstruction.

The viscous contribution is one radial order faster, r^-5, and cannot cancel the leading r^-3 polynomial source. To obtain a source better than r^-3 or a decaying trace with P nonzero, the actual nonlinear-plus-pressure mode must supply a matching r^-3 contribution and a matching trace term. That cancellation must be computed from the candidate profile; it is not supplied by the linear radial operator.

## Proof

Put x=log r and D=d/dx. For any polynomial P,
[
(partial_r^2+4r^{-1}partial_r)(r^mP(x))
=r^{m-2}(D+m)(D+m+3)P.
]
At m=-3 this is r^-5(D-3)DP=r^-5(P''-3P'). Also
[
(r,r^{-3}P(log r))'=r^{-3}(P'-2P).
]
Substitution yields the source formula, and the momentum trace follows immediately. The leading-coefficient argument proves the consequence.

## Scope

This is a conditional identity for a finite log-polynomial asymptotic ansatz and the stated projected mode equations. It does not prove that an actual DSS profile admits such an expansion, does not rule out non-polyhomogeneous remainders, and does not establish that nonlinear-pressure cancellation is impossible. No blow-up theorem is claimed.
