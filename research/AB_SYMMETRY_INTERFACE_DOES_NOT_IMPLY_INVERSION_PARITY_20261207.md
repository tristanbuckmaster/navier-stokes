# Alpöge–Buckmaster symmetry interface does not imply inversion parity

Date: 2026-12-07
Status: exact interface-level obstruction to applying the homogeneous parity lemma; no claim about the unpublished certificate's actual symmetry subgroup.

## Question

Can the all-orders pressure-resonance parity cancellation be applied directly to the Alpöge–Buckmaster (AB) certificate/profile interface?

The answer from the public Lean interface alone is **no**. The interface provides a set of space-time isometries and, in the extended certificate, a half-period symmetry when `twist = 2`. It does not require the spatial isometry to be central inversion, nor does it require invariance under `-I`.

## Exact interface facts

In `lean/CertificateChallenge.lean`:

```lean
abbrev Symmetry := (Space ≃ₗᵢ[ℝ] Space) × ℝ
```

The profile invariance predicate is of the form

```lean
profile (σ + γ.2) (γ.1 y) = γ.1 (profile σ y)
```

In `lean/ExtendedCertificateChallenge.lean`, the twist condition is

```lean
twist_mem : d.twist = 1 ∨
  (d.twist = 2 ∧ ∃ Q, (Q, (1 / 2 : ℝ)) ∈ d.symmetries)
```

This says that some linear isometry acts after a half-period shift. It does **not** state that (Q=-I), that (Q) acts as inversion, or that the profile is odd under spatial inversion in a fixed or co-rotating frame.

Consequently, the parity hypothesis used by the all-orders lemma,
[
U_j(-x)=(-1)^jU_j(x),
]
is not a formal consequence of these interface fields as presently stated.

## Explicit divergence-free witness to the logical gap

Let (Q=operatorname{diag}(-1,-1,1)), the half-turn about the (z)-axis, and let (phiin C_c^infty([0,infty))) be nonconstant. Put (s=|x|^2) and define
[
V(x)=igl(2zyphi'(s),,-2zxphi'(s),,0igr).
]

Then:

1. (V) is smooth and compactly supported.
2. (V) is divergence-free, since
   [
   partial_xV_1+partial_yV_2
   =4zxyphi''(s)-4zxyphi''(s)=0.
   ]
3. (V(Qx)=QV(x)), because (s) and (z) are fixed by (Q), while (x,y) change sign.
4. (V(-x)=V(x)), since both products (zy) and (zx) are unchanged by total inversion.

Thus a nonzero, smooth, compactly supported, divergence-free field can obey the half-turn spatial equivariance while having the *opposite* inversion parity from the odd leading coefficient required by the (j=1) instance of the homogeneous hierarchy.

Taking (V) independent of similarity time makes the half-period relation (V(sigma+1/2,Qx)=QV(sigma,x)) hold identically. This is a witness to non-implication at the symmetry-interface level, not a solution of the DSS profile equation and not a counterexample to the AB theorem.

## Consequence for the pressure-resonance result

The all-orders selection rule remains valid under its own explicit hypotheses: a finite homogeneous expansion with (U_j(-x)=(-1)^jU_j(x)), with justified termwise differentiation and projection. What fails is the attempted shortcut from the AB abstract `twist_mem` field to those parity hypotheses.

Do not remove the resonant pressure coefficients from an AB candidate merely because its certificate has `twist = 2`. First extract the actual symmetry generators and their action on every homogeneous tail coefficient.

## Required next checks against the actual candidate

1. Obtain the actual certificate bytes and its symmetry-generator serialization.
2. Determine the exact matrices (Q_a), their products, and the generated finite or closed subgroup.
3. Check whether (-I) belongs to that group, or whether a separate inversion symmetry is stated.
4. If a combined space-time symmetry is used, derive its action on each homogeneous coefficient in a fixed frame; do not replace a half-period Floquet relation by ordinary periodicity.
5. Verify the parity hierarchy coefficient-by-coefficient, including the remainder in a topology that permits two spatial derivatives and the required spherical projections.
6. Only then apply the all-orders resonance cancellation to the canonical pressure equation.

## Reproducibility

The witness above is an exact polynomial-differentiation calculation multiplied by an arbitrary smooth radial cutoff. No floating-point computation is involved. The divergence-free identity and both transformation laws are displayed explicitly so they can be checked independently.

## Conclusion

The previous all-orders parity theorem is an exact conditional algebraic result. The AB public Lean symmetry interface, by itself, does not supply its parity premise. This is a precise proof obligation to resolve from the candidate's actual certificate data; it is neither a refutation nor a verification of the claimed blow-up construction.
