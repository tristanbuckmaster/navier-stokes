# DSS degree-one borderline logarithmic tail obstruction

Date: 2026-12-07
Status: exact conditional asymptotic calculation; not a profile construction.

## Motivation

The power-tail calculation leaves a borderline case at correction exponent delta=2. A pure correction C r^-3 produces a nondecaying momentum-trace defect. The next natural asymptotic test is a logarithmic correction at the same radial degree. This is the first log-polyhomogeneous term at that borderline and must be checked before treating delta=2 as a harmless endpoint.

## Exact calculation

Use the projected degree-one radial source identity

\[
S(r)=\nu L_5 f(r)-\frac12(rf(r))',
\qquad L_5=\partial_r^2+4r^{-1}\partial_r,
\]

and the full-ball momentum trace

\[
M_R=-\frac{2\pi}{3}R^3(Rf(R))'.
\]

For

\[
f(r)=A r^{-1}+B r^{-3}\log r+C r^{-3},
\]

the Euler-operator identities are

\[
L_5(r^m\log r)=m(m+3)r^{m-2}\log r+(2m+3)r^{m-2},
\]

so at m=-3,

\[
L_5(r^{-3}\log r)=-3r^{-5},\qquad L_5(r^{-3})=0.
\]

Also, since the leading term satisfies \(r(A r^{-1})=A\), its radial derivative vanishes. Thus

\[
(rf)'=B r^{-3}(1-2\log r)-2C r^{-3}.
\]

In particular, there is no \(A r^{-1}\) contribution to \((rf)'\).

Consequently,

\[
\boxed{
S(r)= -2\nu A r^{-3}
+B r^{-3}(\log r-\tfrac12)
+C r^{-3}
-3\nu B r^{-5}.
}
\]

The logarithmic tail therefore forces an r^-3 log r source through similarity drift. Viscosity only contributes at r^-5 and cannot cancel this leading logarithm. Any claim that the total projected source is O(r^-3) (without a logarithmic loss) requires an equal-and-opposite logarithmic contribution from the actual nonlinear-plus-pressure mode, or B=0.

The trace is

\[
\boxed{
M_R=\frac{4\pi B}{3}\log R
-\frac{2\pi B}{3}
+\frac{4\pi C}{3}.
}
\]

Thus B != 0 produces logarithmic growth of the full-ball trace. If B=0 but C != 0, the trace remains a nonzero constant. Decay of this defect requires both B=0 and C=0, unless a separate mode contribution cancels it in the full equation.

## Interpretation and falsifiable use

This sharpens the pure-power endpoint: at delta=2, a log correction is worse than a pure r^-3 correction for the momentum trace. It also shows that the logarithmic source cannot be removed by the viscous term at this order.

For an actual DSS candidate, extract the degree-one log coefficient B, the pure coefficient C, and the nonlinear-plus-pressure mode independently. Do not infer their vanishing from a value-only O(r^-3) bound; the differentiated asymptotics and the pressure gauge must be verified.

The calculation is conditional on the projected mode identity and the stated asymptotic expansion. It does not establish that a candidate has this expansion, that nonlinear-pressure cancellation is impossible, or that any profile exists. No blow-up theorem is claimed.
