# Borderline logarithmic gain for the DSS annular residual pairing

Date: 2026-12-06
Status: exact conditional lemma; no candidate certificate or profile is verified.
Parent: MASTER_PROMPT.md; sharpens DSS_ANNULAR_RESIDUAL_DECAY_THRESHOLD_20261206_GPT62.md.

## Statement

Let A_R=R A_1 be a fixed-shape annulus in R^3, with A_1 bounded away
from the origin. Let Psi_R(y)=R^{-2} Psi_1(y/R), where
Psi_1 is divergence-free and belongs to H^1_0(A_1)^3. Write
R(s)=R_0 exp((s-s_0)/2), with R_0 sufficiently large. Suppose

  |F(s,y)| <= C (1+|y|)^(-beta) [log(e+|y|)]^(-gamma)

uniformly on A_{R(s)}, for beta>1 and gamma>=0. Then constants
K_1,K_2 depending only on A_1 and Psi_1 satisfy

  ||F(s)||_{L2(A_R)}
      <= K_1 C R^(3/2-beta) [log R]^(-gamma),
  |<F(s),Psi_R>|
      <= K_2 C R^(1-beta) [log R]^(-gamma).

Consequently,

  integral_{s_0}^infinity |<F,Psi_R>| ds
  <= 2 K_2 C R_0^(1-beta)
       integral_0^infinity exp(-(beta-1)t/2)
          [log R_0+t/2]^(-gamma) dt
  <= (4 K_2 C/(beta-1)) R_0^(1-beta) [log R_0]^(-gamma).

If the signal has lower bound c_* R_0^(-1/2), the relative residual
is at most

  (4 K_2 C/((beta-1)c_*))
       R_0^(3/2-beta) [log R_0]^(-gamma).

Thus:
- beta>3/2 works even with gamma=0;
- beta=3/2 also gives asymptotically negligible relative residual
  for every gamma>0, with rate O((log R_0)^(-gamma));
- beta=3/2, gamma=0 is only bounded at signal scale by this estimate;
- 1<beta<3/2 still grows polynomially (the logarithm cannot repair it).

This is a genuine endpoint refinement: a logarithmic gain in the
borderline spatial residual is enough to make its integrated pairing
small relative to an R_0^(-1/2) signal.

## Proof

On A_R, put y=Rz. Since A_1 is bounded and separated from zero,
the logarithm is comparable uniformly to log R for large R. Scaling
gives the L2 bound. Also ||Psi_R||_2=R^(-1/2)||Psi_1||_2, so
Cauchy--Schwarz gives the pairing estimate.

Set t=s-s_0. Since R=R_0 exp(t/2),

  R^(1-beta) = R_0^(1-beta) exp(-(beta-1)t/2),

and log R=log R_0+t/2. Integrating and using
(log R_0+t/2)^(-gamma) <= (log R_0)^(-gamma) proves the bound.
Dividing by c_*R_0^(-1/2) gives the relative estimate.

For a pure pressure gradient, the pairing is exactly zero only when
the test field is solenoidal with zero trace and the pressure has the
regularity needed for integration by parts. This lemma estimates the
non-gradient residual; it does not license absorbing pressure into F
without first making that decomposition.

## Application gate for the unforced DSS candidate

To use the endpoint case beta=3/2, gamma>0, the certificate audit must
prove a pointwise or suitable norm envelope with the same logarithmic
gain uniformly in similarity phase, angular variable, cell parameters,
and annular joins. An averaged L2 estimate alone does not imply this
envelope. The signal lower bound must also be certified on the same
annuli, and the moving-test pairing must be justified at the actual
error-equation regularity.

This lemma does not establish a profile, certificate, or blow-up. It
only sharpens the residual-decay threshold conditional on the stated
uniform envelope and signal lower bound.
