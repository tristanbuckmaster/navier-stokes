# Orientation-reversing DSS monodromy: anti-Floquet one-period identity

**Task:** NS-103 (correction to the merged first version)
**Base:** `556a739fa643e8718b6c6e21dcc1522cb39788ce`
**Related:** NS-78 (proper-rotation co-rotating average), NS-40 (orthogonal relative-DSS covariance)
**Evidence:** R1 conditional coefficient identity; R2 exact-rational algebraic regression
**Scope:** no profile, certificate, or blow-up solution is constructed.

## 1. Correction to the first version

For an orientation-reversing monodromy, the co-rotating coefficients are anti-periodic over (P). Their ordinary average over (2P) is therefore exactly zero. The (2P)-averaged equation is (0=0) and supplies no source closure. The useful identity is the one-period anti-Floquet average, which retains the nonzero endpoint defect.

This note supersedes the earlier claim that the ordinary doubled-period average retained a nontrivial generator identity.

## 2. Factorization and anti-periodicity

Assume
[
Qin O(3),qquad det Q=-1.
]
In three dimensions set (R=-Q). Then (Rin SO(3)). Choose a real skew-symmetric (A) such that
[
e^{PA}=R.
]
For any degree-one coefficient (c) with (c(s+P,r)=Qc(s,r)), define
[
widetilde c(s,r)=e^{-sA}c(s,r).
]
It follows that
[
widetilde c(s+P,r)
=e^{-sA}R^{-1}Q c(s,r)
=-widetilde c(s,r).
]
Thus the co-rotating coefficient is anti-periodic, not (P)-periodic. In particular,
[
int_0^{2P}widetilde c(s,r),ds=0.
]
The same applies to the degree-one nonlinear and pressure-gradient coefficients, provided they have the same polar-vector covariance.

## 3. Correct one-period identity

Assume the projected degree-one equation is
[
partial_s f-
u L_1f+n+	frac12(rf)_r+partial_rq_1=0,
qquad L_1=partial_r^2+
rac4rpartial_r.
]
Set (widetilde f=e^{-sA}f), (widetilde n=e^{-sA}n), and (widetilde q_1=e^{-sA}q_1). The transformed equation is
[
partial_swidetilde f+Awidetilde f-
u L_1widetilde f
+widetilde n+	frac12(rwidetilde f)_r+partial_rwidetilde q_1=0.
]
Define the *one-period anti-Floquet averages*
[
overline h_P(r)=
rac1Pint_0^Pwidetilde h(s,r),ds.
]
They are not ordinary (2P)-period averages. Since (widetilde f(P,r)=-widetilde f(0,r)),
[

rac1Pint_0^Ppartial_swidetilde f,ds
=-
rac{2}{P}widetilde f(0,r).
]
Consequently
[
-
rac2Pwidetilde f(0)+Aoverline f_P-
u L_1overline f_P
+overline n_P+
rac12(roverline f_P)_r
+partial_roverline q_{1,P}=0,
]
and hence
[
oxed{
(roverline f_P)'=
2
u L_1overline f_P
-2ig(overline n_P+partial_roverline q_{1,P}ig)
-2Aoverline f_P
+
rac4Pwidetilde f(0,r).
}
	ag{1}
]
The last term is essential. Dropping it would incorrectly replace anti-periodicity by periodicity.

Equivalently, the anti-periodic sector can be selected from a (2P)-periodic representation using the sign weight (+1) on ([0,P)) and (-1) on ([P,2P)). The unweighted (2P) mean must not be used for this sector.

## 4. Covariance obligations

For the full relative-DSS law
[
W(s+P,y)=QW(s,Q^Ty),
]
the degree-one polar-vector coefficient of (W) transforms by (Q). The convective field (N=(Wcdot
abla)W) has the same polar-vector covariance because (Q) is constant orthogonal. A scalar pressure transforms by pullback (up to its spatially constant gauge), so its gradient and degree-one pressure-gradient coefficient also transform by (Q).

These covariance statements must be checked in the same projection and pressure gauge as the source equation. Vorticity is an axial pseudovector: under improper (Q) its covariance includes (det Q). It must not be substituted for a polar velocity/source coefficient without that determinant factor.

This argument transforms only the projected coefficient vectors. It does not claim that a full spatially co-rotating field transform has no angular-transport terms.

## 5. Interpretation and limitations

- The proper-rotation case (Qin SO(3)) is covered by NS-78 and its one-period co-rotating average.
- For (det Q=-1), (R=-Qin SO(3)) yields anti-periodicity and the corrected one-period formula (1).
- The unweighted (2P) mean of every anti-periodic transformed coefficient is zero. The one-period average is nonzero in general and carries the endpoint term.
- No source cancellation, tail estimate, or profile existence follows from the identity alone.
- The actual candidate (Q), pressure gauge, smoothness, tail hypotheses, certificate and finite-energy reconstruction remain unverified.

## 6. Next checks

1. Extract the exact (Q) from the candidate theorem/certificate and check (det Q).
2. If (det Q=-1), compute (R=-Q) and a real skew logarithm (A).
3. Verify the polar-vector covariance of velocity, nonlinear and pressure-gradient coefficients; separately track the determinant sign for any vorticity variable.
4. Evaluate the one-period averages and the endpoint term on the same candidate data. Do not use the zero (2P) mean to claim source cancellation.
