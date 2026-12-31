











#ifndef FRONT_KERNELS_CUH
#define FRONT_KERNELS_CUH

INLINE double add_rd(double x, double y) { return __dadd_rd(x, y); }




struct DPair {
    double hi, lo;
};

template <int CX>
struct Entry {
    DPair part[CX + 1];
};

template <int CX>
INLINE Entry<CX> entry_zero()
{
    Entry<CX> z;
    for (int c = 0; c <= CX; ++c)
        z.part[c] = DPair{0.0, 0.0};
    return z;
}

template <int CX>
INLINE Entry<CX> load_entry(const double *hi, const double *lo, i64 at)
{
    Entry<CX> z;
    for (int c = 0; c <= CX; ++c)
        z.part[c] = DPair{hi[(CX + 1) * at + c], lo[(CX + 1) * at + c]};
    return z;
}

template <int CX>
INLINE void store_entry(double *hi, double *lo, i64 at, const Entry<CX> &z)
{
    for (int c = 0; c <= CX; ++c) {
        hi[(CX + 1) * at + c] = z.part[c].hi;
        lo[(CX + 1) * at + c] = z.part[c].lo;
    }
}

INLINE DPair pair_neg(DPair a) { return DPair{-a.hi, -a.lo}; }


INLINE void product_terms(DPair a, DPair b, double &p, double &e)
{
    prod_exact(a.hi, b.hi, p, e);
    e = fma_rn(a.hi, b.lo, fma_rn(a.lo, b.hi, e));
}


INLINE DPair pair_mul(DPair a, DPair b)
{
    double p, e;
    product_terms(a, b, p, e);
    DPair r;
    sum_exact_ordered(p, e, r.hi, r.lo);
    return r;
}


INLINE void pair_sub_prod(DPair &g, DPair a, DPair b)
{
    double p, e, s, t;
    product_terms(a, b, p, e);
    sum_exact(g.hi, -p, s, t);
    t = add_rn(t, sub_rn(g.lo, e));
    sum_exact_ordered(s, t, g.hi, g.lo);
}


INLINE void pair_add_prod_loose(DPair &g, DPair a, DPair b)
{
    double p, e, t;
    product_terms(a, b, p, e);
    sum_exact(g.hi, p, g.hi, t);
    g.lo = add_rn(g.lo, add_rn(t, e));
}



INLINE DPair pair_rsqrt_candidate(DPair d)
{
    const double x = rsqrt(d.hi);
    const DPair xx = DPair{x, 0.0};
    const DPair t = pair_mul(pair_mul(d, xx), xx);
    const double e = sub_rn(sub_rn(1.0, t.hi), t.lo);
    const double c = mul_rn(mul_rn(x, e), fma_rn(e, 0.375, 0.5));
    DPair r;
    sum_exact_ordered(x, c, r.hi, r.lo);
    return r;
}


INLINE void pair_accumulate(DPair &a, DPair b)
{
    double e;
    sum_exact(a.hi, b.hi, a.hi, e);
    e = add_rn(e, add_rn(a.lo, b.lo));
    sum_exact(a.hi, e, a.hi, a.lo);
}


template <int CX>
INLINE Entry<CX> scale_entry(Entry<CX> a, DPair r)
{
    for (int c = 0; c <= CX; ++c)
        a.part[c] = pair_mul(a.part[c], r);
    return a;
}


template <int CX>
INLINE void entry_sub_prod(Entry<CX> &g, const Entry<CX> &a, const Entry<CX> &b)
{
    pair_sub_prod(g.part[0], a.part[0], b.part[0]);
    if constexpr (CX == 1) {
        pair_sub_prod(g.part[0], pair_neg(a.part[1]), b.part[1]);
        pair_sub_prod(g.part[1], a.part[0], b.part[1]);
        pair_sub_prod(g.part[1], a.part[1], b.part[0]);
    }
}


template <int CX>
INLINE void entry_add_prod(Entry<CX> &g, const Entry<CX> &a, const Entry<CX> &b)
{
    pair_add_prod_loose(g.part[0], a.part[0], b.part[0]);
    if constexpr (CX == 1) {
        pair_add_prod_loose(g.part[0], pair_neg(a.part[1]), b.part[1]);
        pair_add_prod_loose(g.part[1], a.part[0], b.part[1]);
        pair_add_prod_loose(g.part[1], a.part[1], b.part[0]);
    }
}

