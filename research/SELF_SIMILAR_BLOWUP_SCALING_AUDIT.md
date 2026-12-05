# Self-similar blow-up scaling: independent exponent audit

**Date:** 2026-12-05  
**Status:** exact scaling calculation; not a new existence theorem  
**Scope:** check the claimed (T-t)^(-1/4) growth of the spatial gradient in the three-dimensional discretely self-similar construction, and separate that calculation from the existence of the profile.

## 1. Similarity variables

Let tau=T-t>0, s=-log(tau), and y=x/sqrt(tau). Use the Navier--Stokes velocity scaling
u(t,x)=tau^(-1/2) W(s,y).
(The pressure scales as p(t,x)=tau^(-1)q(s,y).) This is the scale-invariant three-dimensional parabolic rescaling. A discretely self-similar profile is periodic in s, possibly up to a fixed spatial linear isometry.

At fixed t, differentiation in physical space gives
nabla_x u(t,x)=tau^(-1)nabla_y W(s,y).
The spatial change of variables is dx=tau^(3/2)dy. Consequently
||nabla_x u(t)||_L2^2
= integral tau^(-2)|nabla_y W(s,x/sqrt(tau))|^2 dx
= tau^(-2) tau^(3/2) ||nabla_y W(s)||_L2^2
= tau^(-1/2) ||nabla_y W(s)||_L2^2.
Taking square roots,
**||nabla u(t)||_2 = (T-t)^(-1/4) ||nabla W(-log(T-t))||_2.**

Thus the exponent -1/4 is forced by the similarity scaling in dimension three. It is not, by itself, evidence that a profile exists or that the rescaled norm has a positive lower bound.

## 2. What is needed for a two-sided rate

The exact identity gives a two-sided estimate
c(T-t)^(-1/4) <= ||nabla u(t)||_2 <= C(T-t)^(-1/4)
provided
0<c<=||nabla W(s)||_2<=C<infinity
for every relevant similarity time s.

For a profile periodic up to a fixed linear isometry, the isometry preserves the spatial L2-norm of the gradient, so this norm is periodic in s. If it is continuous and never zero on one period, compactness of the period interval supplies the positive minimum and finite maximum. The nonvanishing condition must be proved; it must not be inferred solely from a numerical plot or from the statement that W is not identically zero.

## 3. General derivative and critical-norm scaling

For a spatial derivative of order `k` and an `L^p(R^3)` norm, the same change of variables gives

    D_x^k u(t,x) = tau^(-(k+1)/2) D_y^k W(s,y),
    ||D_x^k u(t)||_p
      = tau^(-(k+1)/2 + 3/(2p)) ||D_y^k W(s)||_p.

Thus the similarity exponent is

    alpha(k,p) = -(k+1)/2 + 3/(2p).

The scale-critical Lebesgue exponent is `p=3/(k+1)`, where `alpha=0`. In particular:

| Quantity | (k,p) | Similarity exponent |
|---|---:|---:|
| Velocity `u` in `L^2` | (0,2) | `+1/4` |
| Velocity `u` in `L^3` | (0,3) | `0` |
| Vorticity `omega` in `L^2` | (1,2) | `-1/4` |
| Vorticity `omega` in `L^(3/2)` | (1,3/2) | `0` |
| Gradient `nabla u` in `L^infinity` | (1,infinity) | `-1` |

This separates a scaling prediction from a regularity criterion. For example, a periodic similarity profile with bounded nonzero `L^(3/2)` vorticity norm gives a scale-invariant vorticity norm; the `L^2` vorticity norm grows like `tau^(-1/4)`. Neither statement alone proves that such a profile exists. A proposed construction should report both scale-invariant norms and the noncritical norms used in its claimed blow-up rate.

The critical exponent formula follows by setting `alpha(k,p)=0`; it is not a regularity theorem and does not imply that boundedness of the corresponding norm is sufficient for smoothness without the appropriate endpoint hypotheses.

## 4. What this audit does not prove

This is an algebraic scaling consequence conditional on a sufficiently regular profile and the stated similarity representation. It does not establish:
- existence of a nonzero discretely self-similar profile;
- the certificate's numerical inequalities;
- validity of the interval-arithmetic certificate;
- nonlinear stability or convergence of a solution to the profile;
- the two-sided lower bound on ||nabla W(s)||_2;
- finite-time blow-up from smooth finite-energy initial data.

These are separate existence, verification, and stability obligations.

## 5. Formalization cross-check and useful theorem boundary

The repository's lean/README.md distinguishes the paper's Theorem 1.1 from the formal theorem statements:
- The paper states a constructed solution that is smooth up to a finite time, blows up at rate (T-t)^(-1/4), and converges to the profile in similarity variables.
- The Lean top-level breakdown statements establish nonexistence of a global smooth solution with the specified energy/periodicity properties.
- The formal weak-profile route proves the breakdown conclusion without formalizing the paper's stronger smooth-profile convergence and explicit rate statement.

This is a difference in the strength and granularity of the formalized conclusion, not by itself a flaw in the breakdown implication. In particular, the rate identity above is a useful lemma boundary for a future formalization, but the existence and stability hypotheses cannot be skipped.

## 6. Suggested formal lemma decomposition

For a future Lean development, keep the purely analytic change-of-variables calculation independent of the PDE existence theorem:
1. Define the rescaled velocity from W, T, and t<T.
2. Prove the pointwise spatial derivative identity.
3. Prove the three-dimensional Jacobian identity for x=sqrt(T-t)y.
4. Derive the squared L2 identity, then take square roots using nonnegativity.
5. Separately encode periodicity-up-to-isometry and show it preserves ||nabla W(s)||_2.
6. Add a distinct hypothesis/lemma proving the profile gradient norm has no zero on a period; use continuity and compactness for a positive minimum.
7. Only then state the two-sided rate.

This decomposition prevents a common logical error: deriving a two-sided blow-up rate from scaling alone while omitting the nonvanishing lower bound.

## 7. Verification status

| Item | Status |
|---|---|
| Similarity exponent for velocity | Checked algebraically |
| Gradient scaling | Checked algebraically |
| 3D volume Jacobian | Checked algebraically |
| -1/4 gradient exponent | Follows exactly from the preceding identities |
| Periodic norm invariance under isometry | Follows from change of variables and orthogonality |
| Positive lower bound for profile gradient norm | Additional proof obligation |
| Profile existence and stability | Not addressed by this calculation |

**Conclusion:** this audit independently validates the dimensional origin of the claimed (T-t)^(-1/4) gradient exponent, while making explicit the additional nonvanishing and existence hypotheses needed to turn the scaling identity into a genuine two-sided blow-up rate.
