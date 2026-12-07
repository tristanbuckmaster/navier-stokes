# Pressure source sign convention and all-degree radial resonance audit

Date: 2026-12-07 UTC
Classification: exact algebraic/sign regression; not a profile theorem or blow-up result.
Parent: `DSS_ALL_DEGREE_PRESSURE_RESONANCE_CLASSIFIER_20261207_GPT62.md` and the all-degree periodic pressure resolvent work.

## 1. Why this check is needed

For a divergence-free velocity, taking the divergence of the unforced Navier–Stokes equation gives the canonical pressure equation

```
-Delta p = partial_i partial_j (u_i u_j).
```

The sign and tensor-index convention must agree with the radial spherical-harmonic inverse used in the far-field pressure classifier. A sign error changes the resonant logarithmic coefficient and propagates into the degree-by-degree source projection.

## 2. Independent radial calculation

For a spherical harmonic with `-Delta_S Y_l = l(l+1)Y_l`, set

```
q(r,omega) = r^(-2-delta) Y_l(omega).
```

The three-dimensional polar Laplacian gives

```
-Delta q
 = -[(delta-(l-1))(delta+(l+2))]
     r^(-4-delta) Y_l.
```

Thus the factorized denominator used in the all-degree classifier is correct with this sign convention. The resonances are `delta=l-1` and `delta=-(l+2)`; the latter corresponds to the other radial harmonic branch. For the decaying source family with `delta>=0`, the relevant resonance is `delta=l-1`, for `l>=1`.

At `delta=l-1`, differentiate the radial power identity in its exponent. Since

```
Delta [r^alpha Y_l]
 = [alpha(alpha+1)-l(l+1)] r^(alpha-2)Y_l,
```

one obtains

```
-Delta [C r^(-(l+1)) log(r) Y_l]
 = C(2l+1) r^(-(l+3))Y_l.
```

Therefore a source `h r^(-(l+3))Y_l` has the logarithmic particular coefficient `C=h/(2l+1)`, with positive sign.

## 3. Independent tensor-divergence sign check

Take the exact divergence-free rigid rotation

```
u(x,y,z)=(-a y, a x, 0).
```

Its gradient is the skew matrix
`A=[[0,-a,0],[a,0,0],[0,0,0]]`, so

```
partial_i partial_j(u_i u_j)
 = partial_i u_j partial_j u_i
 = tr(A^2)
 = -2a^2.
```

The pressure `p=(a^2/2)(x^2+y^2)` satisfies
`-Delta p=-2a^2`. This confirms the sign in
`-Delta p=partial_i partial_j(u_i u_j)` for a nontrivial exact divergence-free field.

## 4. Reproducibility

Run:

```bash
python3 research/check_dss_pressure_source_sign_convention.py
```

The checker uses exact rational arithmetic for the radial factors, the resonant coefficient, and the rigid-rotation gradient contraction. It has no numerical tolerances.

## 5. Scope and limitations

Established:
- the sign of the factorized radial `-Delta` coefficient;
- the positive resonant logarithmic coefficient `1/(2l+1)`;
- agreement of the canonical pressure sign with an exact divergence-free tensor example.

Not established:
- modewise mean-zero of the nonlinear profile source;
- absence of mode coupling under twisted/relative-periodic DSS;
- the global harmonic pressure coefficient after core/far-field matching;
- the required profile/certificate bounds;
- existence of a DSS profile or finite-time blow-up.

The homogeneous harmonic pressure branch remains free until fixed by the global pressure representation and matching conditions. The sign check does not remove that separate obligation.
