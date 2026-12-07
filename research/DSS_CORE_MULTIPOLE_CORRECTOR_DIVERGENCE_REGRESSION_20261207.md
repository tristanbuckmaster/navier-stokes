# Exact divergence regression for the DSS core-multipole corrector

Date: 2026-12-07 UTC
Classification: exact algebraic regression for a conditional asymptotic lemma; not a profile theorem or blow-up result.
Parent analysis: `DSS_PRESSURE_CORE_MULTIPOLE_DEGREE_MINUS_FOUR_CORRECTOR_20261207_GPT62.md`.

## Identity checked

Let (M) be a constant symmetric trace-free (3\times3) matrix and
[
Q(\omega)=3\,\omega^T M\omega,qquad |\omega|=1.
]
Then (Q) is a spherical harmonic of degree two, so
[
\Delta_{S^2}Q=-6Q,\qquad
\nabla_{S^2}Q=6(M\omega-(\omega^TM\omega)\omega).
]
For the pressure multipole of radial degree (-3), define
[
P_3=-3\omega Q+\nabla_{S^2}Q.
]
The constant-moment solution of
[
(\partial_s-3/2)Z_4=-P_3
]
is (Z_4=(2/3)P_3). Its radial and tangential components are
[
\omega\cdot Z_4=-2Q,\qquad
(Z_4)_T=(2/3)\nabla_{S^2}Q.
]
For an ambient vector field (r^a Z(\omega)) in three dimensions,
[
\nabla\cdot(r^a Z)=r^{a-1}[(a+2)Z_r+\nabla_{S^2}\cdot Z_T].
]
At (a=-4), this gives
[
r^5\nabla\cdot(r^{-4}Z_4)
=-2(-2Q)+(2/3)\Delta_{S^2}Q=4Q-4Q=0.
]
Thus the degree-minus-four constant-moment corrector is exactly solenoidal.

## Regression

Run:
```bash
python3 research/check_dss_core_multipole_corrector.py
```

The checker uses `fractions.Fraction`, a nonzero rational trace-free symmetric matrix, and rational points on the unit sphere. It verifies the radial/tangential decomposition, the divergence cancellation, and the constant-moment homological equation with exact arithmetic.

## Scope

This validates the algebraic compatibility of the proposed degree-minus-four corrector. It does not prove that the actual profile has the differentiated tail, that its pressure moment exists or is certified, that the moment is constant in similarity time, or that a DSS profile exists. For a nonconstant periodic moment, the twisted-periodic ODE/resolvent and the time-dependent divergence constraint must be checked with the actual certified source.
