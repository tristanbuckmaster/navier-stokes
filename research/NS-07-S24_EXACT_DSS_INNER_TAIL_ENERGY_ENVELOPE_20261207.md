# NS-07-S24 — Exact integrated energy envelope for a DSS inverse-radius inner tail

Date: 2026-12-07
Evidence: R1 sharp annular lower-envelope theorem; exact-rational regression only (no independent R2 review claimed).
Related work: NS-07 finite-energy reconstruction, NS-50 global pressure matching, and the unmerged coarse estimate proposed in PR #1348. This is a distinct task: the merged NS-57 ID is already assigned to the fractional Floquet theorem.

## Hypotheses and theorem

Let A belong to L2(S2;R3), let a=||A||2>0, and suppose for almost every r in [R0,L],

    W(r,omega) = r^(-1) A(omega) + R(r,omega),
    ||R(r,.)||_L2(S2) <= C r^(-1-delta),

where R0>=0, C>=0, and delta>0. Define

    rc = (C/a)^(1/delta)   (rc=0 if C=0),
    b  = max(R0, rc).

For L>=b, set

    I_delta(L;b,rc) = integral_b^L (1 - (rc/r)^delta)^2 dr,

with I=0 when L=b. Then

    integral_R0^L integral_S2 |W(r,omega)|^2 r^2 d omega dr
       >= a^2 I_delta(L;b,rc).                         (1)

If the full L2 mass of W is at most M, then every admissible matching radius L satisfies

    a^2 I_delta(L;b,rc) <= M.                           (2)

For C>0, I_delta is continuous and strictly increasing for L>b, starts at zero, and tends to infinity. Thus (2) gives a unique implicit upper radius, obtained by monotone inversion. If C=0, I_delta=L-R0, so (1) reads a^2(L-R0).

## Proof

The reverse triangle inequality in L2(S2) gives

    r ||W(r,.)||2 >= a - C r^(-delta)
                    = a [1 - (rc/r)^delta].

For r>=b>=rc the right side is nonnegative. Squaring and multiplying by dr yields the integrand in (1). Integrating from b to L proves (1); the omitted interval [R0,b] has nonnegative energy. The derivative is

    d I_delta / dL = [1 - (rc/L)^delta]^2,

which is positive for L>b. The integrand tends to one, so I_delta(L) tends to infinity.

This is sharp for the stated Hilbert-space envelope. Equality is attained by
R(r,omega) = -rc^delta r^(-1-delta) A(omega). It is also a solenoidal annular equality model when A is tangential and surface-divergence-free (for example A(omega)=e3 cross omega): multiplying such an angular field by any radial scalar preserves three-dimensional divergence zero on the annulus.

## Explicit formulas

For delta=1 and b>0,

    I_1(L;b,rc) = (L-b) - 2 rc log(L/b) + rc^2 (1/b - 1/L).

For delta=1/2,

    I_(1/2) = (L-b) - 4 sqrt(rc) (sqrt(L)-sqrt(b))
                         + rc log(L/b).

For delta=2,

    I_2 = (L-b) + 2 rc^2 (1/L - 1/b)
                    - (rc^4/3) (1/L^3 - 1/b^3).

For delta not equal to 1 or 1/2,

    I_delta = (L-b)
      - 2 rc^delta (L^(1-delta)-b^(1-delta))/(1-delta)
      + rc^(2delta) (L^(1-2delta)-b^(1-2delta))/(1-2delta).

The C=0, R0=0 endpoint is I=L; this avoids expressions involving log or negative powers at b=0.

## A simple rational corollary

Let c_delta=min(1,delta). For r>=b, put x=b/r. Since rc<=b and
1-x^delta >= c_delta(1-x), we have

    1 - (rc/r)^delta >= c_delta (1-b/r)
                         >= c_delta (r-b)/L.

Consequently,

    I_delta(L;b,rc) >= c_delta^2 (L-b)^3 / (3 L^2).    (3)

This cubic lower bound is convenient for exact-rational screening; (1) is the sharper result.

## Relation to the coarse threshold estimate

The earlier threshold argument takes R*=max(R0, 2^(1/delta) rc) and uses only
I_delta >= (L-R*)/4 for L>=R*. Equation (1) retains the entire transition
region b<r<R* and the exact radial profile after R*. It is never weaker and
is strictly stronger when b<R* and L>b. In particular it gives a positive
energy cost even for b<L<=R*, where the threshold-only bound is zero.

## Physical similarity consequence

Write tau=T-t and use u(x,t)=tau^(-1/2) W(x/sqrt(tau),s). Here viscosity is left explicit in the rescaled profile equation (the similarity variables do not absorb nu). Then the kinetic energies satisfy K_u(t)=sqrt(tau) K_W(s), independently of the value of nu. If K_u(t)<=E0, the profile mass budget is M_W=2K_W<=2E0/sqrt(tau), so

    I_delta(L;b,rc) <= 2 E0 / (a^2 sqrt(tau)).        (4)

Let L_E(t,s) be the unique solution of equality in (4) (or the endpoint b when the right side is zero). The physical matching radius obeys

    ell_phys(t,s) <= sqrt(tau) L_E(t,s).

This is an implicit refinement of the coarse affine cap. If a, C, or the angular remainder constants depend on similarity phase s, the bound is phasewise; a uniform physical cap additionally requires a uniform positive lower bound for a(s) and a uniform upper bound for C(s).

## Limitations and next obligation

The estimate assumes a uniform-in-r angular L2 remainder on the entire annulus. It does not derive that remainder from the Navier-Stokes equations, construct the matching annulus, control the transition PDE residual, or prove stable-manifold persistence. It therefore sharpens a necessary finite-energy gluing constraint but does not construct a profile or prove blow-up.

Next: combine the phase-dependent energy envelope with the NS-07 moving-cutoff residual and Bogovskii-corrector estimates, and determine whether the actual profile constants permit a nonempty matching annulus with a vanishing physical residual.

## Validation

`python3 -B -W error -m unittest research.test_ns07_s24_exact_dss_inner_tail_energy_envelope -v` validates rational log enclosures, the exact delta=1 and delta=2 integrals, the cubic corollary, sharpness, monotonicity, and invalid inputs. The log is enclosed by the exact rational atanh series with a geometric remainder bound; no floating-point comparison is used.
