# NS-35 addendum — exact non-axisymmetric mixed-harmonic dipole audit
Date: 2026-12-07 UTC
Parent: NS-35 positive-power tail matching task.
Status: R2 exact-rational finite-family verification; no profile existence or blow-up theorem.

## Purpose
Extend the axisymmetric polynomial audit to non-axisymmetric spherical harmonics and mixed degrees. Pure single-degree parity tests give zero dipole and are insufficient to test nonzero coefficients; mixed-degree combinations are included to avoid this false comfort.

## Construction
For each real homogeneous harmonic polynomial H_l of degree l, restricted to S^2, set
  A_l = l(l+1) H_l,
  B_l = grad_{S^2} H_l = grad H_l - l H_l omega.
Then div_{S^2} B_l = -l(l+1)H_l = -A_l. For a finite sum of harmonics, use A=sum_l A_l and B=sum_l B_l.

The checker computes normalized sphere integrals exactly using
  avg(x^(2a)y^(2b)z^(2c))
    = (2a-1)!!(2b-1)!!(2c-1)!! / (2(a+b+c)+1)!!,
with odd monomial moments zero. It uses only Python Fraction arithmetic, no floating-point quadrature or third-party symbolic package.

For each profile it checks:
1. harmonicity and homogeneity of each component;
2. equality of the exact boundary-flux moment and the reduced formula
   M = -avg[omega(A^2+|B|^2)+2AB];
3. zero mean of C_r omega + C_T, where
   C_r=-A^2+B·grad_S A-|B|^2 and C_T=P[(B·grad)B].

## Test family and result
Eight non-axisymmetric mixed-harmonic combinations were tested, using degrees 1, 2 and 3:
- x + xy: M=(0,-2,0)
- y + xz: M=(0,0,0)
- z + yz: M=(0,-2,0)
- x + x^2-y^2: M=(-4,0,0)
- xy + xyz: M=(0,0,-32/21)
- x + xy + xyz: M=(0,-2,-32/21)
- y + xz + xyz: M=(0,-32/21,0)
- z + x^2-y^2 + xyz: M=(0,0,0)

All eight exact convective means were (0,0,0); six of the eight examples had nonzero dipoles. The checker passed.

## Reproduction
  python3 -B -W error research/check_ns35_nonaxisymmetric_harmonic_dipoles.py

No SymPy, SciPy, NumPy or floating-point arithmetic is required. The first prototype used SymPy but was replaced after discovering it is not installed on the target. The committed-intent version is dependency-free.

## Interpretation and limitations
- This is a finite exact regression over explicit mixed spherical-harmonic profiles.
- It supports the algebraic consistency of the NS-35 dipole formula beyond axisymmetry.
- It does not prove the formula for all smooth angular data; that follows from the analytic integration-by-parts argument in NS-35.
- It does not verify the positive-delta radial tail for any candidate profile.
- It does not construct a DSS solution, satisfy the full profile equations, or prove blow-up.

Next decisive step: extend from a hand-selected mixed-harmonic family to a complete finite vector-spherical-harmonic truncation with independently enumerated poloidal/toroidal modes and cross terms, then connect the coefficients to the actual candidate profile/certificate data when available.

## Extended poloidal/toroidal check

The checker was extended to the full Hodge-type angular decomposition used here: B = grad_S phi + omega cross grad_S chi, with div_S(omega cross grad_S chi)=0. It now tests twelve mixed configurations containing degrees 1, 2 and 3, including poloidal/toroidal cross terms. All twelve exact boundary/reduced-moment identities and convective-mean cancellations pass; eight have nonzero dipoles. Examples include (0,16/3,0), (-2/3,-16/105,0), and (-4/3,0,0). The implementation remains dependency-free and uses exact Fraction monomial moments.

Reproduce with `python3 -B -W error research/check_ns35_nonaxisymmetric_harmonic_dipoles.py`. This remains a finite regression, not an exhaustive theorem for all vector spherical harmonics.
