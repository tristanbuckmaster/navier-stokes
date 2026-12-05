# Vorticity–principal-strain alignment defect identity

**Date:** 2026-12-05  
**Status:** exact spectral decomposition and conditional profile refinement.  
**Scope:** smooth unforced periodic self-similar profile class satisfying the averaged vorticity-enstrophy identity. This is a diagnostic refinement, not a blow-up theorem.

## 1. Base identity

Let (S=operatorname{sym}
abla W), (Omega=
abla	imes W), and let (lambda_1=lambda_{max}(S)). Assume
[
overline{int Omegacdot SOmega,dy}
=
u A+rac14B,qquad
A=overline{|
ablaOmega|_2^2},quad
B=overline{|Omega|_2^2}>0.
]
Since (S) is symmetric, define the pointwise alignment defect
[
d(y,s)=lambda_1|Omega|^2-Omegacdot SOmegage0,
qquad
D=overline{int d(y,s),dy}ge0.
]
No eigenvector choice is needed to define (d), so this definition remains valid at eigenvalue crossings.

## 2. Exact improved weighted mean

By definition of (D),
[
overline{intlambda_1|Omega|^2,dy}
=overline{intOmegacdot SOmega,dy}+D
=
u A+rac14B+D.
]
Under the enstrophy probability measure (dmu=|Omega|^2,dy,ds/B), this is
[
oxed{quad
mathbb E_mulambda_1
=rac14+
urac AB+rac DB.
quad}
]
Thus any failure of vorticity to align with the most stretching eigendirection forces a strictly larger enstrophy-weighted mean principal strain than the baseline estimate.

## 3. Spectral-gap interpretation

At a point where the eigenvalues are ordered (lambda_1gelambda_2gelambda_3), write (Omega=sum_iOmega_i e_i) in an orthonormal eigenbasis. Then
[
d=(lambda_1-lambda_2)|Omega_2|^2
+(lambda_1-lambda_3)|Omega_3|^2.
]
If the top eigenvalue is simple, let (P_1) denote projection onto its eigendirection and (g=lambda_1-lambda_2>0). Then
[
dge g,|(I-P_1)Omega|^2.
]
At a repeated top eigenvalue the gap is zero; the invariant defect (d) remains well-defined and nonnegative. This avoids falsely imposing a globally smooth eigenvector field.

## 4. Improved superlevel fraction

If (lambda_1le M) almost everywhere and (c<kappa_D), where
[
kappa_D=rac14+
urac AB+rac DB,
]
the sharp first-moment argument gives
[
oxed{quad
mu(lambda_1>c)ge
rac{kappa_D-c}{M-c}
=rac{
u A+(rac14-c)B+D}{(M-c)B}.
quad}
]
At (c=1/4),
[
mu(lambda_1>1/4)gerac{
u A+D}{(M-1/4)B}.
]
The alignment defect therefore adds directly to the required superlevel enstrophy mass. If the right side exceeds one, the proposed global cap (M) is incompatible with the assumed profile identity.

## 5. Equality and research value

(D=0) precisely when (Omega) lies in the top eigenspace of (S) almost everywhere where (Omega
e0). A candidate with measurable nonzero misalignment has (D>0), strengthening the strain-tail constraint without changing the underlying vorticity identity.

This yields a practical profile-audit diagnostic:
1. rigorously enclose the top eigenvalue (lambda_1);
2. rigorously enclose the scalar defect (lambda_1|Omega|^2-Omegacdot SOmega);
3. integrate it with validated spatial tails to obtain a lower enclosure for (D);
4. combine (A,B,D,M) to reject an incompatible candidate or certify a stronger superlevel-enstrophy fraction.

The scalar defect is preferable to numerically differentiating eigenvectors. A certificate must bound the eigenvalue and quadratic form with outward-rounded arithmetic and include regions where eigenvalues cross.

## 6. Limitations

- The averaged profile identity and its decay/integration-by-parts assumptions are hypotheses.
- (D) is a nonnegative profile diagnostic, not a known universal positive constant.
- A finite-grid estimate of (D) or (M) is not a rigorous global enclosure.
- The result does not construct a profile, establish matching to smooth finite-energy initial data, or prove finite-time blow-up.
