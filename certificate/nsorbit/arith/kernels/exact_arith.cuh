






#ifndef EXACT_ARITH_CUH
#define EXACT_ARITH_CUH

typedef long long i64;
typedef unsigned long long u64;
typedef unsigned __int128 u128;

#define INLINE __device__ __forceinline__


INLINE double add_rn(double x, double y) { return __dadd_rn(x, y); }
INLINE double sub_rn(double x, double y) { return __dsub_rn(x, y); }
INLINE double mul_rn(double x, double y) { return __dmul_rn(x, y); }
INLINE double fma_rn(double x, double y, double z) { return __fma_rn(x, y, z); }
INLINE double add_ru(double x, double y) { return __dadd_ru(x, y); }
INLINE double mul_ru(double x, double y) { return __dmul_ru(x, y); }
INLINE double fma_ru(double x, double y, double z) { return __fma_ru(x, y, z); }


INLINE double pow2i(int e) { return __hiloint2double((e + 1023) << 20, 0); }

INLINE double plus_infinity() { return __longlong_as_double(0x7ff0000000000000LL); }



INLINE void sum_exact(double a, double b, double &s, double &e)
{
    const double sum = add_rn(a, b);
    const double bv = sub_rn(sum, a);
    const double av = sub_rn(sum, bv);
    const double err = add_rn(sub_rn(a, av), sub_rn(b, bv));
    s = sum;
    e = err;
}


INLINE void sum_exact_ordered(double a, double b, double &s, double &e)
{
    const double sum = add_rn(a, b);
    const double err = sub_rn(b, sub_rn(sum, a));
    s = sum;
    e = err;
}


INLINE void prod_exact(double a, double b, double &p, double &e)
{
    const double prod = mul_rn(a, b);
    const double err = fma_rn(a, b, -prod);
    p = prod;
    e = err;
}



INLINE double warp_sum_ru(double s)
{
    for (int stride = 16; stride >= 1; stride >>= 1)
        s = add_ru(s, __shfl_xor_sync(0xffffffffu, s, stride));
    return s;
}



INLINE double block_sum_ru(double s, double *per_warp)
{
    s = warp_sum_ru(s);
    const unsigned warp = threadIdx.x / 32;
    const unsigned k = threadIdx.x % 32;
    const unsigned n_warps = (blockDim.x + 31) / 32;
    __syncthreads();
    if (k == 0)
        per_warp[warp] = s;
    __syncthreads();
    s = (k < n_warps) ? per_warp[k] : 0.0;
    return warp_sum_ru(s);
}

#endif
