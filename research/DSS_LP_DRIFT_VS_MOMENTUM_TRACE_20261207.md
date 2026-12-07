# DSS drift integrability versus momentum-trace decay in Lp

Date: 2026-12-07
Status: conditional scaling theorem; no profile existence or blow-up claim.

Assume in spatial dimension d >= 3 that a similarity-drift remainder satisfies

    |G(y)| <= C |y|^(-1-delta),  |y| >= 1,  delta > 0.

Assume also that the selected degree-one poloidal coefficient has a nonzero leading term

    f_1(r) = a_0 r^(-1-delta) + o(r^(-1-delta)),
    (r f_1(r))' = -delta a_0 r^(-1-delta) + o(r^(-1-delta)),

and that the full-ball momentum selector has a nonzero geometric prefactor proportional to R^d (R f_1(R))'.

## Lp drift threshold

For finite p >= 1, the radial tail integral is

    integral_1^infinity r^(d-1) r^(-p(1+delta)) dr.

It converges exactly when

    delta > d/p - 1.

At equality it diverges logarithmically. For p = infinity, the tail is bounded for delta >= -1, so under the stipulated delta > 0 it is automatically bounded.

## Momentum trace threshold

The selected momentum defect scales as

    R^d (R f_1(R))' = -delta a_0 R^(d-1-delta) + o(R^(d-1-delta)).

For a_0 != 0 and delta > 0, this term vanishes exactly when delta > d-1; it may remain nonzero at equality and generally grows below equality.

## The L1 coincidence and the p>1 gap

At p=1, the L1 drift threshold is delta > d-1, exactly the same exponent threshold as the selected momentum trace. For every finite p > 1,

    d/p - 1 < d - 1,

so there is a nonempty interval

    max(0, d/p - 1) < delta <= d - 1

in which the drift remainder belongs to Lp but the selected momentum trace need not vanish. The same gap holds for L-infinity under delta > 0.

Thus, among these radial power-counting tests, L1 control is the only finite-p drift integrability condition whose exponent threshold coincides with the degree-one momentum-trace threshold. This is a scaling observation, not a claim that L1 control alone proves the trace limit: the coefficient expansion, full-ball selector, pressure/stress identity, and all other PDE hypotheses remain separate obligations.

## Proof boundary

The result only compares two functionals under explicit asymptotic assumptions. It neither proves that a Navier-Stokes DSS profile has the assumed tail nor establishes any profile, certificate, or blow-up solution.