template <int CX>
INLINE void renormalise(Entry<CX> &z)
{
    for (int c = 0; c <= CX; ++c)
        sum_exact(z.part[c].hi, z.part[c].lo, z.part[c].hi, z.part[c].lo);
}












template <int CX, int NB>
__global__ void cholesky_block_kernel(double *g_hi, double *g_lo, i64 ld_g, int n_real,
                                      double *l_hi, double *l_lo, i64 ld_l,
                                      double *t_hi, double *t_lo, i64 ld_t,
                                      double threshold, int first_index, int *n_raised,
                                      int *raised_index, double *raised_amount, int max_raised)
{
    constexpr int M = NB / 8;
    __shared__ Entry<CX> column[2][NB];
    __shared__ Entry<CX> row_of_pivot[2][NB];

    const int tid = threadIdx.x;
    const int i = tid / 8;
    const int l = tid % 8;

    Entry<CX> g[M];
    for (int m = 0; m < M; ++m) {
        const int c = l + 8 * m;
        g[m] = entry_zero<CX>();
        if (i < n_real && c <= i)
            g[m] = load_entry<CX>(g_hi, g_lo, (i64)i * ld_g + c);
        else if (i == c)
            g[m].part[0].hi = 1.0;
        if (i < n_real && c < n_real && c > i) {
            store_entry<CX>(l_hi, l_lo, (i64)i * ld_l + c, entry_zero<CX>());
            store_entry<CX>(t_hi, t_lo, (i64)i * ld_t + c, entry_zero<CX>());
        }
    }

    for (int j = 0; j < n_real; ++j) {
        const int buf = j % 2;


        if (l == j % 8 && i >= j)
            column[buf][i] = g[j / 8];
        if (i == j)
            for (int m = 0; m < M; ++m)
                if (l + 8 * m < j)
                    row_of_pivot[buf][l + 8 * m] = g[m];
        __syncthreads();


        DPair d = column[buf][j].part[0];
        if (!(d.hi > threshold)) {
            const double gamma = sub_rn(0.25, d.hi);
            if (tid == 0) {
                const int slot = atomicAdd(n_raised, 1);
                if (slot < max_raised) {
                    raised_index[slot] = first_index + j;
                    raised_amount[slot] = gamma;
                }
            }
            double s, e;
            sum_exact(d.hi, gamma, s, e);
            sum_exact_ordered(s, add_rn(e, d.lo), d.hi, d.lo);
        }
        const DPair r = pair_rsqrt_candidate(d);

        if (i == j) {

            for (int m = 0; m < M; ++m) {
                const int c = l + 8 * m;
                if (c < j) {
                    store_entry<CX>(t_hi, t_lo, (i64)i * ld_t + c, scale_entry<CX>(g[m], r));
                } else if (c == j) {
                    Entry<CX> z = entry_zero<CX>();
                    z.part[0] = r;
                    store_entry<CX>(t_hi, t_lo, (i64)i * ld_t + j, z);
                    z.part[0] = pair_mul(d, r);
                    store_entry<CX>(l_hi, l_lo, (i64)i * ld_l + j, z);
                }
            }
        } else if (i > j && i < n_real) {

            Entry<CX> lij = scale_entry<CX>(column[buf][i], r);
            if (l == j % 8)
                store_entry<CX>(l_hi, l_lo, (i64)i * ld_l + j, lij);
            lij = scale_entry<CX>(lij, r);
            for (int m = 0; m < M; ++m) {
                const int c = l + 8 * m;
                if (c > i)
                    continue;
                if (c == j) {
                    for (int k = 0; k <= CX; ++k)
                        g[m].part[k] = pair_neg(lij.part[k]);
                } else {
                    Entry<CX> v = (c < j) ? row_of_pivot[buf][c] : column[buf][c];
                    if (CX == 1 && c > j)
                        v.part[CX] = pair_neg(v.part[CX]);
                    entry_sub_prod<CX>(g[m], lij, v);
                }
            }
        }
    }
}






