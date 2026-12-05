# DSS zero-slice rigidity from the profile energy identity

**Date:** 2026-12-05  
**Status:** conditional PDE lemma; exact coefficient derivation. Not a profile construction or a Navier–Stokes blow-up theorem.

## 1. Purpose

The companion audit `PROFILE_GRADIENT_NONVANISHING_AUDIT.md` correctly observes that continuity, periodicity, and nontriviality do not imply
[
\inf_s \|\nabla W(s)\|_{L^2}>0.
]
A periodic scalar function can vanish at isolated phases. This note identifies a PDE uniqueness route that can close that logical gap under explicit hypotheses.

## 2. Similarity profile equation

In three dimensions, with (\tau=T-t), (s=-\log\tau), (y=x/\sqrt\tau), (u(t,x)=\tau^{-1/2}W(s,y)), and (p(t,x)=\tau^{-1}q(s,y)), the unforced profile equation is
[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
]

## 3. Energy identity

Assume on a forward similarity-time interval that (W) is sufficiently regular to justify the (L^2(\mathbb R^3)) pairing, that (W\in L^2\cap H^1), that the drift pairing and cutoff limits are legitimate, and that the pressure term is orthogonal to divergence-free (W). A sufficient framework can be imposed using smooth spatial cutoffs and decay/weighted-integrability hypotheses; these must be checked for any proposed profile and are not automatic from (H^1) alone.

Pair the equation with (W).

- Time derivative: (\langle\partial_sW,W\rangle=\tfrac12\frac{d}{ds}\|W\|_2^2).
- Viscosity: (\langle-\nu\Delta W,W\rangle=\nu\|\nabla W\|_2^2).
- Transport: (\int(W\cdot\nabla)W\cdot W=0), by incompressibility and the justified boundary limit.
- Pressure: (\int\nabla q\cdot W=0), by incompressibility and the justified boundary limit.
- Similarity drift in dimension (d):
  [
  \int (y\cdot\nabla W)\cdot W
  =\tfrac12\int y\cdot\nabla |W|^2
  =-\tfrac d2\|W\|_2^2.
  ]
  Multiplication by (1/2) contributes (-d/4\|W\|_2^2). The zeroth-order term contributes (+1/2\|W\|_2^2).

Thus in dimension (d),
[
\frac12\frac{d}{ds}\|W\|_2^2
+\nu\|\nabla W\|_2^2
+\frac{2-d}{4}\|W\|_2^2=0.
]
For (d=3),
[
\frac{d}{ds}\|W\|_2^2
+2\nu\|\nabla W\|_2^2
-\frac12\|W\|_2^2=0,
\]
and hence
[
\frac{d}{ds}\|W\|_2^2\leq\frac12\|W\|_2^2.
]

If (W(s_0)=0) in (L^2), Gronwall implies (W(s)=0) for every (s\geq s_0) in the interval of validity.

## 4. From zero gradient to zero profile

If (\nabla W(s_0)=0) distributionally on connected (\mathbb R^3), then (W(s_0,·)) is spatially constant. An (L^2(\mathbb R^3)) constant must be zero. Equivalently, a decay or normalization condition excluding constant velocities gives (W(s_0)=0).

This implication is domain-sensitive: on a torus, a nonzero spatial constant is in (L^2), so a zero-mean or fixed-gauge condition is required.

## 5. Periodic and rotationally recurrent profiles

Suppose (W) is an exact (S)-periodic profile in (s), and the above uniqueness estimate holds on every forward period. If (\nabla W(s_0)=0), then (W(s_0)=0), forward uniqueness gives (W=0) for (s\geq s_0), and periodicity propagates this identity to every phase. Therefore every nonzero profile in this class has
[
\|\nabla W(s)\|_2>0\quad\text{for every }s.
]
If additionally (s\mapsto\nabla W(s)) is continuous into (L^2), compactness of one period yields
[
\inf_{s\in\mathbb R}\|\nabla W(s)\|_2>0.
]

The same argument applies to recurrence modulo a fixed proper rotation (R\in SO(3)), provided the recurrence convention is (W(s+S,y)=R W(s,R^{-1}y)), the equation and function class are rotation invariant, and the norm is rotation invariant. A zero phase remains zero under the recurrence map.

## 6. Consequence for a tracking argument

If a separate theorem supplies
[
\|\nabla(U-W)(s)\|_2\leq C e^{-\kappa s},\qquad\kappa>0,
]
and the hypotheses above establish (c_W=\inf_s\|\nabla W(s)\|_2>0), then
[
\|\nabla_xu(t)\|_2
=\tau^{-1/4}\|\nabla_yU(s)\|_2
\geq\tau^{-1/4}(c_W-Ce^{-\kappa s})
\geq\tfrac12c_W\tau^{-1/4}
]
for all sufficiently large (s). This closes only the nonvanishing sub-obligation in that conditional tracking route. It does not establish existence of (W), the tracking theorem, admissible initial data, or blow-up.

## 7. Open verification obligations

1. Specify a function space in which all integrations by parts, pressure orthogonality, and cutoff limits are rigorous.
2. Check that the profile equation is genuinely the autonomous unforced equation in that space.
3. Establish existence and recurrence/periodicity of the candidate profile independently.
4. For torus or localized-domain formulations, exclude the constant-velocity gauge and include boundary/cutoff terms.
5. Verify that the physical solution reconstructed from (W) satisfies the required smoothness and finite-energy initial-data conditions.

**Conclusion:** Under explicit energy-class, decay, gauge, and recurrence hypotheses, a zero-gradient phase forces the entire periodic profile to vanish. This supplies a rigorous candidate route from nontriviality to a positive uniform gradient minimum, without incorrectly attributing that conclusion to periodicity alone.
