






#include "residue_product.cu"

namespace {


constexpr u64 W_0 = 0x9E3779B97F4A7C15ull;
constexpr u64 W_1 = 0xC2B2AE3D27D4EB4Full;
constexpr u64 W_2 = 0x165667B19E3779F9ull;
constexpr u64 W_I = 0xD6E8FEB86659FD93ull;

constexpr unsigned OFFSET_TOP = 0x80000000u;
constexpr int BLOCK = 128;


INLINE void to_words(u128 a, unsigned (&u)[3]) {
  u128 v = a + ((u128)1 << 95);
  u[0] = (unsigned)v;
  u[1] = (unsigned)(v >> 32);
  u[2] = (unsigned)(v >> 64);
}

INLINE void zero_words(unsigned (&u)[3]) {
  u[0] = 0u;
  u[1] = 0u;
  u[2] = OFFSET_TOP;
}

INLINE bool is_zero_words(const unsigned (&u)[3]) { return u[0] == 0u && u[1] == 0u && u[2] == OFFSET_TOP; }


INLINE void negate_words(unsigned (&u)[3]) {
  const u64 low = ((u64)u[1] << 32) | (u64)u[0];
  const u64 minus_low = 0ull - low;
  u[2] = ~u[2] + (low == 0ull ? 1u : 0u);
  u[1] = (unsigned)(minus_low >> 32);
  u[0] = (unsigned)minus_low;
}

INLINE u64 word_hash(const unsigned (&u)[3], int c) {
  u64 h = (u64)u[2] * W_2 + (u64)u[1] * W_1 + (u64)u[0] * W_0;
  return c == 1 ? h * W_I : h;
}


INLINE void read_words(const unsigned *row, i64 plane, int c, int j, unsigned (&u)[3]) {
#pragma unroll
  for (int t = 0; t < 3; t++) u[t] = row[(3 * c + t) * plane + j];
}

INLINE void write_words(unsigned *row, i64 plane, int c, int j, const unsigned (&u)[3]) {
#pragma unroll
  for (int t = 0; t < 3; t++) row[(3 * c + t) * plane + j] = u[t];
}


INLINE void words_to_pair(const unsigned (&u)[3], double &x, double &y) {
  i64 q = (i64)(((u64)(u[2] ^ OFFSET_TOP) << 32) | (u64)u[1]);
  i64 H = q >> 11;
  i64 R = (i64)(((u64)(q & 2047) << 32) | (u64)u[0]);
  sum_exact(mul_rn((double)H, pow2i(43)), (double)R, x, y);
}


INLINE void extend_add(double h, double l, double x, double y, double &out_h, double &out_l) {
  double s, e, t, r;
  sum_exact(h, x, s, e);
  sum_exact(l, y, t, r);
  e = add_rn(e, t);
  sum_exact(s, e, s, e);
  e = add_rn(e, r);
  sum_exact(s, e, out_h, out_l);
}


INLINE int stored_cols(int n, const int *limit, int limit0, int i) {
  return limit ? min(n, max(0, limit[i] - limit0)) : n;
}


INLINE u64 block_total(u64 v, u64 *per_warp) {
  for (int d = 16; d > 0; d >>= 1) v += __shfl_xor_sync(~0u, v, d);
  if ((threadIdx.x & 31) == 0) per_warp[threadIdx.x >> 5] = v;
  __syncthreads();
  u64 total = 0;
  if (threadIdx.x == 0)
    for (int w = 0; w < (int)(blockDim.x >> 5); w++) total += per_warp[w];
  return total;
}

INLINE double warp_max(double v) {
  for (int d = 16; d > 0; d >>= 1) v = fmax(v, __shfl_xor_sync(~0u, v, d));
  return v;
}


INLINE void raise_max(u64 *m, double v) { atomicMax((unsigned long long *)m, (unsigned long long)__double_as_longlong(v)); }





template <int CX>
__global__ void __launch_bounds__(BLOCK)
pack_rows(const double *x_hi, const double *x_lo, i64 ld, int width, int nc, int s, int bits, int need_exact,
          const int *row_of, const int *limit, int limit0, unsigned *out, i64 row_len, int plane, int check_at,
          const u64 *k_row, const u64 *h_row, const u64 *h_col, u64 *total, int *flags) {
  __shared__ u64 per_warp[BLOCK / 32];
  const int i = blockIdx.x;
  const i64 src = row_of ? row_of[i] : i;
  const int n = stored_cols(nc, limit, limit0, i);
  const double scale = pow2i(s), bound = pow2i(bits), bound_lo = mul_rn(bound, 0.5);
  unsigned *row = out + i * row_len;
  u64 acc = 0;
  bool bad = false;
  for (int j = threadIdx.x; j < width; j += BLOCK) {
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      u128 a = 0;
      if (j < n) {
        const i64 at = src * ld + j * (CX + 1) + c;
        double rest_h, val_h, rest_l, val_l;
        a = nearest_int128(x_hi[at], scale, rest_h, val_h) + nearest_int128(x_lo[at], scale, rest_l, val_l);
        if (!(fabs(val_h) <= bound && fabs(val_l) <= bound_lo) || (need_exact && (rest_h != 0. || rest_l != 0.)))
          bad = true;
      }
      unsigned u[3];
      to_words(a, u);
      write_words(row, plane, c, j, u);
      if (j < n) acc += h_col[j] * word_hash(u, c);
    }
  }
  if (bad) atomicOr(flags, 4);
  acc = block_total(acc, per_warp);
  if (threadIdx.x == 0) {
    if (check_at >= 0) {
      const u64 check = k_row[i] + acc;
      row[check_at] = (unsigned)check;
      row[check_at + 1] = (unsigned)(check >> 32);
    }
    if (total) atomicAdd((unsigned long long *)total, (unsigned long long)(h_row[i] * acc));
  }
}