template <int CX>
__global__ void dd_gemm_kernel(int nrow, int ncol, int K,
                               const double *a_hi, const double *a_lo, i64 a_row, i64 a_inner,
                               const double *b_hi, const double *b_lo, i64 b_row, i64 b_inner,
                               int conj_b, double alpha, int beta,
                               double *c_hi, double *c_lo, i64 ld_c, int lower)
{
    constexpr int KT = (CX == 1) ? 8 : 16;
    __shared__ Entry<CX> a_tile[KT][32];
    __shared__ Entry<CX> b_tile[KT][32];

    const int tid = threadIdx.x;
    const int row0 = blockIdx.y * 32;
    const int col0 = blockIdx.x * 32;
    if (lower && col0 > row0 + 31)
        return;
    const int tx = tid % 16;
    const int ty = tid / 16;

    Entry<CX> acc[2][2];
    for (int x = 0; x < 2; ++x)
        for (int y = 0; y < 2; ++y)
            acc[x][y] = entry_zero<CX>();

    for (int kbase = 0; kbase < K; kbase += KT) {
        for (int q = tid; q < 32 * KT; q += 256) {
            const int r = q / KT;
            const int k = q % KT;
            const int kk = kbase + k;
            Entry<CX> a = entry_zero<CX>();
            Entry<CX> b = entry_zero<CX>();
            if (row0 + r < nrow && kk < K)
                a = load_entry<CX>(a_hi, a_lo, (i64)(row0 + r) * a_row + (i64)kk * a_inner);
            if (col0 + r < ncol && kk < K)
                b = load_entry<CX>(b_hi, b_lo, (i64)(col0 + r) * b_row + (i64)kk * b_inner);
            if (CX == 1 && conj_b)
                b.part[CX] = pair_neg(b.part[CX]);
            a_tile[k][r] = a;
            b_tile[k][r] = b;
        }
        __syncthreads();
        for (int k = 0; k < KT; ++k)
            for (int x = 0; x < 2; ++x) {
                const Entry<CX> a = a_tile[k][ty + 16 * x];
                for (int y = 0; y < 2; ++y)
                    entry_add_prod<CX>(acc[x][y], a, b_tile[k][tx + 16 * y]);
            }
        for (int x = 0; x < 2; ++x)
            for (int y = 0; y < 2; ++y)
                renormalise<CX>(acc[x][y]);
        __syncthreads();
    }

    for (int x = 0; x < 2; ++x)
        for (int y = 0; y < 2; ++y) {
            const int i = row0 + ty + 16 * x;
            const int j = col0 + tx + 16 * y;
            if (i >= nrow || j >= ncol)
                continue;
            const i64 at = (i64)i * ld_c + j;
            Entry<CX> o = beta ? load_entry<CX>(c_hi, c_lo, at) : entry_zero<CX>();
            for (int c = 0; c <= CX; ++c) {
                const DPair w = acc[x][y].part[c];
                double s, e;
                sum_exact(o.part[c].hi, mul_rn(alpha, w.hi), s, e);
                e = add_rn(e, add_rn(o.part[c].lo, mul_rn(alpha, w.lo)));
                sum_exact(s, e, o.part[c].hi, o.part[c].lo);
            }
            store_entry<CX>(c_hi, c_lo, at, o);
        }
}

template <int CX>
static void dd_gemm(int nrow, int ncol, int K,
                    const double *a_hi, const double *a_lo, i64 a_row, i64 a_inner,
                    const double *b_hi, const double *b_lo, i64 b_row, i64 b_inner,
                    int conj_b, double alpha, int beta,
                    double *c_hi, double *c_lo, i64 ld_c, int lower, cudaStream_t stream)
{
    const dim3 grid((ncol + 31) / 32, (nrow + 31) / 32);
    dd_gemm_kernel<CX><<<grid, 256, 0, stream>>>(nrow, ncol, K, a_hi, a_lo, a_row, a_inner,
                                                 b_hi, b_lo, b_row, b_inner, conj_b, alpha, beta,
                                                 c_hi, c_lo, ld_c, lower);
}





