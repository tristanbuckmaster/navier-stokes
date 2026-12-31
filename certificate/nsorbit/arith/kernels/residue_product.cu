









#include "exact_arith.cuh"
#include <cstdio>

#define MAX_MODULI 48
#define MAX_DIGITS 7


struct ModPlan {
    int n_mod, n_chan, n_digits, n_words;
    int modulus[MAX_MODULI];
    unsigned magic[MAX_MODULI];
    int kind[MAX_MODULI];
    int chan0[MAX_MODULI];
    unsigned byte_w[MAX_MODULI][4];
    unsigned byte_w_j[MAX_MODULI][4];
    unsigned off_re[MAX_MODULI], off_plus[MAX_MODULI], off_minus[MAX_MODULI];
    double crt_re[MAX_MODULI][MAX_DIGITS];
    double crt_im[MAX_MODULI][MAX_DIGITS];
    double prod_digits[MAX_DIGITS];
    double quot1, quot2, quot3;
};

#define RETURN_LAUNCH_STATUS                                                        \
    do {                                                                            \
        const cudaError_t launch_error = cudaGetLastError();                        \
        if (launch_error != cudaSuccess) {                                          \
            fprintf(stderr, "kernel launch failed: %s\n",                           \
                    cudaGetErrorString(launch_error));                              \
            return 1;                                                               \
        }                                                                           \
        return 0;                                                                   \
    } while (0)






INLINE u128 nearest_int128(double x, double f, double &rest, double &y)
{
    const double q = mul_rn(x, f);
    y = rint(q);
    rest = sub_rn(q, y);
    if (fabs(q) < 0x1p-400 && x != 0.0)
        rest = 0x1p-400;

    const double y1 = rint(mul_rn(y, 0x1p-63));
    const double y0 = fma_rn(-y1, 0x1p63, y);
    return ((u128)(__int128)__double2ll_rn(y1) << 63) + (u128)(__int128)__double2ll_rn(y0);
}


INLINE unsigned centred_mod(unsigned x, unsigned p, unsigned magic)
{
    return x - __umulhi(x, magic) * p - p / 2;
}


INLINE unsigned pack_bytes(const unsigned (&r)[4])
{
    return (r[0] & 0xffu) | ((r[1] & 0xffu) << 8) | ((r[2] & 0xffu) << 16) | (r[3] << 24);
}


template <int W>
INLINE unsigned dot_bytes(const unsigned (&x)[W], const unsigned *w, unsigned acc)
{
    for (int t = 0; t < W; ++t)
        acc = __dp4a(x[t], w[t], acc);
    return acc;
}



template <int CX, int W, int E>
INLINE void emit_residues(const unsigned (&words)[E][CX + 1][W], const ModPlan &basis,
                          unsigned *out, i64 chan_stride)
{
    static_assert(E == 4, "four residues fill one channel word");
    for (int m = 0; m < basis.n_mod; ++m) {
        const unsigned p = basis.modulus[m];
        const unsigned magic = basis.magic[m];
        unsigned *channel = out + (i64)basis.chan0[m] * chan_stride;
        unsigned x[E], y[E], z[E];
        if constexpr (CX == 0) {
            for (int e = 0; e < E; ++e)
                x[e] = centred_mod(dot_bytes<W>(words[e][0], basis.byte_w[m], basis.off_re[m]), p, magic);
            channel[0] = pack_bytes(x);
        } else if (basis.kind[m] == 1) {

            for (int e = 0; e < E; ++e) {
                const unsigned re = dot_bytes<W>(words[e][0], basis.byte_w[m], 0u);
                const unsigned im = dot_bytes<W>(words[e][1], basis.byte_w_j[m], 0u);
                x[e] = centred_mod(re + im + basis.off_plus[m], p, magic);
                y[e] = centred_mod(re - im + basis.off_minus[m], p, magic);
            }
            channel[0] = pack_bytes(x);
            channel[chan_stride] = pack_bytes(y);
        } else {

            for (int e = 0; e < E; ++e) {
                const unsigned re = dot_bytes<W>(words[e][0], basis.byte_w[m], 0u);
                const unsigned im = dot_bytes<W>(words[e][1], basis.byte_w[m], 0u);
                x[e] = centred_mod(re + basis.off_re[m], p, magic);
                y[e] = centred_mod(im + basis.off_re[m], p, magic);
                z[e] = centred_mod(re + im + basis.off_plus[m], p, magic);
            }
            channel[0] = pack_bytes(x);
            channel[chan_stride] = pack_bytes(y);
            channel[2 * chan_stride] = pack_bytes(z);
        }
    }
}