template <int CX>
__global__ void __launch_bounds__(BLOCK)
check_rows(const unsigned *in, i64 row_len, int plane, int check_at, int nc, const int *row_of, const int *limit,
           int limit0, const u64 *k_row, const u64 *h_col, int *flags) {
  __shared__ u64 per_warp[BLOCK / 32];
  const int i = blockIdx.x;
  const unsigned *row = in + (row_of ? row_of[i] : i) * row_len;
  const int n = stored_cols(nc, limit, limit0, i);
  u64 acc = 0;
  bool bad = false;
  for (int j = threadIdx.x; j < nc; j += BLOCK) {
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      unsigned u[3];
      read_words(row, plane, c, j, u);
      if (j < n)
        acc += h_col[j] * word_hash(u, c);
      else if (!is_zero_words(u))
        bad = true;
    }
  }
  if (bad) atomicOr(flags, 16);
  acc = block_total(acc, per_warp);
  if (threadIdx.x == 0) {
    const u64 check = k_row[i] + acc;
    if (row[check_at] != (unsigned)check || row[check_at + 1] != (unsigned)(check >> 32)) atomicOr(flags, 16);
  }
}



template <int CX>
__global__ void __launch_bounds__(BLOCK)
unpack_rows(const unsigned *in, i64 row_len, int plane, int nc, const int *row_of, const int *dest_row,
            int dest_row0, const int *dest_col, int dest_col0, const int *limit, int limit0, int s, const int *e_r,
            const int *e_c, double *d_hi, double *d_lo, i64 ld, int add, u64 *m_row, const u64 *h_row,
            const u64 *h_col, u64 *total, int *flags) {
  __shared__ u64 per_warp[BLOCK / 32];
  const int i = blockIdx.x;
  const unsigned *row = in + (row_of ? row_of[i] : i) * row_len;
  const int r = dest_row ? dest_row[i] - dest_row0 : i;
  const int n = stored_cols(nc, limit, limit0, i);
  const int e_row = (e_r ? e_r[i] : 0) - s;
  const int span = add ? n : nc;
  double big = 0.;
  u64 acc = 0;
  bool bad = false;
  for (int j = threadIdx.x; j < span; j += BLOCK) {
    const int cj = dest_col ? dest_col[j] - dest_col0 : j;
    int e = e_row + (e_c ? e_c[j] : 0);
    if (e < -700 || e > 600) {
      bad = true;
      e = 0;
    }
    const double f = pow2i(e);
    double norm1 = 0.;
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      const i64 at = r * ld + cj * (CX + 1) + c;
      double x = 0., y = 0.;
      if (j < n) {
        unsigned u[3];
        read_words(row, plane, c, j, u);
        if (total) acc += h_col[cj] * word_hash(u, c);
        words_to_pair(u, x, y);
        x = mul_rn(x, f);
        y = mul_rn(y, f);
      }
      if (add) {
        const double h = d_hi[at];
        norm1 = add_ru(norm1, add_ru(fabs(h), fabs(x)));
        extend_add(h, d_lo[at], x, y, x, y);
      }
      d_hi[at] = x;
      if (d_lo) d_lo[at] = y;
    }
    big = fmax(big, norm1);
  }
  if (bad) atomicOr(flags, 4);
  if (m_row) {
    const double m = warp_max(big);
    if ((threadIdx.x & 31) == 0 && m > 0.) raise_max(m_row + r, m);
  }
  if (total) {
    acc = block_total(acc, per_warp);
    if (threadIdx.x == 0) atomicAdd((unsigned long long *)total, (unsigned long long)(h_row[r] * acc));
  }
}