template <int CX>
static void cholesky_candidate(double *g_hi, double *g_lo, i64 ld_g, int n,
                               double *l_hi, double *l_lo, i64 ld_l,
                               double *t_hi, double *t_lo, i64 ld_t,
                               double threshold, int first_index, int *n_raised,
                               int *raised_index, double *raised_amount, int max_raised,
                               cudaStream_t stream)
{
    constexpr int NB = (CX == 1) ? 32 : 64;

    auto at = [](i64 ld, int r, int c) { return ((i64)r * ld + c) * (CX + 1); };

    for (int b = 0; b < n; b += NB) {
        const int w = min(NB, n - b);
        const int e = b + w;
        const int rest = n - e;

        cholesky_block_kernel<CX, NB><<<1, NB * 8, 0, stream>>>(
            g_hi + at(ld_g, b, b), g_lo + at(ld_g, b, b), ld_g, w,
            l_hi + at(ld_l, b, b), l_lo + at(ld_l, b, b), ld_l,
            t_hi + at(ld_t, b, b), t_lo + at(ld_t, b, b), ld_t,
            threshold, first_index + b, n_raised, raised_index, raised_amount, max_raised);

        if (b > 0)
            dd_gemm<CX>(w, b, w,
                        t_hi + at(ld_t, b, b), t_lo + at(ld_t, b, b), ld_t, 1,
                        g_hi + at(ld_g, b, 0), g_lo + at(ld_g, b, 0), 1, ld_g,
                        0, 1.0, 0,
                        t_hi + at(ld_t, b, 0), t_lo + at(ld_t, b, 0), ld_t, 0, stream);

        if (rest > 0) {
            dd_gemm<CX>(rest, w, w,
                        g_hi + at(ld_g, e, b), g_lo + at(ld_g, e, b), ld_g, 1,
                        t_hi + at(ld_t, b, b), t_lo + at(ld_t, b, b), ld_t, 1,
                        1, 1.0, 0,
                        l_hi + at(ld_l, e, b), l_lo + at(ld_l, e, b), ld_l, 0, stream);
            dd_gemm<CX>(rest, rest, w,
                        l_hi + at(ld_l, e, b), l_lo + at(ld_l, e, b), ld_l, 1,
                        l_hi + at(ld_l, e, b), l_lo + at(ld_l, e, b), ld_l, 1,
                        1, -1.0, 1,
                        g_hi + at(ld_g, e, e), g_lo + at(ld_g, e, e), ld_g, 1, stream);
            if (b > 0)
                dd_gemm<CX>(rest, b, w,
                            l_hi + at(ld_l, e, b), l_lo + at(ld_l, e, b), ld_l, 1,
                            t_hi + at(ld_t, b, 0), t_lo + at(ld_t, b, 0), 1, ld_t,
                            0, -1.0, 1,
                            g_hi + at(ld_g, e, 0), g_lo + at(ld_g, e, 0), ld_g, 0, stream);
            dd_gemm<CX>(rest, w, w,
                        l_hi + at(ld_l, e, b), l_lo + at(ld_l, e, b), ld_l, 1,
                        t_hi + at(ld_t, b, b), t_lo + at(ld_t, b, b), 1, ld_t,
                        0, -1.0, 0,
                        g_hi + at(ld_g, e, b), g_lo + at(ld_g, e, b), ld_g, 0, stream);
        }
    }
}

extern "C" int fk_cholesky_candidate(int cx, double *g_hi, double *g_lo, i64 ld_g, int n,
                                     double *l_hi, double *l_lo, i64 ld_l,
                                     double *t_hi, double *t_lo, i64 ld_t,
                                     double threshold, int first_index, int *n_raised,
                                     int *raised_index, double *raised_amount, int max_raised,
                                     cudaStream_t stream)
{
    if (cx)
        cholesky_candidate<1>(g_hi, g_lo, ld_g, n, l_hi, l_lo, ld_l, t_hi, t_lo, ld_t, threshold,
                              first_index, n_raised, raised_index, raised_amount, max_raised, stream);
    else
        cholesky_candidate<0>(g_hi, g_lo, ld_g, n, l_hi, l_lo, ld_l, t_hi, t_lo, ld_t, threshold,
                              first_index, n_raised, raised_index, raised_amount, max_raised, stream);
    RETURN_LAUNCH_STATUS;
}








