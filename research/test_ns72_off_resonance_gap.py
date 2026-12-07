#!/usr/bin/env python3
"""Exact integer checks for the off-resonance gap in NS-72."""

def mu(n, L):
    return L * (L + 1) - n * (n - 1)

def expected_gap(n):
    return 10 if n == 2 else 4 * n - 6

def check(max_n=512, slack=256):
    count = 0
    for n in range(2, max_n + 1):
        root = n - 1
        gap = expected_gap(n)
        assert mu(n, root) == 0
        values = []
        for L in range(0, n + slack + 1):
            if L % 2 != (n - 1) % 2 or L == root:
                continue
            v = abs(mu(n, L))
            assert v >= gap, (n, L, v, gap)
            values.append((v, L))
            count += 1
        assert min(values) == (gap, n - 3 if n >= 3 else 3)
        assert mu(n, n + 1) == 4 * n + 2
    return count

if __name__ == "__main__":
    count = check()
    print("NS-72 off-resonance spectral gap: PASS")
    print(f"admissible off-resonance modes checked: {count}")