template <int CX>
__global__ void __launch_bounds__(BLOCK)
packed_residues(const unsigned *in, i64 row_len, int plane, const int *row_of, int nr, int a_first, int K, int K_pad,
                int conjugate, signed char *out, i64 chan_stride, const __grid_constant__ ModPlan modulus_system) {
  const int r = 4 * blockIdx.x + (threadIdx.x >> 5), lane = threadIdx.x & 31;
  if (r >= nr) return;
  const unsigned *row = in + (row_of ? row_of[r] : r) * row_len + a_first;
  for (int seg = 0; seg < 4; seg++) {
    const int a0 = 4 * (lane + 32 * (4 * (int)blockIdx.y + seg));
    if (a0 >= K_pad) break;
    unsigned u[4][CX + 1][3];
#pragma unroll
    for (int c = 0; c <= CX; c++) {
#pragma unroll
      for (int t = 0; t < 3; t++) {
        const uint4 q = a0 < K ? *(const uint4 *)(row + (3 * c + t) * plane + a0) : make_uint4(0u, 0u, 0u, 0u);
        const unsigned four[4] = {q.x, q.y, q.z, q.w};
#pragma unroll
        for (int k = 0; k < 4; k++) u[k][c][t] = four[k];
      }
    }
#pragma unroll
    for (int k = 0; k < 4; k++) {
      if (a0 + k >= K) {
#pragma unroll
        for (int c = 0; c <= CX; c++) zero_words(u[k][c]);
      } else if (CX == 1 && conjugate) {
        negate_words(u[k][CX]);
      }
    }
    emit_residues<CX, 3, 4>(u, modulus_system, (unsigned *)(out + (i64)r * K_pad + a0), chan_stride / 4);
  }
}



template <int L, int CX>
__global__ void __launch_bounds__(BLOCK)
reconstruct(const unsigned char *res, i64 chan_stride, i64 res_ld, int nr, int nc, int b, double alpha,
            double *c_hi, double *c_lo, i64 ld, const int *limit, int limit0, int *flags,
            const __grid_constant__ ModPlan modulus_system) {
  constexpr int V = CX ? 2 : 4;
  const int groups = (nc + V - 1) / V;
  const i64 t = (i64)BLOCK * blockIdx.x + threadIdx.x;
  const int i = (int)(t / groups), j0 = (int)(t % groups) * V;
  if (i >= nr) return;
  const int n = limit ? min(nc, limit[i] - limit0) : nc;
  if (j0 >= n) return;
  double digits[V][CX + 1][L] = {};
  accumulate_digits<L, CX, V>(digits, res + i * res_ld + j0, chan_stride, modulus_system);
  const double sc1 = mul_rn(alpha, pow2i(-b)), sc2 = pow2i(-b);
  const double bound = mul_ru(pow2i(2 * b), 1. + 0x1p-40);
  int bad = 0;
#pragma unroll
  for (int v = 0; v < V; v++) {
    const int j = j0 + v;
    if (j >= n) continue;
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      const i64 o = i * ld + j * (CX + 1) + c;
      double h, l, third;
      bad |= crt_finish<L>(digits[v][c], modulus_system, bound, sc1, sc2, c_hi[o], c_lo[o], h, l, third);
      c_hi[o] = h;
      c_lo[o] = l;
    }
  }
  if (bad) atomicOr(flags, 2);
}


