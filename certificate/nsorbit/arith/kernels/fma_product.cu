















#include <cuda_runtime.h>

typedef long long index_t;


struct RealEntry {
    typedef double value;
    static const int D = 16;
    __device__ static value zero() { return 0.0; }
    __device__ static value load(const double *p, index_t i) { return p[i]; }
    __device__ static void store(double *p, index_t i, value v) { p[i] = v; }
    __device__ static void accumulate(value &z, value x, value y) {
        z = __fma_rn(x, y, z);
    }
};


struct ComplexEntry {
    typedef double2 value;
    static const int D = 8;
    __device__ static value zero() { return make_double2(0.0, 0.0); }
    __device__ static value load(const double *p, index_t i) {
        return make_double2(p[2 * i], p[2 * i + 1]);
    }
    __device__ static void store(double *p, index_t i, value v) {
        p[2 * i] = v.x;
        p[2 * i + 1] = v.y;
    }
    __device__ static void accumulate(value &z, value x, value y) {
        z.x = __fma_rn(x.x, y.x, z.x);
        z.x = __fma_rn(-x.y, y.y, z.x);
        z.y = __fma_rn(x.x, y.y, z.y);
        z.y = __fma_rn(x.y, y.x, z.y);
    }
};







template <class E, int S>
__global__ void __launch_bounds__(256)
piece_chain(const double *A, const double *B, double *Z,
            index_t batch, index_t rows, index_t cols, index_t inner,
            index_t a_batch, index_t a_row, index_t a_inner,
            index_t b_batch, index_t b_inner, index_t b_col,
            index_t pieces, index_t piece_len)
{
    typedef typename E::value value;
    const int D = E::D;
    const int side = 16 * S;
    const int loads_each = D * side / 256;

    __shared__ value sa[D][side + 1];
    __shared__ value sb[D][side + 1];

    const int t = threadIdx.x;
    const int u = t / 16, v = t % 16;

    const index_t col_squares = (cols + side - 1) / side;
    const index_t r0 = (index_t)(blockIdx.x / col_squares) * side;
    const index_t c0 = (index_t)(blockIdx.x % col_squares) * side;
    const index_t b = blockIdx.y / pieces;
    const index_t p = blockIdx.y % pieces;

    const index_t k0 = p * piece_len;
    const index_t k1 = min(k0 + piece_len, inner);
    const index_t steps = (k1 - k0 + D - 1) / D;

    const index_t a_first = b * a_batch, b_first = b * b_batch;

    value next_a[loads_each], next_b[loads_each];


    auto read_step = [&](index_t kb) {
#pragma unroll
        for (int l = 0; l < loads_each; ++l) {
            const int e = t + 256 * l;
            const index_t m = r0 + e / D, ka = kb + e % D;
            next_a[l] = (m < rows && ka < k1)
                ? E::load(A, a_first + m * a_row + ka * a_inner) : E::zero();
            const index_t kq = kb + e / side, n = c0 + e % side;
            next_b[l] = (n < cols && kq < k1)
                ? E::load(B, b_first + kq * b_inner + n * b_col) : E::zero();
        }
    };

    value z[S][S];
#pragma unroll
    for (int i = 0; i < S; ++i)
#pragma unroll
        for (int j = 0; j < S; ++j) z[i][j] = E::zero();

    if (steps > 0) read_step(k0);
    for (index_t s = 0; s < steps; ++s) {
        __syncthreads();
#pragma unroll
        for (int l = 0; l < loads_each; ++l) {
            const int e = t + 256 * l;
            sa[e % D][e / D] = next_a[l];
            sb[e / side][e % side] = next_b[l];
        }
        __syncthreads();
        if (s + 1 < steps) read_step(k0 + (s + 1) * D);

#pragma unroll
        for (int q = 0; q < D; ++q) {
            value x[S], y[S];
#pragma unroll
            for (int i = 0; i < S; ++i) x[i] = sa[q][u + 16 * i];
#pragma unroll
            for (int j = 0; j < S; ++j) y[j] = sb[q][v + 16 * j];
#pragma unroll
            for (int i = 0; i < S; ++i)
#pragma unroll
                for (int j = 0; j < S; ++j) E::accumulate(z[i][j], x[i], y[j]);
        }
    }


    const index_t first = (p * batch + b) * rows;
#pragma unroll
    for (int i = 0; i < S; ++i) {
        const index_t m = r0 + u + 16 * i;
        if (m >= rows) continue;
#pragma unroll
        for (int j = 0; j < S; ++j) {
            const index_t n = c0 + v + 16 * j;
            if (n < cols) E::store(Z, (first + m) * cols + n, z[i][j]);
        }
    }
}


__global__ void __launch_bounds__(256)
sum_of_pieces(const double *P, double *out, index_t len, index_t pieces)
{
    const index_t stride = (index_t)gridDim.x * 256;
    for (index_t i = (index_t)blockIdx.x * 256 + threadIdx.x; i < len; i += stride) {
        double s = P[i];
        for (index_t p = 1; p < pieces; ++p) s = __dadd_rn(s, P[p * len + i]);
        out[i] = s;
    }
}

template <class E, int S>
static void launch_pieces(cudaStream_t stream, const double *A, const double *B, double *Z,
                          index_t batch, index_t rows, index_t cols, index_t inner,
                          index_t a_batch, index_t a_row, index_t a_inner,
                          index_t b_batch, index_t b_inner, index_t b_col,
                          index_t pieces, index_t piece_len)
{
    const index_t side = 16 * S;
    const index_t squares = ((rows + side - 1) / side) * ((cols + side - 1) / side);
    const dim3 grid((unsigned)squares, (unsigned)(batch * pieces));
    piece_chain<E, S><<<grid, 256, 0, stream>>>(
        A, B, Z, batch, rows, cols, inner, a_batch, a_row, a_inner,
        b_batch, b_inner, b_col, pieces, piece_len);
}




extern "C" int fma_product(void *stream, int is_complex, int sub,
                           void *A, void *B, void *partial, void *out,
                           long long batch, long long rows, long long cols, long long inner,
                           long long a_batch, long long a_row, long long a_inner,
                           long long b_batch, long long b_inner, long long b_col,
                           long long pieces, long long piece_len)
{
    cudaStream_t st = (cudaStream_t)stream;
    const double *a = (const double *)A;
    const double *b = (const double *)B;
    double *z = (double *)partial;

    if (is_complex)
        launch_pieces<ComplexEntry, 4>(st, a, b, z, batch, rows, cols, inner,
            a_batch, a_row, a_inner, b_batch, b_inner, b_col, pieces, piece_len);
    else if (sub == 8)
        launch_pieces<RealEntry, 8>(st, a, b, z, batch, rows, cols, inner,
            a_batch, a_row, a_inner, b_batch, b_inner, b_col, pieces, piece_len);
    else
        launch_pieces<RealEntry, 4>(st, a, b, z, batch, rows, cols, inner,
            a_batch, a_row, a_inner, b_batch, b_inner, b_col, pieces, piece_len);

    if (pieces > 1) {
        const index_t len = batch * rows * cols * (is_complex ? 2 : 1);
        index_t blocks = (len + 255) / 256;
        if (blocks > (1 << 20)) blocks = 1 << 20;
        sum_of_pieces<<<(unsigned)blocks, 256, 0, st>>>((const double *)partial, (double *)out,
                                                        len, pieces);
    }
    return (int)cudaGetLastError();
}
