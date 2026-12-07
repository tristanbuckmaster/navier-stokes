#!/usr/bin/env python3
"""Exact-rational checks for subleading l=1 pressure inversion."""
from fractions import Fraction as Q

def D1(alpha): return alpha*(alpha+1)-2

def main():
    for delta in (Q(1,10),Q(1,2),Q(1),Q(3,2),Q(2),Q(5)):
        alpha=-2-delta
        assert D1(alpha)==delta*(delta+3)>0
        assert (alpha-2)==-4-delta
        assert (alpha-1)==-3-delta
        assert D1(-2-delta)/delta==delta+3
    assert D1(Q(-2))==0
    print('PASS: exact l=1 subleading pressure denominator and decay exponents')
if __name__=='__main__': main()