template <int CX>
__global__ void diag_probe(const double *d_hi, const double *d_lo, i64 ld, int nr, const int *diag_col,
                           const double *v_hi, const double *v_lo, double *y_hi, double *y_lo, double s_g) {
  const int i = BLOCK * blockIdx.x + threadIdx.x;
  if (i >= nr) return;
  const int k = diag_col[i];
  if (k < 0) return;
  const DPair sign = {s_g, 0.};
  const Entry<CX> v = load_entry<CX>(v_hi, v_lo, i);
  const Entry<CX> d = scale_entry<CX>(load_entry<CX>(d_hi, d_lo, i * ld + k), sign);
  Entry<CX> y = load_entry<CX>(y_hi, y_lo, i);
  entry_sub_prod<CX>(y, d, v);
  store_entry<CX>(y_hi, y_lo, i, y);
}




template <int CX>
__global__ void __launch_bounds__(BLOCK)
add_lower(const double *s_hi, const double *s_lo, i64 s_ld, const int *place, const int *scale_exp,
          double *dst_hi, double *dst_lo, i64 dst_ld, u64 *m_row, int *flags) {
  const int i = blockIdx.x;
  const int p = place[i];
  double big = 0.;
  bool bad = false;
  for (int j = threadIdx.x; j <= i; j += BLOCK) {
    const int q = place[j];
    int e = scale_exp[i] + scale_exp[j];
    if (e < -600 || e > 600) {
      bad = true;
      e = 0;
    }
    const double f = pow2i(e);
    const i64 cell = p >= q ? p * dst_ld + q : q * dst_ld + p;
    double norm1 = 0.;
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      const i64 from = ((i64)i * s_ld + j) * (CX + 1) + c;
      const i64 to = cell * (CX + 1) + c;
      const double g = (c == 1 && p < q) ? -f : f;
      const double x0 = s_hi[from];
      const double y0 = s_lo ? s_lo[from] : 0.;
      const double x = mul_rn(x0, g), y = mul_rn(y0, g);
      const double h = dst_hi[to];
      const bool ok = fabs(x) < 1e200 && !(x0 != 0. && fabs(x) < 1e-280) && !(y0 != 0. && fabs(y) < 1e-280) &&
                      fabs(y0) <= mul_ru(fabs(x0), 0x1p-53) && !(c == 1 && i == j && x0 != 0.);
      if (!ok) bad = true;
      norm1 = add_ru(norm1, add_ru(fabs(h), fabs(x)));
      extend_add(h, dst_lo[to], x, y, dst_hi[to], dst_lo[to]);
    }
    if (p >= q)
      big = fmax(big, norm1);
    else if (norm1 > __longlong_as_double((long long)m_row[q]))
      raise_max(m_row + q, norm1);
  }
  if (bad) atomicOr(flags, 4);
  const double m = warp_max(big);
  if ((threadIdx.x & 31) == 0 && m > 0.) raise_max(m_row + p, m);
}