template <int CX>
__global__ void abs_sums_kernel(const double *hi, const double *lo, i64 ld, int nrow, int ncol,
                                const double *row_w, const double *col_w, int lower, int dshift,
                                double *part_r, double *part_c)
{
    __shared__ double warp_part[64][8];

    const int tid = threadIdx.x;
    const int j = blockIdx.x * 256 + tid;
    const int row0 = blockIdx.y * 64;
    const bool skip = lower && (unsigned)(blockIdx.x * 256) > (unsigned)(row0 + 63 + dshift);
    double col = 0.0;
    const double wj = (j < ncol) ? (col_w ? col_w[j] : 1.0) : 0.0;

    if (!skip) {
        const int i_end = min(nrow, row0 + 64);
        for (int i = row0; i < i_end; ++i) {
            double a = 0.0;
            if (j < ncol && !(lower && j > i + dshift)) {
                const i64 at = ((i64)i * ld + j) * (CX + 1);
                a = fabs(hi[at]);
                if (CX == 1)
                    a = add_ru(a, fabs(hi[at + 1]));
                if (lo) {
                    a = add_ru(a, fabs(lo[at]));
                    if (CX == 1)
                        a = add_ru(a, fabs(lo[at + 1]));
                }
            }
            if (!(lower && j == i + dshift))
                col = fma_ru(a, row_w ? row_w[i] : 1.0, col);
            const double s = warp_sum_ru(mul_ru(a, wj));
            if (tid % 32 == 0)
                warp_part[i - row0][tid / 32] = s;
        }
    }
    __syncthreads();

    if (tid < 64 && row0 + tid < nrow) {
        double s = 0.0;
        if (!skip)
            for (int w = 0; w < 8; ++w)
                s = add_ru(s, warp_part[tid][w]);
        part_r[(i64)blockIdx.x * nrow + row0 + tid] = s;
    }
    if (j < ncol)
        part_c[(i64)blockIdx.y * ncol + j] = col;
}


__global__ void sum_parts_ru_kernel(const double *part, int n_part, int length, double *out)
{
    const int q = blockIdx.x * 128 + threadIdx.x;
    if (q >= length)
        return;
    double s = out[q];
    for (int a = 0; a < n_part; ++a)
        s = add_ru(s, part[(i64)a * length + q]);
    out[q] = s;
}

extern "C" int fk_abs_sums(int cx, const double *hi, const double *lo, i64 ld, int nrow, int ncol,
                           const double *row_w, const double *col_w, double *row_sums,
                           double *col_sums, int lower, int dshift, double *work,
                           cudaStream_t stream)
{
    const int gx = (ncol + 255) / 256;
    const int gy = (nrow + 63) / 64;
    double *part_r = work;
    double *part_c = work + (i64)gx * nrow;
    const dim3 grid(gx, gy);
    if (cx)
        abs_sums_kernel<1><<<grid, 256, 0, stream>>>(hi, lo, ld, nrow, ncol, row_w, col_w, lower,
                                                     dshift, part_r, part_c);
    else
        abs_sums_kernel<0><<<grid, 256, 0, stream>>>(hi, lo, ld, nrow, ncol, row_w, col_w, lower,
                                                     dshift, part_r, part_c);
    sum_parts_ru_kernel<<<(nrow + 127) / 128, 128, 0, stream>>>(part_r, gx, nrow, row_sums);
    sum_parts_ru_kernel<<<(ncol + 127) / 128, 128, 0, stream>>>(part_c, gy, ncol, col_sums);
    RETURN_LAUNCH_STATUS;
}





__global__ void diag_add_kernel(double *hi, double *lo, i64 ld, int n, const double *v,
                                double v_const, double sgn)
{
    const int i = blockIdx.x * 128 + threadIdx.x;
    if (i >= n)
        return;
    const i64 at = (i64)i * ld;
    const double h = hi[at];
    double l = lo[at];
    const double x = mul_rn(sgn, v ? v[i] : v_const);
    double s, e;
    sum_exact(h, x, s, e);
    l = add_rd(l, e);
    sum_exact(s, l, hi[at], lo[at]);
}

extern "C" int fk_diag_add(double *hi, double *lo, i64 ld, int n, const double *v, double v_const,
                           double sgn, cudaStream_t stream)
{
    diag_add_kernel<<<(n + 127) / 128, 128, 0, stream>>>(hi, lo, ld, n, v, v_const, sgn);
    RETURN_LAUNCH_STATUS;
}






template <int CX>
__global__ void extend_add_kernel(const double *s_hi, const double *s_lo, i64 ld_s, int n,
                                  const int *ix, const int *ex, double *d_hi, double *d_lo,
                                  i64 ld_d)
{
    const int i = blockIdx.y;
    const int j = blockIdx.x * 128 + threadIdx.x;
    if (j > i)
        return;
    const int a = ix[i];
    const int b = ix[j];
    const double f_i = ex ? pow2i(ex[i]) : 1.0;
    const double f_j = ex ? pow2i(ex[j]) : 1.0;
    const i64 dst = ((a >= b) ? (i64)a * ld_d + b : (i64)b * ld_d + a) * (CX + 1);
    const i64 src = ((i64)i * ld_s + j) * (CX + 1);
    for (int c = 0; c <= CX; ++c) {
        const double sgn = (c == 1 && a < b) ? -f_i : f_i;
        const double x = mul_rn(mul_rn(s_hi[src + c], sgn), f_j);
        const double y = s_lo ? mul_rn(mul_rn(s_lo[src + c], sgn), f_j) : 0.0;
        double s, e, t, u;
        sum_exact(d_hi[dst + c], x, s, e);
        sum_exact(d_lo[dst + c], y, t, u);
        e = add_rn(e, t);
        sum_exact(s, e, s, e);
        e = add_rn(e, u);
        sum_exact(s, e, d_hi[dst + c], d_lo[dst + c]);
    }
}

