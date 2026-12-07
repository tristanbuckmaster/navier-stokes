[Reading 17 lines from start (total: 17 lines, 0 remaining)]

#!/usr/bin/env python3
"""Demonstrate why binary64 equality cannot certify 128-bit interval endpoints."""
from decimal import Decimal


def main():
    left = Decimal("1.0000000000000000")
    right = Decimal("1.0000000000000001")
    assert left != right
    # This is the exact conversion used by the external verifier's Iv.__eq__.
    assert float(left) == float(right)
    print("PASS: distinct decimal endpoints collapse under binary64 equality")
    print(f"left={left} right={right} float={float(left)!r}")


if __name__ == "__main__":
    main()