template <int CX>
__global__ void __launch_bounds__(BLOCK)
renumber_entries(const unsigned *const *old, int pw, int np, int pw_last, const int *pi,
        const signed char *sign, int conjugate, const int *new_row, int col_first, int nc, unsigned *out, int plane,
        const u64 *ho_row, const u64 *ho_col, const u64 *hn_row, const u64 *hn_col, u64 *sums) {
  __shared__ u64 per_warp_old[BLOCK / 32], per_warp_new[BLOCK / 32];
  const int r = new_row[blockIdx.x];
  const int a = pi[r];
  const int n = min(nc, max(0, r - col_first + 1));
  unsigned *dst = out + (i64)blockIdx.x * 3 * (CX + 1) * plane;
  u64 sum_old = 0, sum_new = 0;
  for (int j = threadIdx.x; j < plane; j += BLOCK) {
    const bool stored = j < n;
    const int b = stored ? pi[col_first + j] : 0;
    const int x = max(a, b), y = min(a, b);
    const int p = y / pw;
    const int w = p == np - 1 ? pw_last : pw;
    const unsigned *src = old[p] + (i64)(x - p * pw) * 3 * (CX + 1) * w + (y - p * pw);
    const bool flip = stored && sign[r] * sign[col_first + j] < 0;
#pragma unroll
    for (int c = 0; c <= CX; c++) {
      unsigned u[3];
      zero_words(u);
      if (stored) {
        read_words(src, w, c, 0, u);
        sum_old += word_hash(u, c) * ho_row[x] * ho_col[y];
        const bool mirror = c == 1 && ((a < b) != (conjugate != 0));
        if (flip != mirror) negate_words(u);
        sum_new += word_hash(u, c) * hn_col[col_first + j];
      }
      write_words(dst, plane, c, j, u);
    }
  }
  sum_old = block_total(sum_old, per_warp_old);
  sum_new = block_total(sum_new, per_warp_new);
  if (threadIdx.x == 0) {
    atomicAdd((unsigned long long *)sums, (unsigned long long)sum_old);
    atomicAdd((unsigned long long *)(sums + 1), (unsigned long long)(hn_row[r] * sum_new));
  }
}





template <int CX>
__global__ void __launch_bounds__(2 * BLOCK)
pack_piece(const double *x_hi, const double *x_lo, i64 ld, int nr, int nc, int lower_only, const int *p_row,
           const int *p_col, const int *ex, const int *slot, unsigned *const *panel, const int *first_slot, int pw,
           int np, int pw_last, int s, int bits, const u64 *h_x, const u64 *h_y, u64 *sums, int *flags) {
  __shared__ u64 per_warp[2 * BLOCK / 32];
  const int i = 8 * blockIdx.y + (threadIdx.x >> 5), lane = threadIdx.x & 31;
  u64 acc = 0;
  bool bad = false;
  if (i < nr) {
    const int a = p_row[i];
    const int ea = ex[a];
    const int j_end = min(nc, 2 * BLOCK * ((int)blockIdx.x + 1));
    for (int j = 2 * BLOCK * blockIdx.x + lane; j < j_end; j += 32) {
      if (lower_only && j > i) break;
      const int b = p_col[j];
      const int x = max(a, b), y = min(a, b);
      const int r = slot[x];
      if (r < 0) continue;
      int t = s - ea - ex[b];
      if (t < -900 || t > 900) {
        bad = true;
        t = 0;
      }
      const double f = pow2i(t), bound = pow2i(bits);
      const int p = y / pw;
      const int w = p == np - 1 ? pw_last : pw;
      unsigned *dst = panel[p] + (i64)(r - first_slot[p]) * 3 * (CX + 1) * w + (y - p * pw);
#pragma unroll
      for (int c = 0; c <= CX; c++) {
        const i64 at = i * ld + j * (CX + 1) + c;
        const double g = (c == 1 && a < b) ? -f : f;
        double rest_h, val_h, rest_l, val_l;
        const u128 v = nearest_int128(x_hi[at], g, rest_h, val_h) + nearest_int128(x_lo ? x_lo[at] : 0., g, rest_l, val_l);
        if (!(fabs(val_h) <= bound && fabs(val_l) <= mul_rn(bound, 0.5)) || (c == 1 && a == b && v != 0)) bad = true;
        unsigned u[3], z[3];
        to_words(v, u);
        zero_words(z);
        acc += (word_hash(u, c) - word_hash(z, c)) * h_x[x] * h_y[y];
        write_words(dst, w, c, 0, u);
      }
    }
  }
  if (bad) atomicOr(flags, 4);
  acc = block_total(acc, per_warp);
  if (threadIdx.x == 0 && acc != 0) atomicAdd((unsigned long long *)sums, (unsigned long long)acc);
}


