






import ctypes
import math
import random
import struct
from fractions import Fraction

import numpy as np

from .build import compile_source
from .checks import require
from .precision import working_precision


def _bits(x):
    return struct.unpack("<Q", struct.pack("<d", float(x)))[0]


def _double(bits):
    return struct.unpack("<d", struct.pack("<Q", bits))[0]


_OPERAND_BITS = (0x3FF0000000000000, 0x3CA0000000000000, 0x3CB8000000000000, 0x0010000000000000,
                 0x3F50000000000000, 0x3FF0000000400000, 0x3FF0000000800000, 0x0000040000000000,
                 0x4090000000000000)
_EXPECTED_BITS = (0x3FF0000000000000, 0x3FF0000000000002, 0x0000040000000000, 0x0000000000000000,
                  0x0010000000000000)
_OPERANDS = tuple(_double(b) for b in _OPERAND_BITS)
_FAULTS = ("1 + 2^-53 is not rounded to 1 (ties to even)",
           "1 + 3*2^-53 is not rounded to 1 + 2^-51",
           "2^-1022 * 2^-10 is not the subnormal 2^-1032",
           "(1 + 2^-30)^2 - (1 + 2^-29) is not 0 (a product followed by a sum is contracted)",
           "the subnormal 2^-1032 times 2^10 is not 2^-1022 (subnormal operands are read as zero)")

_PROBE_SOURCE = r'''
#include <cuda_runtime.h>
__global__ void rounding_probe(const double* v, double* r)
{
    r[0] = v[0] + v[1];
    r[1] = v[0] + v[2];
    r[2] = v[3] * v[4];
    r[3] = v[5] * v[5] - v[6];
    r[4] = v[7] * v[8];
}
extern "C" int run_rounding_probe(int device, const double* operands, double* results)
{
    double *v, *r;
    if (cudaSetDevice(device) != cudaSuccess) return 1;
    if (cudaMalloc(&v, 9 * sizeof(double)) != cudaSuccess) return 2;
    if (cudaMalloc(&r, 5 * sizeof(double)) != cudaSuccess) return 3;
    cudaMemcpy(v, operands, 9 * sizeof(double), cudaMemcpyHostToDevice);
    rounding_probe<<<1, 1>>>(v, r);
    cudaMemcpy(results, r, 5 * sizeof(double), cudaMemcpyDeviceToHost);
    cudaFree(v);
    cudaFree(r);
    return cudaGetLastError() == cudaSuccess ? 0 : 4;
}
'''


def _results(add, sub, mul, operands):
    one, half_ulp, three_half_ulp, min_normal, shift, near_one, twice_near, subnormal, up = operands
    return (add(one, half_ulp), add(one, three_half_ulp), mul(min_normal, shift),
            sub(mul(near_one, near_one), twice_near), mul(subnormal, up))


def _compare(where, results):
    found = [_bits(x) for x in results]
    require(len(found) == len(_EXPECTED_BITS), where + ": one result for each test of the arithmetic")
    checks = 0
    for bits, expected, fault in zip(found, _EXPECTED_BITS, _FAULTS):
        require(bits == expected, where + ": " + fault)
        checks += 1
    return checks


def gradual_underflow():
    half, smallest = _double(0x0008000000000000), _double(0x0000000000000001)
    found = [_bits(x) for x in (_double(0x0010000000000000) / 2, half * 2, smallest + smallest, smallest * 1.0)]
    return found == [0x0008000000000000, 0x0010000000000000, 0x0000000000000002, 0x0000000000000001]


def _frexp_of_infinity(device):
    import torch
    _, exponent = torch.frexp(torch.tensor([math.inf], dtype=torch.float64, device=device))
    require(int(exponent.item()) == 0, "%s: torch.frexp gives the exponent 0 for infinity" % device)
    return 1


def _arb_midpoint_nearest(count=3000, bits=300):



    from flint import arb, fmpq
    draw = random.Random(12345)
    with working_precision(bits):
        for _ in range(count):
            q = Fraction(draw.getrandbits(200) - 2 ** 199, draw.getrandbits(200) | 1) * Fraction(2) ** draw.randint(-300, 300)
            require(float(arb(fmpq(q.numerator, q.denominator)).mid()) == float(q),
                    "the midpoint of an Arb ball converts to the nearest double")
    return count


def _long_double():


    info = np.finfo(np.longdouble)
    require(info.nmant == 63 and info.maxexp == 16384, "numpy's long double is the 80-bit extended format (64-bit significand)")
    one, tiny = np.longdouble(1), np.longdouble(2) ** -63
    require((one + tiny) - one == tiny, "(1 + 2^-63) - 1 is 2^-63 in numpy's long double")
    return 2


def _raises(call):
    try:
        call()
    except (ZeroDivisionError, ValueError):
        return True
    return False


def _singular_solves(bits=100):
    from flint import acb_mat, arb, arb_mat
    checks = 0
    with working_precision(bits):
        for kind in (arb_mat, acb_mat):
            A, right = kind([[2, 1], [1, 1]]), kind([[1], [1]])
            require(A.inv().contains(kind([[1, -1], [-1, 2]])) and A.solve(right).contains(kind([[0], [1]]))
                    and A.solve(right, algorithm="precond").contains(kind([[0], [1]])),
                    "%s: inverse and solve of an invertible matrix contain the exact values" % kind.__name__)
            checks += 1
            for rows in ([[1, 2], [2, 4]], [[1, 2], [2, arb(4, 1e-3)]], [[math.nan, 0], [0, 1]]):
                A = kind(rows)
                for call in (A.inv, lambda: A.solve(right), lambda: A.solve(right, algorithm="precond")):
                    require(_raises(call), "%s: inverse and solve raise on a singular or not-a-number matrix" % kind.__name__)
                    checks += 1
    return checks


def host():



    operands = [float(x) for x in _OPERANDS]
    checks = _compare("host floats", _results(lambda a, b: a + b, lambda a, b: a - b, lambda a, b: a * b, operands))
    require(gradual_underflow(), "host floats: gradual underflow")
    checks += 1
    arrays = [np.array([x], dtype=np.float64) for x in operands]
    with np.errstate(under="ignore"):
        checks += _compare("host numpy", [x[0] for x in _results(np.add, np.subtract, np.multiply, arrays)])
    import torch
    tensors = [torch.tensor([x], dtype=torch.float64) for x in operands]
    checks += _compare("host torch", [x.item() for x in _results(torch.add, torch.sub, torch.mul, tensors)])
    checks += _frexp_of_infinity("cpu")
    checks += _arb_midpoint_nearest()
    checks += _long_double()
    checks += _singular_solves()
    return {"passed": True, "checks": checks}


def card(device):

    import torch
    operands = (ctypes.c_double * len(_OPERANDS))(*_OPERANDS)
    results = (ctypes.c_double * len(_EXPECTED_BITS))()
    status = compile_source(_PROBE_SOURCE).run_rounding_probe(ctypes.c_int(device), operands, results)
    require(status == 0, "card %d: the rounding probe kernel did not run" % device)
    checks = _compare("card %d kernel" % device, list(results))
    tensors = [torch.tensor([x], dtype=torch.float64, device="cuda:%d" % device) for x in _OPERANDS]
    checks += _compare("card %d torch" % device, [x.item() for x in _results(torch.add, torch.sub, torch.mul, tensors)])
    checks += _frexp_of_infinity("cuda:%d" % device)
    return {"passed": True, "checks": checks}