extern "C" int fk_extend_add(int cx, const double *s_hi, const double *s_lo, i64 ld_s, int n,
                             const int *ix, const int *ex, double *d_hi, double *d_lo, i64 ld_d,
                             cudaStream_t stream)
{
    if (n > 65535)
        return 2;
    const dim3 grid((n + 127) / 128, n);
    if (cx)
        extend_add_kernel<1><<<grid, 128, 0, stream>>>(s_hi, s_lo, ld_s, n, ix, ex, d_hi, d_lo, ld_d);
    else
        extend_add_kernel<0><<<grid, 128, 0, stream>>>(s_hi, s_lo, ld_s, n, ix, ex, d_hi, d_lo, ld_d);
    RETURN_LAUNCH_STATUS;
}






template <int CX>
__global__ void scale_pow2_kernel(double *hi, double *lo, i64 ld, int nrow, int ncol,
                                  const int *e_row, const int *e_col, int lower, int *fault,
                                  int strict)
{
    const int row = blockIdx.y;
    const int col = blockIdx.x * 256 + threadIdx.x;
    if (col >= ncol || (lower && col > row))
        return;
    const int E = (e_row ? e_row[row] : 0) + (e_col ? e_col[col] : 0);
    if (E > 900 || E < -900) {
        atomicOr(fault, 4);
        return;
    }
    const double f = pow2i(E);
    const double g = pow2i(-E);
    const bool refuse_tiny = strict || E < -400;
    const i64 at = ((i64)row * ld + col) * (CX + 1);
    for (int c = 0; c <= CX; ++c) {
        double x = hi[at + c];
        double y = mul_rn(x, f);
        const bool lost = mul_rn(y, g) != x && (refuse_tiny || fabs(y) > 1e-290);
        if (!(fabs(y) < 1e300) || lost)
            atomicOr(fault, 4);
        hi[at + c] = y;
        if (lo) {
            x = lo[at + c];
            y = mul_rn(x, f);
            if (mul_rn(y, g) != x && (refuse_tiny || fabs(y) > 1e-290))
                atomicOr(fault, 4);
            lo[at + c] = y;
        }
    }
}

extern "C" int fk_scale_pow2(int cx, double *hi, double *lo, i64 ld, int nrow, int ncol,
                             const int *e_row, const int *e_col, int lower, int *fault, int strict,
                             cudaStream_t stream)
{
    if (nrow > 65535)
        return 2;
    const dim3 grid((ncol + 255) / 256, nrow);
    if (cx)
        scale_pow2_kernel<1><<<grid, 256, 0, stream>>>(hi, lo, ld, nrow, ncol, e_row, e_col, lower,
                                                       fault, strict);
    else
        scale_pow2_kernel<0><<<grid, 256, 0, stream>>>(hi, lo, ld, nrow, ncol, e_row, e_col, lower,
                                                       fault, strict);
    RETURN_LAUNCH_STATUS;
}





template <int CX>
__global__ void matvec_rows_kernel(const double *hi, const double *lo, i64 ld, int nrow, int ncol,
                                   int dshift, const double *v_hi, const double *v_lo,
                                   double *y_hi, double *y_lo, double sgn)
{
    const int warp = threadIdx.x / 32;
    const int lane = threadIdx.x % 32;
    const int i = blockIdx.x * 8 + warp;
    if (i >= nrow)
        return;
    const int end = min(ncol, i + dshift + 1);

    Entry<CX> s = entry_zero<CX>();
    int n = 0;
    for (int j = lane; j < end; j += 32) {
        entry_add_prod<CX>(s, load_entry<CX>(hi, lo, (i64)i * ld + j), load_entry<CX>(v_hi, v_lo, j));
        if (++n % 16 == 0)
            renormalise<CX>(s);
    }
    for (int c = 0; c <= CX; ++c) {
        for (int stride = 16; stride >= 1; stride >>= 1) {
            const DPair other = DPair{__shfl_xor_sync(0xffffffffu, s.part[c].hi, stride),
                                      __shfl_xor_sync(0xffffffffu, s.part[c].lo, stride)};
            pair_accumulate(s.part[c], other);
        }
        if (lane == 0) {
            const i64 q = (i64)i * (CX + 1) + c;
            DPair y = DPair{y_hi[q], y_lo[q]};
            pair_accumulate(y, DPair{mul_rn(sgn, s.part[c].hi), mul_rn(sgn, s.part[c].lo)});
            y_hi[q] = y.hi;
            y_lo[q] = y.lo;
        }
    }
}