INLINE double u32_to_double(unsigned c)
{
    return sub_rn(__hiloint2double(0x43300000, (int)c), 0x1p52);
}


INLINE void push_triple(double x, double &h, double &m, double &r)
{
    double e, e2;
    sum_exact(h, x, h, e);
    sum_exact(m, e, m, e2);
    r = add_rn(r, e2);
}



template <int L, int CX, int V>
INLINE void accumulate_digits(double (&digits)[V][CX + 1][L], const unsigned char *p,
                              i64 chan_stride, const ModPlan &basis)
{
    for (int m = 0; m < basis.n_mod; ++m) {
        const unsigned char *b = p + (i64)basis.chan0[m] * chan_stride;
        if constexpr (CX == 0) {
            const unsigned word = *(const unsigned *)b;
            for (int v = 0; v < V; ++v) {
                const double c = u32_to_double((word >> (8 * v)) & 0xffu);
                for (int l = 0; l < L; ++l)
                    digits[v][0][l] = fma_rn(c, basis.crt_re[m][l], digits[v][0][l]);
            }
        } else {
            static_assert(V == 2, "two complex entries per 16-bit channel word");
            const unsigned q = basis.modulus[m];
            const bool three = basis.kind[m] == 2;
            const unsigned u0 = *(const unsigned short *)b;
            const unsigned u1 = *(const unsigned short *)(b + chan_stride);
            const unsigned u2 = three ? *(const unsigned short *)(b + 2 * chan_stride) : 0u;
            for (int v = 0; v < V; ++v) {
                const unsigned r0 = (u0 >> (8 * v)) & 0xffu;
                const unsigned r1 = (u1 >> (8 * v)) & 0xffu;
                const unsigned r2 = (u2 >> (8 * v)) & 0xffu;
                const unsigned re = three ? r0 + q - r1 : r0 + r1;
                const unsigned im = three ? r2 + 2 * q - r0 - r1 : r0 + q - r1;
                const double c_re = u32_to_double(re);
                const double c_im = u32_to_double(im);
                for (int l = 0; l < L; ++l) {
                    digits[v][0][l] = fma_rn(c_re, basis.crt_re[m][l], digits[v][0][l]);
                    digits[v][1][l] = fma_rn(c_im, basis.crt_im[m][l], digits[v][1][l]);
                }
            }
        }
    }
}




template <int L>
INLINE int crt_finish(double *a, const ModPlan &basis, double bound, double sc1, double sc2,
                      double c_hi, double c_lo, double &out_hi, double &out_lo, double &out_3)
{
    double below = 0.0;
    if constexpr (L > 2)
        below = mul_rn(a[L - 3], basis.quot3);
    const double q = rint(fma_rn(a[L - 1], basis.quot1, fma_rn(a[L - 2], basis.quot2, below)));
    int fail = !(fabs(q) < 32768.0);
    for (int l = 0; l < L; ++l)
        a[l] = fma_rn(-q, basis.prod_digits[l], a[l]);

    for (int l = 0; l < L - 1; ++l) {
        const double carry = rint(mul_rn(a[l], 0x1p-38));
        a[l] = fma_rn(-carry, 0x1p38, a[l]);
        a[l + 1] = add_rn(a[l + 1], carry);
    }
    double h = mul_rn(a[L - 1], pow2i(38 * (L - 1)));
    double m = 0.0, r = 0.0;
    for (int l = L - 2; l >= 0; --l)
        push_triple(mul_rn(a[l], pow2i(38 * l)), h, m, r);
    fail |= !(fabs(h) <= bound);
    h = mul_rn(mul_rn(h, sc1), sc2);
    m = mul_rn(mul_rn(m, sc1), sc2);
    r = mul_rn(mul_rn(r, sc1), sc2);
    push_triple(c_hi, h, m, r);
    push_triple(c_lo, h, m, r);
    double t1, t2, lo;
    sum_exact(m, r, m, t1);
    sum_exact(h, m, h, t2);
    sum_exact(t2, t1, lo, out_3);
    sum_exact(h, lo, out_hi, out_lo);
    return fail;
}





