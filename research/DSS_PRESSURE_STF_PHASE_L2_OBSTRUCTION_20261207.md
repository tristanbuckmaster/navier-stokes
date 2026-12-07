# Phasewise L2 obstruction for periodic or twisted-DSS pressure-core moments

**Date:** 2026-12-07
**Classification: exact phase-angular identity conditional on the core-multipole expansion; not a profile construction or blow-up theorem.

## Theorem

Let (S:[0,P]	ooperatorname{Sym}_0(3)) be measurable and square-integrable, where (operatorname{Sym}_0(3)) denotes symmetric trace-free matrices. Define
[
p_S(s,r,omega)=rac{3}{4pi r^3}omega^TS(s)omega.
]
Then
[
oxed{int_0^P!int_{mathbb S^2}|p_S(s,r,omega)|^2,domega,ds
=rac{3}{10pi r^6}int_0^P|S(s)|_F^2,ds.}
]
Consequently, the phase-angular (L^2) pressure multipole vanishes if and only if (S(s)=0) for almost every phase. In particular, the phase average (int_0^P S(s),ds=0) is not sufficient.

## Proof

Apply the fourth spherical moment identity at each phase:
[
int_{mathbb S^2}(omega^TS(s)omega)^2,domega
=rac{8pi}{15}|S(s)|_F^2,
]
which holds because (S(s)) is symmetric and trace-free. Multiply by (9/(16pi^2r^6)) and integrate in (s). Tonelli's theorem applies to the nonnegative integrand. The iff statement follows from nonnegativity of (|S(s)|_F^2).

## No cancellation by phase averaging

Take any nonzero (S_0inoperatorname{Sym}_0(3)) and set (S(s)=S_0) on the first half-period and (S(s)=-S_0) on the second half-period. Then
[
int_0^P S(s),ds=0,qquad
int_0^P|S(s)|_F^2,ds=P|S_0|_F^2>0.
]
Thus a signed period average can erase the moment while the actual pressure multipole remains nonzero on almost every phase.

For twisted DSS, if (S(s+P)=Q S(s)Q^T) with (Qin O(3)), then (|S(s+P)|_F=|S(s)|_F). The same phasewise criterion is invariant under the orthogonal monodromy. The angular variable is transformed by the same isometry, which preserves sphere measure.

## Consequence for certificate design

A certificate must control the five independent entries of (S(s)=M^circ(s)) phasewise, or enclose the nonnegative period integral (int_0^P|M^circ(s)|_F^2ds). A zero phase average is not a substitute. This criterion applies only after the differentiated tail and canonical pressure hypotheses needed for the companion core-moment expansion have been proved for the candidate profile.
