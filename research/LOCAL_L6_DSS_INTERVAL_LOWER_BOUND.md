# Interval-wise DSS concentration and critical Serrin divergence

**Status:** conditional corollary under the DSS orbit and transfer hypotheses; the strong-continuity input is already included in the formal `IsOrbit` structure. The discrete-time lower bound does not need this continuity. This note is not a certificate replay or a new Lean theorem.

## Continuity supplied by the orbit definition

No additional continuity hypothesis is needed when `w` satisfies `MildFramework.IsOrbit`. In `lean/Breakdown/Base/Framework.lean`, the structure has the field `cont : Continuous w`. The realized field-reading map is the continuous linear map `Freq.velocity : X →L[ℝ] L6R` (`lean/Breakdown/FreqTr/Basic.lean`, definition `velocity`). Restriction from global L6 to L6(B_R) is bounded, so the composition F(s) = ||V(w(s))||_{L6(B_R)} is continuous. Thus the phase-window step below follows directly from the orbit hypothesis. The remaining transfer estimate and profile/solution hypotheses remain conditional.

## Phase-window argument

Assume `w : ℝ → X` is an `IsOrbit` with period `P` and orthogonal spatial action `ρ`. Let `V : X →L[ℝ] L6R` be the bounded field-reading map. For a physical solution `u` on `[0,1)`, assume the transfer estimate

\[
\|D_{e^{-s}}u(1-e^{-s})-w(s)\|_X\le C e^{-\kappa s}
\quad(s\ge s_*)
\]

for constants `C, κ > 0`. Continuity of the orbit and boundedness of the field-reading map give the continuous function

\[
F(s)=\|V(w(s))\|_{L^6(B_R)}
\]

Choose \(s_0\) and \(R>0\) with \(F(s_0)=N>0\). Shrink \(\delta>0\), if necessary, so that \(\delta<P/2\) and

\[
F(s_0+\tau)\ge 3N/4
\quad\text{for every }|\tau|\le\delta.
\]

The DSS relation with an orthogonal rotation preserves the centered ball, hence

\[
F(s_0+nP+\tau)=F(s_0+\tau)
\]

for every integer \(n\) and \(|\tau|\le\delta\).

## Uniform lower bound on logarithmic time bands

Let \(s_n=s_0+nP\), \(\mu=e^{-s}\), and \(t=1-e^{-s}\). On the band

\[
s\in[s_n-\delta,s_n+\delta],
\]

the transfer error is bounded by \(\|V\|C e^{-\kappa(s_n-\delta)}\), which tends to zero uniformly in the band. For all sufficiently large \(n\), it is at most \(N/4\). Thus

\[
\|V(D_\mu u(t))\|_{L^6(B_R)}\ge N/2.
\]

Using the exact dilation identity gives, throughout each sufficiently late band,

\[
\|u(t)\|_{L^6(B_{R\sqrt{1-t}})}
\ge (N/2)(1-t)^{-1/4}.
\]

The finite-volume inequality then gives

\[
\|u(t)\|_{L^\infty(B_{R\sqrt{1-t}})}
\ge \frac{N}{2|B_R|^{1/6}}(1-t)^{-1/2}.
\]

These are interval-wise bounds, not merely bounds at one selected time per period.

## Critical time-integral consequences

The corresponding physical-time bands are

\[
J_n=\left[
1-e^{-(s_n-\delta)},1-e^{-(s_n+\delta)}
\right].
\]

They are disjoint because \(2\delta<P\), and they accumulate at \(t=1\). Since \(dt=e^{-s}ds=(1-t)ds\),

\[
\int_{J_n}(1-t)^{-1}\,dt=2\delta.
\]

Consequently, for all sufficiently large \(n\),

\[
\int_{J_n}
\|u(t)\|_{L^6(B_{R\sqrt{1-t}})}^4\,dt
\ge 2\delta(N/2)^4,
\]

and

\[
\int_{J_n}\|u(t)\|_{L^\infty}^2\,dt
\ge
2\delta\left(\frac{N}{2|B_R|^{1/6}}\right)^2.
\]

Summing over disjoint bands yields

\[
\int^{1}\|u(t)\|_{L^6(\mathbb R^3)}^4\,dt=\infty,
\qquad
\int^{1}\|u(t)\|_{L^\infty}^2\,dt=\infty,
\]

whenever the global norms are defined; if a global norm is already infinite, the corresponding conclusion is immediate. Both \((p,q)=(6,4)\) and \((\infty,2)\) are scaling-critical because \(2/q+3/p=1\). The finite-exponent pair \((6,4)\) is a classical Serrin pair. Record \((\infty,2)\) only as a scaling-critical endpoint quantity here; no endpoint regularity criterion is asserted.

## Relationship to existing research

The repository already records periodic critical-norm divergence by integrating over similarity time. This result adds an interval-wise physical-space lower bound on a shrinking ball and an explicit Type-I-scaled local \(L^\infty\) lower bound. It makes the recurring concentration phases visible in physical time.

## Formalization gate

1. **Checked in source:** `MildFramework.IsOrbit.cont` in `lean/Breakdown/Base/Framework.lean` is `Continuous w`, i.e. norm-topology (strong) continuity in X. `Freq.velocity : X →L[ℝ] L6R` in `lean/Breakdown/FreqTr/Basic.lean` is a bounded linear field-reading map. Thus the orbit-continuity premise is not an additional hypothesis.
2. Formalize the restriction map from global L6 to L6(B_R) and the composition estimate for F(s); this is a bounded restriction, not a new PDE estimate.
3. Formalize the uniform transfer-error estimate on each compact phase window.
4. Prove the disjoint-band integral lower bounds by the change of variables \(t=1-e^{-s}\).
5. Compare the resulting critical Serrin divergence with the existing periodic mixed-norm argument to avoid duplicate claims.

**Conclusion:** strong orbit continuity upgrades the discrete geometric-time concentration bound to a lower bound on recurring logarithmic-time intervals. This still depends on the profile and transfer hypotheses and does not independently validate the numerical certificate.
