#!/usr/bin/env python3
"""Exact-integer regression for NS-68 parity-restricted Poisson bounds."""

def require(ok, msg):
    if not ok:
        raise AssertionError(msg)

def eigenvalue(n, degree):
    return degree * (degree + 1) - n * (n - 1)

def check(max_n=512, slack=64):
    count = 0
    for n in range(2, max_n + 1):
        resonant = n - 1
        require(eigenvalue(n, resonant) == 0, "resonance formula")
        for L in range(0, n + slack + 1):
            if L % 2 != n % 2:
                continue
            mu = eigenvalue(n, L)
            require(L != resonant, "resonant parity admitted")
            require(abs(mu) >= 2 * (n - 1),
                    f"spectral gap failed at n={n}, L={L}")
            require(1 + L * (L + 1) <= n * abs(mu),
                    f"H2 multiplier bound failed at n={n}, L={L}")
            count += 1
        require(abs(eigenvalue(n, n - 2)) == 2 * (n - 1),
                "lower nearest mode does not attain gap")
        require(abs(eigenvalue(n, n)) == 2 * n,
                "upper nearest mode formula")
    return count

if __name__ == "__main__":
    count = check()
    print("NS-68 parity-restricted Poisson spectral-gap checks: PASS")
    print(f"admissible (n,L) pairs checked: {count}")
    print("H2 inverse multiplier bound <= n: PASS")
    print("sharp lower-side gap attained at L=n-2 for every n>=2")

