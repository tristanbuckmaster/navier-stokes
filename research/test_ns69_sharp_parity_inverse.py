#!/usr/bin/env python3
"""Exact-integer regression for NS-69 parity-restricted inverse bounds."""

def require(ok, msg):
    if not ok:
        raise AssertionError(msg)

def mu(n, L):
    return L * (L + 1) - n * (n - 1)

def check(max_n=512, slack=128):
    count = 0
    for n in range(2, max_n + 1):
        require(mu(n, n - 1) == 0, "radial resonance")
        best = None
        for L in range(0, n + slack + 1):
            if L % 2 != n % 2:
                continue
            m = abs(mu(n, L))
            require(m >= 2 * (n - 1), f"gap fails n={n}, L={L}")
            # Same-Hs multiplier is exactly 1/|mu| for every s.
            require(2 * (n - 1) <= m, "same-space inverse norm")
            # L2 -> H2 multiplier: (1+L(L+1))/|mu| <= n.
            require(1 + L * (L + 1) <= n * m,
                    f"L2-to-H2 bound fails n={n}, L={L}")
            count += 1
            best = m if best is None else min(best, m)
        require(best == 2 * (n - 1), f"sharp gap not attained n={n}")
        require(abs(mu(n, n - 2)) == 2 * (n - 1),
                "lower nearest mode")
    return count

if __name__ == "__main__":
    count = check()
    print("NS-69 sharp parity inverse checks: PASS")
    print(f"admissible (n,L) pairs checked: {count}")
    print("same-Hs inverse norm <= 1/(2(n-1)): PASS")
    print("L2-to-H2 multiplier <= n: PASS")
    print("sharp lower-side gap attained at L=n-2: PASS")

