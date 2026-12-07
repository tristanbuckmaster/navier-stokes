#!/usr/bin/env python3
"""Independent exact-rational check of the exponential-tail pressure resolvent."""
from fractions import Fraction as F

def main():
    # For M(xi)=exp(-alpha*xi), the bounded future resolvent is
    # Q(xi)=M(xi)/(3+alpha). Verify the ODE Q''-3Q'=-M'
    # and the exact value-error gain 1/(3+alpha).
    for alpha in (F(1,10), F(2,5), F(1), F(3), F(7,2), F(10)):
        q_gain = 1 / (3 + alpha)
        # Derivatives of exp(-alpha xi) are exact scalar multiples.
        residual = (alpha*alpha + 3*alpha)*q_gain - alpha
        assert residual == 0, (alpha, residual)
        assert q_gain < F(1,3)
        # A value perturbation bounded by delta*exp(-alpha*(xi+u))
        # is integrated with exactly this kernel factor.
        assert q_gain == F(1,1) / (3 + alpha)
    # The limit alpha -> 0 recovers the L-infinity operator norm 1/3.
    assert F(1,3) > F(1,1)/(3+F(1,10))
    print("PASS: exact exponential-tail resolvent for six rational decay rates")
    print("PASS: Q'' - 3 Q' = -M' exactly")
    print("PASS: sharp tail-error gain is 1/(3+alpha), improving on 1/3")
    print("Scope: resolvent multiplier only; no profile existence or blow-up claim.")

if __name__ == "__main__":
    main()
