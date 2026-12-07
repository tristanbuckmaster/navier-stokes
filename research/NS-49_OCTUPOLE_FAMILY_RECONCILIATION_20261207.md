# NS-49 — The octupole example is the ell=3 member of the general resonance family

Date: 2026-12-07
Base: canonical `main` at branch creation (see task ledger / commit metadata).
Evidence: R1 exact algebraic reconciliation. This is a novelty/dependency audit, not a new blow-up mechanism.

## Statement

The NS-48 octupole cross-stress is not a new independent resonance mechanism relative to NS-47. It is exactly the `ell=3` member of the NS-47 all-degree family, after rotating the axis to `b/|b|` and rescaling the subleading field by `1/3`.

Write `e=b/|b|`, `c=e·x/r`, and `A=e×x`. The NS-47 family at `ell=3` is

`V_47=A/r^2`, `U_47=3 A c/r^3`.

The NS-48 fields are

`V_48=|b| A/r^2`, `U_48=|b|^2 A c/r^3`.

Consequently

`V_48 tensor U_48 + U_48 tensor V_48 = (|b|^3/3) (V_47 tensor U_47 + U_47 tensor V_47)`.

The double-divergence source, its `P_3` coefficient, and its resonant logarithmic pressure therefore scale by `|b|^3/3`. NS-47 gives

`h_3(47)=-84/5`, `q_3(47)=-12/5 r^-4 log(r) P_3(c)`.

Multiplication by `|b|^3/3` gives exactly

`h_3(48)=-28/5 |b|^3`, `q_3(48)=-4/5 |b|^3 r^-4 log(r) P_3(c)`,

which are the NS-48 coefficients.

## Proof and implications

The identity follows directly from `P'_2(c)=3c`. The normalized axis in NS-47 can be rotated to `e`; both fields are linear in the same tangential generator `e×x`. The NS-48 normalization chooses the subleading amplitude one third of the NS-47 `ell=3` normalization. Since the pressure operator is linear in the stress source, the same factor propagates to the pressure coefficient.

Thus NS-48 is a useful concrete arbitrary-axis worked example and regression fixture, but it should not be counted as an additional independent rung or independent construction beyond NS-47. The all-degree theorem already implies its existence.

The meaningful next obligation is not another isolated homogeneous example: it is to determine whether the actual candidate DSS profile has a nonzero coefficient in the relevant `P'_2` subleading mode, whether other profile terms cancel it, and whether the complete pressure can be matched to a smooth finite-energy core and admissible outer tail.

## Validation

`python3 -B research/test_ns49_octupole_family_reconciliation.py`

The exact-rational test checks the `P'_2=3c` identity, the `1/3` stress scaling, and the source/log-pressure coefficients. This is an algebraic cross-branch consistency check, not a PDE profile certificate.

## Limitations

No actual DSS profile coefficient is identified. No global pressure matching, finite-energy gluing, smooth initial data, or finite-time blow-up solution is constructed. Evidence level is R1.
