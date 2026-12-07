# NS-10-S14 — Time-dependent logarithmic-norm persistence budget

- Date: 2026-12-06
- Parent: NS-10-S13 frozen-source graph persistence
- Evidence: R1 — abstract evolution-family estimate
- Scope: non-autonomous growth-rate generalization; no Navier–Stokes trajectory estimate or blow-up theorem

## Theorem

Let \(U(t,s)\) be a strongly continuous evolution family on a Hilbert space, with generator \(L(s)\), and suppose
\[
\|U(t,s)\|\le \exp\!\left(\int_s^t \gamma(r)\,dr\right)
\]
for an integrable real-valued logarithmic-norm bound \(\gamma\). Assume the common-domain backward identity for every frozen \(K(\tau)\), and
\[
\|L(s)K(\tau)\|\le M_0,\qquad
\|K'(\tau)\|\le N
\]
for almost every admissible pair \(0\le\tau\le s\le t\).

For \(C(t)=\int_0^tU(t,\tau)K(\tau)\,d\tau\), define
\[
\Psi_\gamma(t)=
\int_0^t s\exp\!\left(\int_s^t\gamma(r)\,dr\right)ds.
\]
Then
\[
\boxed{\|C(t)-tK(0)\|\le M_0\Psi_\gamma(t)+Nt^2/2.}
\]

If the right-hand side is at most \(t\|K(0)\|/2\), then \(\|C(t)\|\ge t\|K(0)\|/2\).

## Proof

Use the same decomposition as S13. The source-variation term is bounded by \(Nt^2/2\). The frozen-source identity gives
\[
\|U(t,\tau)K(\tau)-K(\tau)\|
\le M_0\int_\tau^t
\exp\!\left(\int_s^t\gamma(r)\,dr\right)ds.
\]
Tonelli's theorem gives
\[
M_0\int_0^t\int_\tau^t
\exp\!\left(\int_s^t\gamma(r)\,dr\right)ds\,d\tau
=M_0\Psi_\gamma(t).
\]
The reverse triangle inequality proves the persistence conclusion.

## Checks and use

- If \(\gamma(r)=\omega\) is constant, then \(\Psi_\gamma(t)=\Phi_\omega(t)\) from S13.
- If \(\gamma\le0\), then \(\Psi_\gamma(t)\le t^2/2\); contractivity recovers the S13 contractive budget.
- If \(\gamma\) is positive on short intervals, the integral records exactly where transient amplification worsens the persistence budget. Replacing it by a global worst-case constant can be unnecessarily pessimistic.
- For an NS-10 application, \(\gamma\) must be derived from a valid logarithmic-norm or energy estimate for the actual non-autonomous drift generator. It cannot be selected from observed numerical growth alone.

This is a conditional evolution-family estimate. It does not establish the generator bound, frozen-source regularity, or persistence budget for any Navier–Stokes trajectory.