template <int CX>
__global__ void matvec_cols_kernel(const double *hi, const double *lo, i64 ld, int nrow, int ncol,
                                   int dshift, const double *v_hi, const double *v_lo,
                                   double *w_hi, double *w_lo)
{
    const int j = blockIdx.x * 128 + threadIdx.x;
    if (j >= ncol)
        return;
    const int row0 = blockIdx.y * 256;
    const int i_end = min(nrow, row0 + 256);

    Entry<CX> s = entry_zero<CX>();
    for (int i = max(row0, j + dshift); i < i_end; ++i) {
        Entry<CX> a = load_entry<CX>(hi, lo, (i64)i * ld + j);
        if (CX == 1)
            a.part[CX] = pair_neg(a.part[CX]);
        entry_add_prod<CX>(s, a, load_entry<CX>(v_hi, v_lo, i));
        if (i % 16 == 0)
            renormalise<CX>(s);
    }
    store_entry<CX>(w_hi, w_lo, (i64)blockIdx.y * ncol + j, s);
}


__global__ void matvec_sum_parts_kernel(const double *w_hi, const double *w_lo, int n_part,
                                        i64 length, double *y_hi, double *y_lo, double sgn)
{
    const i64 q = (i64)blockIdx.x * 128 + threadIdx.x;
    if (q >= length)
        return;
    DPair y = DPair{y_hi[q], y_lo[q]};
    for (int a = 0; a < n_part; ++a)
        pair_accumulate(y, DPair{mul_rn(sgn, w_hi[a * length + q]), mul_rn(sgn, w_lo[a * length + q])});
    y_hi[q] = y.hi;
    y_lo[q] = y.lo;
}

template <int CX>
static void matvec_check(int adjoint, const double *hi, const double *lo, i64 ld, int nrow,
                         int ncol, int dshift, const double *v_hi, const double *v_lo,
                         double *y_hi, double *y_lo, double sgn, double *w_hi, double *w_lo,
                         cudaStream_t stream)
{
    if (!adjoint) {
        matvec_rows_kernel<CX><<<(nrow + 7) / 8, 256, 0, stream>>>(hi, lo, ld, nrow, ncol, dshift,
                                                                   v_hi, v_lo, y_hi, y_lo, sgn);
        return;
    }
    const dim3 grid((ncol + 127) / 128, (nrow + 255) / 256);
    matvec_cols_kernel<CX><<<grid, 128, 0, stream>>>(hi, lo, ld, nrow, ncol, dshift, v_hi, v_lo,
                                                    w_hi, w_lo);
    const i64 length = (i64)ncol * (CX + 1);
    matvec_sum_parts_kernel<<<(unsigned)((length + 127) / 128), 128, 0, stream>>>(
        w_hi, w_lo, grid.y, length, y_hi, y_lo, sgn);
}

extern "C" int fk_matvec_check(int cx, int adjoint, const double *hi, const double *lo, i64 ld,
                               int nrow, int ncol, int dshift, const double *v_hi,
                               const double *v_lo, double *y_hi, double *y_lo, double sgn,
                               double *w_hi, double *w_lo, cudaStream_t stream)
{
    if (cx)
        matvec_check<1>(adjoint, hi, lo, ld, nrow, ncol, dshift, v_hi, v_lo, y_hi, y_lo, sgn,
                        w_hi, w_lo, stream);
    else
        matvec_check<0>(adjoint, hi, lo, ld, nrow, ncol, dshift, v_hi, v_lo, y_hi, y_lo, sgn,
                        w_hi, w_lo, stream);
    RETURN_LAUNCH_STATUS;
}

#endif