INLINE double row_square_sum(const double *hi, const double *lo, int n_vals, int shift,
                             const int *inner_exp, int inner_sign, int first, int step)
{
    double sq = 0.0;
    for (int a = first; a < n_vals; a += step) {
        double size = fabs(hi[a]);
        if (lo)
            size = add_ru(size, fabs(lo[a]));
        if (inner_exp)
            size = mul_ru(size, pow2i(inner_sign * inner_exp[a >> shift]));
        sq = fma_ru(size, size, sq);
    }
    return sq;
}



INLINE void store_row_norm(double sq, int i, double *norm, int bits, int *row_exp, int *fault)
{
    const double nrm = __dsqrt_ru(sq);
    norm[i] = nrm;
    const bool moderate = nrm < 1e105;
    if (!moderate)
        atomicOr(fault, 1);
    if (row_exp) {
        int s = bits;
        if (nrm > 0.0 && moderate) {
            const double w = mul_ru(nrm, 1.0 + 0x1p-10);
            const int e = (int)((__double_as_longlong(w) >> 52) & 0x7ff);
            s = bits - max(-340, e - 1022);
        }
        row_exp[i] = s;
    }
}


__global__ void row_norms_by_warp(const double *hi, const double *lo, i64 ld, int n_rows, int n_vals,
                                  int shift, const int *inner_exp, int inner_sign, double *norm,
                                  int bits, int *row_exp, int *fault)
{
    const int i = blockIdx.x * 4 + threadIdx.x / 32;
    const int lane = threadIdx.x % 32;
    if (i >= n_rows)
        return;
    const i64 row = (i64)i * ld;
    double sq = row_square_sum(hi + row, lo ? lo + row : nullptr, n_vals, shift, inner_exp,
                               inner_sign, lane, 32);
    sq = warp_sum_ru(sq);
    if (lane == 0)
        store_row_norm(sq, i, norm, bits, row_exp, fault);
}


__global__ void row_norms_by_block(const double *hi, const double *lo, i64 ld, int n_vals,
                                   int shift, const int *inner_exp, int inner_sign, double *norm,
                                   int bits, int *row_exp, int *fault)
{
    __shared__ double per_warp[32];
    const int i = blockIdx.x;
    const i64 row = (i64)i * ld;
    double sq = row_square_sum(hi + row, lo ? lo + row : nullptr, n_vals, shift, inner_exp,
                               inner_sign, threadIdx.x, 256);
    sq = block_sum_ru(sq, per_warp);
    if (threadIdx.x == 0)
        store_row_norm(sq, i, norm, bits, row_exp, fault);
}


__global__ void row_rests(const double *partial, int n_part, int n_rows, const double *norm,
                          const int *row_exp, int bits, double *rest, double *int_norm, int *fault)
{
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= n_rows)
        return;
    double rho = 0.0;
    for (int k = 0; k < n_part; ++k)
        rho = add_ru(rho, partial[(i64)i * n_part + k]);
    if (rho > 0.0 || norm[i] > 0.0)
        rho = add_ru(__dsqrt_ru(rho), rho > 0.0 ? 0x1p-500 : 0.0);
    const int s = row_exp[i];
    if (s > 480 || s < -480) {
        atomicOr(fault, 4);
        return;
    }
    const double n = add_ru(mul_ru(norm[i], pow2i(s)), rho);
    int_norm[i] = n;
    rest[i] = mul_ru(rho, pow2i(-s));
    if (!(n <= pow2i(bits)))
        atomicOr(fault, 4);
}

struct RowIntegerArgs {
    double *hi, *lo;
    i64 ld;
    int n_rows, n_inner, inner_padded;
    const int *row_exp, *inner_exp;
    int inner_sign, conj, quantise;
    signed char *out;
    i64 chan_stride;
    double *partial;
    int no_channels;
};



