# Discrete-rotation Floquet averaging for the DSS degree-one momentum defect

**Date:** 2026-12-07  
**Status:** exact representation-theoretic lemma; conditional on the stated equivariance of the profile/source.  
**Parent:** NS-36 degree-one pressure resonance and period-averaged momentum-source identity.

## 1. Why ordinary period averaging is insufficient

For an ordinary periodic profile, the degree-one poloidal coefficient and its source are periodic in similarity time. A discretely self-similar profile may instead recur only after a spatial orthogonal action. In that case a fixed laboratory-frame vector coefficient need not be periodic, even though its magnitude and its co-rotating representation are recurrent.

Let (Q\in SO(3)) be the orthogonal action and let (c_n\in\mathbb R^3) be the degree-one vector coefficient (or the corresponding full-ball momentum-defect vector) at the (n)-th similarity period. Equivariance gives
\[
c_{n+1}=Q c_n,\qquad c_n=Q^n c_0.
\]
The exact statement applies to any vector-valued degree-one coefficient transforming in the standard representation; it does not require the rest of the profile to be axisymmetric.

## 2. Co-rotating and laboratory averages

The co-rotating coefficient is
\[
\widetilde c_n:=Q^{-n}c_n=c_0.
\]
Thus the co-rotating period average retains the complete vector coefficient.

The laboratory Cesàro average is instead
\[
\frac1N\sum_{n=0}^{N-1}c_n
=\left(\frac1N\sum_{n=0}^{N-1}Q^n\right)c_0.
\]
For an orthogonal matrix, the Cesàro limit exists and equals the orthogonal projection onto the fixed subspace
\[
\mathrm{Fix}(Q)=\ker(I-Q).
\]
Indeed, decompose \(\mathbb R^3=\mathrm{Fix}(Q)\oplus\mathrm{Fix}(Q)^\perp\). On the fixed subspace the average is the identity. On the orthogonal complement, (I-Q) is invertible and
\[
\frac1N\sum_{n=0}^{N-1}Q^n
=\frac1N(I-Q^N)(I-Q)^{-1}\longrightarrow0.
\]
For a proper 3D rotation, the fixed subspace is its rotation axis (unless (Q=I)); the laboratory average therefore discards the transverse component.

## 3. Consequence for the momentum trace gate

Suppose the degree-one full-ball defect satisfies the one-period equivariance
\[
M_{R,n}=Q^n M_{R,0}.
\]
Then
\[
|M_{R,n}|=|M_{R,0}|
\]
for every period. A nonzero transverse defect can have zero laboratory Cesàro mean while remaining nonzero at every period. Therefore a vanishing laboratory average is not a valid substitute for vanishing of the co-rotating defect or a pointwise-in-phase tail estimate.

For the source identity in the parent note, the scalar radial coefficient must be promoted to its degree-one vector coefficient. Period averaging is performed after pulling each period back by (Q^{-n}). Any pressure gauge/harmonic degree-one contribution must undergo the same transformation.

## 4. Falsifiable alternatives

For a candidate certificate/profile, extract the actual one-period action (Q) and the degree-one source coefficient (c_0). Then:

1. Verify the recurrence (c_{n+1}=Qc_n) from the stated profile symmetry, including the convention for whether the action is (Q) or (Q^{-1}).
2. Compute the fixed-axis projection (P_Qc_0) and transverse component ((I-P_Q)c_0).
3. Check the co-rotating nonlinear-plus-pressure coefficient, not merely its laboratory average.
4. Require the full co-rotating momentum defect to vanish under the proposed tail hypotheses. A nonzero transverse component is a counterexample to an argument based only on laboratory Cesàro cancellation.

## 5. Scope and limitations

- This is finite-dimensional Floquet/representation theory applied to the degree-one mode. It is not a Navier–Stokes profile construction.
- The recurrence must be derived from the exact DSS symmetry of the candidate; approximate recurrence requires a summable defect estimate before the same conclusion can be used asymptotically.
- The one-period action must be orthogonal. A more general representation requires a separate spectral/Cesàro analysis.
- This lemma does not establish that the Alpöge–Buckmaster candidate has a nonzero transverse coefficient, nor does it verify its certificate.
- It does not replace the exact radial-mode pressure/nonlinear identity; it corrects the averaging procedure when a spatial rotation is present.

## 6. Conclusion

For rotational DSS, ordinary laboratory period averaging sees only the component fixed by the rotation. The co-rotating average sees the entire degree-one mode. Any tail-rigidity or momentum-defect argument must use the latter, or separately prove that the discarded transverse component vanishes.
