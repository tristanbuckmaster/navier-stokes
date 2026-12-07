# Proof-dependency delta — NS-03-S1

## Node

**ID:** NS-03-S1  
**Claim:** The Lean time-periodic similarity-profile hypothesis, together with the physical self-similar ansatz, implies an exact time-space DSS identity and the corresponding physical (L^p) and (dot H^1) norm scaling.

## Inputs

- The exact profile periodicity (W(s+P,y)=R W(s,R^{-1}y)).
- The self-similar reconstruction (u(t,x)=(T-t)^{-1/2}W(-log(T-t),x/sqrt{T-t})).
- Orthogonality of (R).

## Outputs

- Physical time-space DSS relation with (lambda=e^{P/2}).
- Physical (L^p) scaling exponent (1-3/p) between geometric times.
- Physical gradient (L^2) scaling exponent (1/2), equivalently the ((T-t)^{-1/4}) similarity factor.

## Dependency edges

- `NS-03` (formal profile statement and reconstruction audit) → `NS-03-S1`.
- `NS-03-S1` → physical norm-scaling / blow-up-rate assessment.
- `NS-03-S1` does **not** discharge profile existence, the computer-assisted certificate, the gluing to initial data, or the energy-class audit.

## Exclusion

Do not connect the fixed-time spatial-DSS global-(L^p) obstruction directly to (W(s,cdot)). A separate spatial symmetry at fixed time would be required.