template <int W, int CX>
__global__ void row_integers(const RowIntegerArgs g, const __grid_constant__ ModPlan basis)
{
    const int i = blockIdx.x * 4 + threadIdx.x / 32;
    const int lane = threadIdx.x % 32;
    if (i >= g.n_rows)
        return;
    const int s = g.row_exp[i];
    double rest_sq = 0.0;
    for (int seg = 0; seg < 4; ++seg) {
        const int a0 = ((blockIdx.y * 4 + seg) * 32 + lane) * 4;
        if (a0 >= g.inner_padded)
            break;
        unsigned words[4][CX + 1][W];
        for (int e = 0; e < 4; ++e) {
            const int a = a0 + e;
            for (int c = 0; c <= CX; ++c) {
                u128 v = 0;
                if (a < g.n_inner) {
                    const int ex = s + (g.inner_exp ? g.inner_sign * g.inner_exp[a] : 0);
                    const double scale = pow2i(ex);
                    const double inv_scale = pow2i(-ex);
                    const i64 at = (i64)i * g.ld + (i64)a * (CX + 1) + c;
                    double rest_hi, int_hi, rest_lo = 0.0;
                    v = nearest_int128(g.hi[at], scale, rest_hi, int_hi);
                    if (g.lo) {
                        double int_lo;
                        v += nearest_int128(g.lo[at], scale, rest_lo, int_lo);
                        if (g.quantise)
                            g.lo[at] = mul_rn(int_lo, inv_scale);
                    }
                    if (g.quantise)
                        g.hi[at] = mul_rn(int_hi, inv_scale);
                    const double r = add_ru(fabs(rest_hi), fabs(rest_lo));
                    rest_sq = fma_ru(r, r, rest_sq);
                    if (c == 1 && g.conj)
                        v = -v;
                }
                v += (u128)1 << (32 * W - 1);
                for (int t = 0; t < W; ++t)
                    words[e][c][t] = (unsigned)(v >> (32 * t));
            }
        }
        if (!g.no_channels)
            emit_residues<CX, W, 4>(words, basis,
                                    (unsigned *)(g.out + (i64)i * g.inner_padded + a0),
                                    g.chan_stride / 4);
    }
    rest_sq = warp_sum_ru(rest_sq);
    if (lane == 0)
        g.partial[(i64)i * gridDim.y + blockIdx.y] = rest_sq;
}

struct CrtArgs {
    const unsigned char *res;
    i64 chan_stride;
    int cols_padded, n_rows, n_cols;
    const int *row_exp, *col_exp;
    const double *int_norm_a, *int_norm_b;
    double alpha;
    const double *c_hi, *c_lo;
    i64 ld_c;
    double *o_hi, *o_lo, *o_3;
    i64 ld_o;
    int lower, row_off, col_off;
    int *fault;
};


template <int L, int CX>
__global__ void crt_entries(const CrtArgs g, const __grid_constant__ ModPlan basis)
{
    constexpr int PER = CX ? 2 : 4;
    const i64 groups = (g.n_cols + PER - 1) / PER;
    const i64 k = (i64)blockIdx.x * blockDim.x + threadIdx.x;
    const i64 i = k / groups;
    const i64 j0 = (k % groups) * PER;
    if (i >= g.n_rows || j0 >= g.n_cols || (g.lower && j0 + g.col_off > i + g.row_off))
        return;
    double digits[PER][CX + 1][L];
    for (int v = 0; v < PER; ++v)
        for (int c = 0; c <= CX; ++c)
            for (int l = 0; l < L; ++l)
                digits[v][c][l] = 0.0;
    accumulate_digits<L, CX, PER>(digits, g.res + i * g.cols_padded + j0, g.chan_stride, basis);
    const double sc1 = mul_rn(g.alpha, pow2i(-g.row_exp[i]));
    const double na = g.int_norm_a[i];
    int fail = 0;
    for (int v = 0; v < PER; ++v) {
        const i64 j = j0 + v;
        if (j >= g.n_cols || (g.lower && j + g.col_off > i + g.row_off))
            continue;
        const double sc2 = pow2i(-g.col_exp[j]);
        const double bound = mul_ru(mul_ru(na, g.int_norm_b[j]), 1.0 + 0x1p-40);
        for (int c = 0; c <= CX; ++c) {
            const i64 in_at = i * g.ld_c + j * (CX + 1) + c;
            const i64 out_at = i * g.ld_o + j * (CX + 1) + c;
            double x, y, z;
            fail |= crt_finish<L>(digits[v][c], basis, bound, sc1, sc2,
                                  g.c_hi ? g.c_hi[in_at] : 0.0, g.c_lo ? g.c_lo[in_at] : 0.0,
                                  x, y, z);
            g.o_hi[out_at] = x;
            if (g.o_lo)
                g.o_lo[out_at] = y;
            if (g.o_3)
                g.o_3[out_at] = z;
        }
    }
    if (fail)
        atomicOr(g.fault, 2);
}




template <int W>
static void launch_row_integers(int cx, dim3 grid, cudaStream_t stream, const RowIntegerArgs &g,
                                const ModPlan &basis)
{
    if (cx)
        row_integers<W, 1><<<grid, 128, 0, stream>>>(g, basis);
    else
        row_integers<W, 0><<<grid, 128, 0, stream>>>(g, basis);
}