template <typename Kernel, typename... Args>
int launch(Kernel k, dim3 grid, int threads, cudaStream_t stream, Args... args) {
  k<<<grid, threads, 0, stream>>>(args...);
  RETURN_LAUNCH_STATUS;
}

}

extern "C" {

int form_pack_rows(int is_complex, const double *x_hi, const double *x_lo, i64 ld, int nr, int nc, int width, int s,
                   int bits, int need_exact, const int *row_of, const int *limit, int limit0, unsigned *out, i64 row_len,
                   int plane, int check_at, const u64 *k_row, const u64 *h_row, const u64 *h_col, u64 *total,
                   int *flags, cudaStream_t stream) {
  if (nr <= 0) return 0;
  return launch(is_complex ? pack_rows<1> : pack_rows<0>, nr, BLOCK, stream, x_hi, x_lo, ld, width, nc, s, bits, need_exact,
                row_of, limit, limit0, out, row_len, plane, check_at, k_row, h_row, h_col, total, flags);
}

int form_check_rows(int is_complex, const unsigned *in, i64 row_len, int plane, int check_at, int nr, int nc,
                    const int *row_of, const int *limit, int limit0, const u64 *k_row, const u64 *h_col, int *flags,
                    cudaStream_t stream) {
  if (nr <= 0) return 0;
  return launch(is_complex ? check_rows<1> : check_rows<0>, nr, BLOCK, stream, in, row_len, plane, check_at, nc, row_of,
                limit, limit0, k_row, h_col, flags);
}

int form_unpack_rows(int is_complex, const unsigned *in, i64 row_len, int plane, int nr, int nc,
                     const int *row_of, const int *dest_row, int dest_row0, const int *dest_col, int dest_col0, const int *limit,
                     int limit0, int s, const int *e_r, const int *e_c, double *d_hi, double *d_lo, i64 ld,
                     int add, u64 *m_row, const u64 *h_row, const u64 *h_col, u64 *total, int *flags,
                     cudaStream_t stream) {
  if (nr <= 0 || nc <= 0) return 0;
  return launch(is_complex ? unpack_rows<1> : unpack_rows<0>, nr, BLOCK, stream, in, row_len, plane, nc, row_of,
                dest_row, dest_row0, dest_col, dest_col0, limit, limit0, s, e_r, e_c, d_hi, d_lo, ld, add, m_row, h_row,
                h_col, total, flags);
}

int form_packed_residues(int is_complex, const unsigned *in, i64 row_len, int plane, const int *row_of, int nr, int a_first,
                         int K, int K_pad, int conjugate, signed char *out, i64 chan_stride, const ModPlan *plan_in,
                         cudaStream_t stream) {
  if (nr <= 0) return 0;
  if (plan_in->n_words != 3 || a_first % 4 || plane % 4 || row_len % 4) return 4;
  const dim3 grid((nr + 3) / 4, (K_pad + 511) / 512);
  return launch(is_complex ? packed_residues<1> : packed_residues<0>, grid, BLOCK, stream, in, row_len, plane, row_of, nr,
                a_first, K, K_pad, conjugate, out, chan_stride, *plan_in);
}

int form_reconstruct(int is_complex, const unsigned char *res, i64 chan_stride, i64 res_ld, int nr, int nc, int b,
                     double alpha, double *c_hi, double *c_lo, i64 ld, const int *limit, int limit0, int *flags,
                     const ModPlan *plan_in, cudaStream_t stream) {
  if (nr <= 0 || nc <= 0) return 0;
  const int V = is_complex ? 2 : 4;
  const i64 groups = (nc + V - 1) / V;
  const int n_blocks = (int)((nr * groups + BLOCK - 1) / BLOCK);
  decltype(&reconstruct<4, 0>) k;
  switch (plan_in->n_digits) {
    case 4: k = is_complex ? reconstruct<4, 1> : reconstruct<4, 0>; break;
    case 5: k = is_complex ? reconstruct<5, 1> : reconstruct<5, 0>; break;
    case 6: k = is_complex ? reconstruct<6, 1> : reconstruct<6, 0>; break;
    default: return 3;
  }
  return launch(k, n_blocks, BLOCK, stream, res, chan_stride, res_ld, nr, nc, b, alpha, c_hi, c_lo, ld, limit,
                limit0, flags, *plan_in);
}

int form_diag_probe(int is_complex, const double *d_hi, const double *d_lo, i64 ld, int nr, const int *diag_col, const double *v_hi,
                    const double *v_lo, double *y_hi, double *y_lo, double s_g, cudaStream_t stream) {
  if (nr <= 0) return 0;
  return launch(is_complex ? diag_probe<1> : diag_probe<0>, (nr + BLOCK - 1) / BLOCK, BLOCK, stream, d_hi, d_lo, ld, nr,
                diag_col, v_hi, v_lo, y_hi, y_lo, s_g);
}

int form_copy_rect(void *dst, i64 dst_ld, const void *src, i64 src_ld, i64 width, i64 height,
                   cudaStream_t stream) {
  if (width <= 0 || height <= 0) return 0;
  if (dst_ld == width && src_ld == width)
    return (int)cudaMemcpyAsync(dst, src, width * height, cudaMemcpyDefault, stream);
  return (int)cudaMemcpy2DAsync(dst, dst_ld, src, src_ld, width, height, cudaMemcpyDefault, stream);
}

int form_add_lower(int is_complex, const double *s_hi, const double *s_lo, i64 s_ld, int n, const int *place,
                   const int *scale_exp, double *dst_hi, double *dst_lo, i64 dst_ld, u64 *m_row, int *flags,
                   cudaStream_t stream) {
  if (n <= 0) return 0;
  return launch(is_complex ? add_lower<1> : add_lower<0>, n, BLOCK, stream, s_hi, s_lo, s_ld, place, scale_exp, dst_hi,
                dst_lo, dst_ld, m_row, flags);
}

int form_relabel(int is_complex, const unsigned *const *old, int pw, int np, int pw_last, const int *pi,
                 const signed char *sign, int conjugate, const int *new_row, int nr, int col_first, int nc, unsigned *out,
                 int plane, const u64 *ho_row, const u64 *ho_col, const u64 *hn_row, const u64 *hn_col, u64 *sums,
                 cudaStream_t stream) {
  if (nr <= 0) return 0;
  return launch(is_complex ? renumber_entries<1> : renumber_entries<0>, nr, BLOCK, stream, old, pw, np, pw_last, pi, sign,
                conjugate, new_row, col_first, nc, out, plane, ho_row, ho_col, hn_row, hn_col, sums);
}

int form_pack_piece(int is_complex, const double *x_hi, const double *x_lo, i64 ld, int nr, int nc, int lower_only,
                    const int *p_row, const int *p_col, const int *ex, const int *slot, unsigned *const *panel,
                    const int *first_slot, int pw, int np, int pw_last, int s, int bits, const u64 *h_x,
                    const u64 *h_y, u64 *sums, int *flags, cudaStream_t stream) {
  if (nr <= 0 || nc <= 0) return 0;
  const dim3 grid((nc + 2 * BLOCK - 1) / (2 * BLOCK), (nr + 7) / 8);
  return launch(is_complex ? pack_piece<1> : pack_piece<0>, grid, 2 * BLOCK, stream, x_hi, x_lo, ld, nr, nc, lower_only, p_row,
                p_col, ex, slot, panel, first_slot, pw, np, pw_last, s, bits, h_x, h_y, sums, flags);
}

}
