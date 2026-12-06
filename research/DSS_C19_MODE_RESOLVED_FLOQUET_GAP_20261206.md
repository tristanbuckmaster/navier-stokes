# C19 half-period Floquet lattice: exact parity-resolved diagonal gap

**Date:** 2026-12-06

**Status:** Exact Fourier arithmetic conditional on the stated full-period and relative half-period symmetries. This is a symmetry/preconditioner audit, not a profile-existence theorem or a Navier–Stokes blow-up proof.

## 1. Symmetry compatibility

Let (S>0) be the full similarity-time period, (L=S/2), and (alpha=pi/19). Write (U_phi) for the natural vector-field rotation about the (y_3)-axis. The profile symmetries under consideration are

[
W(s+L)=U_alpha W(s),qquad W(s+S)=W(s).
]

Applying the half-period relation twice gives

[
W(s+S)=U_{2alpha}W(s)=U_{2pi/19}W(s).
]

Consequently the full-period identity forces (U_{2pi/19}W=W). Every nonzero angular Fourier weight (n) therefore satisfies

[
e^{2pi i n/19}=1,qquad n=19j,quad jinmathbb Z.
]

Thus, in this exact symmetry setting, C19 invariance is implied by the combination of full (S)-periodicity and the relative half-period return. A certificate may impose both as convenient explicit constraints, but they are not independent restrictions on the exact profile. If the relative half-period relation is considered without full (S)-periodicity, this implication is unavailable.

## 2. Co-moving half-period modes

Set

[
Omega=rac{alpha}{L}=rac{2pi}{19S},
qquad Z(s)=U_{-Omega s}W(s).
]

Then (Z(s+L)=Z(s)). Expand the co-moving field in half-period Fourier modes and C19 angular modes:

[
Z(s)=sum_{q,j}z_{q,j}
  e^{4pi iqs/S}Phi_{19j}.
]

Choose the angular-generator convention so that

[
U_{Omega s}Phi_{19j}
=e^{2pi ijs/S}Phi_{19j}.
]

Since (W=U_{Omega s}Z),

[
W(s)=sum_{q,j}z_{q,j}
  e^{2pi i(2q+j)s/S}Phi_{19j}.
]

The fixed-frame full-period temporal index is therefore

[
m=2q+j.
]

The half-period return gives ((-1)^m=(-1)^j), equivalently (mequiv jpmod 2). This parity condition is automatic after the conversion (m=2q+j); it does **not** impose an additional condition (qequiv jpmod 2).

## 3. Exact shifted frequency and parity-resolved gap

The co-moving derivative/rotation operator is

[
D=partial_s+Omega A,
]

where (A) is the angular generator in the convention above. Its diagonal Fourier multiplier is

[
iomega_{q,j},qquad
omega_{q,j}
=rac{4pi q}{S}+rac{2pi j}{S}
=rac{2pi}{S}(2q+j)
=rac{2pi}{S}m.
]

Resonance occurs exactly when

[
m=0,qquad q=-j/2.
]

This is possible precisely for even (j).

- **Odd (j):** (m) is odd, so every mode is nonresonant and (|omega_{q,j}|ge 2pi/S). The bound is sharp at (|m|=1).
- **Even (j):** (m) is even. After removing the unique resonant temporal index (q=-j/2), every remaining mode has (|m|ge2), so (|omega_{q,j}|ge4pi/S). This bound is sharp at (|m|=2).

On the period cell with normalized (L^2) Fourier norm, let (P_{m odd}) and (P_{m even}) project to odd and even (j), respectively, and let (P_{m res}) project to (m=0). For the diagonal multiplier only,

[
|D^{-1}P_{m odd}|_{L^2	o L^2}
le rac{S}{2pi},
qquad
|D^{-1}P_{m even}(I-P_{m res})|_{L^2	o L^2}
le rac{S}{4pi}.
]

Both constants are sharp. These are (L^2)-multiplier estimates on the nonresonant subspaces; the inverse maps into the domain of (D).

For comparison only, if one formally allows arbitrary integer angular weights (n) in the same diagonal multiplier, the frequency lattice is

[
omega_{q,n}=rac{2pi}{19S}(38q+n),
]

whose formal nonzero integer-lattice gap is (2pi/(19S)), since (gcd(38,1)=1). This is **not** an additional admissible mode sector for a profile satisfying both exact symmetries in Section 1: those symmetries already force (nin19mathbb Z). It should not be described as an independent factor-19 improvement on the exact profile space.

## 4. Resonant subspace

The kernel of (D) is infinite-dimensional:

[
ker D=
overline{operatorname{span}}
left{
e^{-2pi ijs/S}Phi_{19j}:jin2mathbb Z
ight}.
]

It is the fixed-frame stationary sector (m=0), with angular weights (n=19jin38mathbb Z). The diagonal gap does not control this subspace. It must be treated by the remaining spatial/angular profile operator, with its own domain, range and solvability conditions.

In particular, the resonant modes cannot be included in either inverse estimate in Section 3.

## 5. Reflection pairing

Let (J) be the (pi)-rotation about (e_1), with

[
J U_phi J^{-1}=U_{-phi}.
]

If the profile satisfies (JW=W), then the time-dependent co-moving reflection

[
R_s=U_{-2Omega s}J
]

fixes (Z) and pairs Fourier labels by

[
(q,j)longleftrightarrow(q+j,-j).
]

The fixed-frame temporal index is unchanged:

[
2(q+j)+(-j)=2q+j.
]

The pairing is an involution and preserves resonance/nonresonance. Pairing ((q,j)) with ((q,-j)) at fixed (q) is generally incorrect because it changes (m). This is only a Fourier-mode pairing for a symmetry-invariant profile; no invariant block decomposition of the full linearized Navier–Stokes operator is asserted.

## 6. Scope and limitations

The frequency gaps and reflection pairing are exact for the diagonal derivative/rotation operator under the stated symmetries. Profile-dependent terms in the full linearized operator can couple temporal and angular modes. Therefore the estimates justify exact diagonal denominators and a symmetry-aware preconditioner, but do not by themselves prove:

- invertibility of the full profile linearization;
- a Fredholm or monodromy spectral gap;
- existence of the exact DSS profile;
- the computer-assisted certificate inequalities;
- nonlinear stability or finite-time blowup.

Any use in a certificate must separately verify the coefficient symmetries, operator domains, coupling bounds, and treatment of the infinite-dimensional resonant sector.

## 7. Reproducibility

Run:

```sh
python3 -B research/check_dss_c19_half_period_floquet_20261206.py
```

The checker uses exact integer arithmetic and finite exhaustive windows as regression tests. The all-integer gap and resonance statements follow from the parity identities above, not from finite enumeration.