template <int L>
static void launch_reconstruct(int cx, unsigned blocks, cudaStream_t stream, const CrtArgs &g,
                               const ModPlan &basis)
{
    if (cx)
        crt_entries<L, 1><<<blocks, 128, 0, stream>>>(g, basis);
    else
        crt_entries<L, 0><<<blocks, 128, 0, stream>>>(g, basis);
}

extern "C" {

int rp_plan_bytes(void)
{
    return (int)sizeof(ModPlan);
}

int rp_row_norms(const double *hi, const double *lo, i64 ld, int n_rows, int n_vals, int shift,
                 const int *inner_exp, int inner_sign, double *norm, int bits, int *row_exp,
                 int *fault, cudaStream_t stream)
{
    if (n_vals <= 2048)
        row_norms_by_warp<<<(n_rows + 3) / 4, 128, 0, stream>>>(
            hi, lo, ld, n_rows, n_vals, shift, inner_exp, inner_sign, norm, bits, row_exp, fault);
    else
        row_norms_by_block<<<n_rows, 256, 0, stream>>>(
            hi, lo, ld, n_vals, shift, inner_exp, inner_sign, norm, bits, row_exp, fault);
    RETURN_LAUNCH_STATUS;
}

int rp_row_rests(const double *partial, int n_part, int n_rows, const double *norm,
                 const int *row_exp, int bits, double *rest, double *int_norm, int *fault,
                 cudaStream_t stream)
{
    row_rests<<<(n_rows + 127) / 128, 128, 0, stream>>>(partial, n_part, n_rows, norm, row_exp,
                                                        bits, rest, int_norm, fault);
    RETURN_LAUNCH_STATUS;
}

int rp_residues(double *hi, double *lo, i64 ld, int n_rows, int n_inner, int inner_padded,
                const int *row_exp, const int *inner_exp, int inner_sign, int cx, int conj,
                int quantise, signed char *out, i64 chan_stride, double *partial, int no_channels,
                const ModPlan *basis, cudaStream_t stream)
{
    const RowIntegerArgs g = {hi, lo, ld, n_rows, n_inner, inner_padded, row_exp, inner_exp,
                              inner_sign, conj, quantise, out, chan_stride, partial, no_channels};
    const dim3 grid((n_rows + 3) / 4, (inner_padded + 511) / 512);
    if (basis->n_words == 2)
        launch_row_integers<2>(cx, grid, stream, g, *basis);
    else if (basis->n_words == 3)
        launch_row_integers<3>(cx, grid, stream, g, *basis);
    else
        launch_row_integers<4>(cx, grid, stream, g, *basis);
    RETURN_LAUNCH_STATUS;
}

int rp_crt(const unsigned char *res, i64 chan_stride, int cols_padded, int n_rows, int n_cols,
           const int *row_exp, const int *col_exp, const double *int_norm_a,
           const double *int_norm_b, double alpha, const double *c_hi, const double *c_lo,
           i64 ld_c, double *o_hi, double *o_lo, double *o_3, i64 ld_o, int lower, int row_off,
           int col_off, int cx, int *fault, const ModPlan *basis, cudaStream_t stream)
{
    const CrtArgs g = {res, chan_stride, cols_padded, n_rows, n_cols, row_exp, col_exp,
                       int_norm_a, int_norm_b, alpha, c_hi, c_lo, ld_c, o_hi, o_lo, o_3, ld_o,
                       lower, row_off, col_off, fault};
    const i64 per = cx ? 2 : 4;
    const i64 threads = (i64)n_rows * ((n_cols + per - 1) / per);
    const unsigned blocks = (unsigned)((threads + 127) / 128);
    switch (basis->n_digits) {
    case 2: launch_reconstruct<2>(cx, blocks, stream, g, *basis); break;
    case 3: launch_reconstruct<3>(cx, blocks, stream, g, *basis); break;
    case 4: launch_reconstruct<4>(cx, blocks, stream, g, *basis); break;
    case 5: launch_reconstruct<5>(cx, blocks, stream, g, *basis); break;
    case 6: launch_reconstruct<6>(cx, blocks, stream, g, *basis); break;
    case 7: launch_reconstruct<7>(cx, blocks, stream, g, *basis); break;
    default: return 3;
    }
    RETURN_LAUNCH_STATUS;
}

}

#include "front_kernels.cuh"
