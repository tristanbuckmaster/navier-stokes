# NS-105: sharp obstruction to an L2 inverse without a Floquet spectral gap

Date: 2026-12-07  
Evidence level: R1 (explicit Hilbert-space counterexample; finite truncation regression R2)

## Theorem (no unqualified L2 inverse)

Let X=ell^2(N), P=2 pi, a>0, and let U be the diagonal unitary
\[
Ue_j=e^{2\pi i 2^{-j}}e_j,\qquad j\geq1.
\]
On the twisted section space Q(s+P)=UQ(s), define the forcing
\[
H(s)=\sum_{j\geq1}2^{-j}e^{i2^{-j}s}e_j.
\]
Then H belongs to L2((0,P);X), but the unique coefficientwise solution of
\[
Q''-aQ'=-H
\]
does not belong to L2((0,P);X). In contrast, its first and second log-time derivatives belong to L2((0,P);X).

### Proof

The j-th twisted Fourier mode has frequency lambda_j=2^{-j}. The scalar multiplier equation gives
\[
(\lambda_j^2+i a\lambda_j)q_j=h_j,
\quad h_j=\lambda_j,
\]
up to an irrelevant unit complex phase. Consequently
\[
|q_j|^2=\frac{1}{\lambda_j^2+a^2}.
\]
Since lambda_j tends to zero, |q_j|^2 tends to a^{-2}; hence sum_j |q_j|^2 diverges and Q is not X-valued L2 over one period.

On the other hand,
\[
|\lambda_j q_j|^2=\frac{\lambda_j^2}{\lambda_j^2+a^2},
\qquad
|\lambda_j^2 q_j|^2=\frac{\lambda_j^4}{\lambda_j^2+a^2}.
\]
Both series converge because lambda_j=2^{-j}. Thus Q' and Q'' are L2 sections although Q itself is not. This proves that an estimate for derivatives cannot silently be promoted to existence of an L2 solution.

For a=1, the exact finite truncations satisfy
\[
\|H_N\|_2^2/P=\sum_{j=1}^N4^{-j}<1/3,
\quad
\|Q_N\|_2^2/P=\sum_{j=1}^N(1+4^{-j})^{-1}\geq N/2,
\]
and
\[
\|Q_N'\|_2^2/P=\sum_{j=1}^N\frac{4^{-j}}{1+4^{-j}}<1/3.
\]
Therefore the inverse norms grow at least like sqrt(N), while forcing and derivative norms remain uniformly bounded.

## Consequence for the DSS Floquet receiver

A uniform spectral multiplier estimate for |D_s|^theta Q, 1<=theta<=2, is valid on the derivative range, but it does not supply an L2 primitive Q when nonzero Floquet spectrum accumulates at phase zero. The weighted inverse-integrability condition
\[
\int\sum_{n:\lambda_n\ne0}
\frac{\|\widehat H_n\|^2}{\lambda_n^2(\lambda_n^2+a^2)}\,d\mu<\infty
\]
is a genuine existence condition, not a technical convenience.

For a Navier–Stokes DSS application, the nonlinear pressure/transport source must be shown to satisfy this condition (or the receiver must be reformulated in a homogeneous derivative space with its gauge and reconstruction handled separately). No candidate profile, nonlinear source estimate, or blow-up solution is established here.

## Validation and limits

The accompanying exact-rational checker verifies the finite truncation identities and uniform bounds. It does not replace the infinite-series proof above. The construction is an abstract unitary-Floquet counterexample, not a Navier–Stokes solution.
