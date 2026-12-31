












#ifndef SHORT_PRODUCTS_CUH
#define SHORT_PRODUCTS_CUH


struct EntryParts {
    double re_hi, re_lo, im_hi, im_lo;
};


template <bool CX>
INLINE void load_size(const double *h, const double *rd, i64 at, double &m, double &r)
{
    if (CX)
        m = add_ru(fabs(h[2 * at]), fabs(h[2 * at + 1]));
    else
        m = fabs(h[at]);
    r = rd ? rd[at] : 0.0;
}

template <bool CX>
INLINE EntryParts load_parts(const double *h, const double *l, i64 at)
{
    EntryParts p;
    if (CX) {
        p.re_hi = h[2 * at];
        p.im_hi = h[2 * at + 1];
        p.re_lo = l ? l[2 * at] : 0.0;
        p.im_lo = l ? l[2 * at + 1] : 0.0;
    } else {
        p.re_hi = h[at];
        p.re_lo = l ? l[at] : 0.0;
        p.im_hi = 0.0;
        p.im_lo = 0.0;
    }
    return p;
}



INLINE void grid_fma(double &s, double &g, double ah, double al, double bh, double bl)
{
    const double t = fma_rn(ah, bh, s);
    const double d = sub_rn(t, s);
    s = t;
    g = add_rn(g, fma_rn(al, bh, fma_rn(ah, bl, fma_rn(ah, bh, -d))));
}


INLINE int grid_exponent_uncapped(double m)
{
    const int e = (__double2hiint(m) >> 20) & 2047;
    return max(e + 2, 173);
}


INLINE double grid_sigma(int uncapped)
{
    return __hiloint2double(min(uncapped, 2040) << 20, 0);
}



template <bool CA, bool CB>
INLINE double grid_error_factor(int n)
{
    const i64 f = (CA && CB) ? 2 : 1;
    const i64 w = (CA || CB) ? 72 : 36;
    return mul_ru((double)((i64)n * f * w + 1), 0x1p-106);
}


INLINE double entry_radius(double m, double r, int uncapped, double sigma, double c_n)
{
    if (m == 0.0 && r == 0.0)
        return 0.0;
    if (uncapped > 2040)
        return plus_infinity();
    return add_ru(fma_ru(m == 0.0 ? 0.0 : sigma, c_n, r), 0x1p-1000);
}






template <bool CA, bool CB, int RT, int CT, bool SPLIT_K, bool RADIUS_FIRST>
INLINE void tile_product(i64 a_zs, i64 b_zs,
                         const double *a_h, const double *a_l, const double *a_rd,
                         i64 a_rs, i64 a_ks, int conj_a,
                         const double *b_h, const double *b_l, const double *b_rd,
                         i64 b_ks, i64 b_cs, int nrow, i64 ncol, int depth,
                         double *o_h, double *o_l, double *orad)
{
    constexpr bool CX = CA || CB;
    constexpr int RENORM = (CA && CB) ? 4 : 8;

    const int w = threadIdx.x / 32;
    const int lane = threadIdx.x % 32;
    const i64 z = blockIdx.z;
    const int row0 = SPLIT_K ? (int)blockIdx.x * RT : ((int)blockIdx.x * 4 + w) * RT;
    const i64 col0 = (i64)blockIdx.y * (32 * CT) + lane;

    int k_begin = 0, k_end = depth;
    if (SPLIT_K) {
        const int share = (depth + 31) / 32 * 8;
        k_begin = min(depth, w * share);
        k_end = min(depth, k_begin + share);
    }
    if (row0 >= nrow)
        return;


    i64 a_at[RT], b_at[CT];
#pragma unroll
    for (int ti = 0; ti < RT; ++ti)
        a_at[ti] = z * a_zs + (i64)min(row0 + ti, nrow - 1) * a_rs;
#pragma unroll
    for (int tj = 0; tj < CT; ++tj)
        b_at[tj] = z * b_zs + min(col0 + 32 * tj, ncol - 1) * b_cs;


    double M[RT][CT], R[RT][CT];
#pragma unroll
    for (int ti = 0; ti < RT; ++ti)
#pragma unroll
        for (int tj = 0; tj < CT; ++tj)
            M[ti][tj] = R[ti][tj] = 0.0;

    for (int k = k_begin; k < k_end; ++k) {
        double mb[CT], rb[CT], b_bound[CT], ma[RT], ra[RT];
#pragma unroll
        for (int tj = 0; tj < CT; ++tj) {
            load_size<CB>(b_h, b_rd, b_at[tj] + k * b_ks, mb[tj], rb[tj]);
            b_bound[tj] = add_ru(mid_bound(mb[tj]), rb[tj]);
        }
#pragma unroll
        for (int ti = 0; ti < RT; ++ti)
            load_size<CA>(a_h, a_rd, a_at[ti] + k * a_ks, ma[ti], ra[ti]);
#pragma unroll
        for (int ti = 0; ti < RT; ++ti) {
            const double a_bound = mid_bound(ma[ti]);
#pragma unroll
            for (int tj = 0; tj < CT; ++tj) {
                M[ti][tj] = fma_ru(ma[ti], mb[tj], M[ti][tj]);
                R[ti][tj] = fma_ru(a_bound, rb[tj], fma_ru(ra[ti], b_bound[tj], R[ti][tj]));
            }
        }
    }


    const double c_n = grid_error_factor<CA, CB>(k_end - k_begin);
    double run[RT][CT][2], low[RT][CT][2], shift[RT][CT];
#pragma unroll
    for (int ti = 0; ti < RT; ++ti)
#pragma unroll
        for (int tj = 0; tj < CT; ++tj) {
            const int uncapped = grid_exponent_uncapped(M[ti][tj]);
            const double sigma = grid_sigma(uncapped);
            shift[ti][tj] = mul_rn(1.5, sigma);
            run[ti][tj][0] = run[ti][tj][1] = shift[ti][tj];
            low[ti][tj][0] = low[ti][tj][1] = 0.0;
            R[ti][tj] = entry_radius(M[ti][tj], R[ti][tj], uncapped, sigma, c_n);
        }

    if (RADIUS_FIRST) {
#pragma unroll
        for (int ti = 0; ti < RT; ++ti)
#pragma unroll
            for (int tj = 0; tj < CT; ++tj) {
                const int row = row0 + ti;
                const i64 col = col0 + 32 * tj;
                if (row < nrow && col < ncol)
                    orad[(z * nrow + row) * ncol + col] = R[ti][tj];
            }
    }


    for (int g = k_begin; g < k_end; g += RENORM) {
        const int g_end = min(g + RENORM, k_end);
        for (int k = g; k < g_end; ++k) {
            EntryParts c[CT];
            bool b_nonzero = false;
#pragma unroll
            for (int tj = 0; tj < CT; ++tj) {
                c[tj] = load_parts<CB>(b_h, b_l, b_at[tj] + k * b_ks);
                b_nonzero = b_nonzero || c[tj].re_hi != 0.0 || c[tj].im_hi != 0.0;
            }
            if (!__any_sync(0xffffffffu, b_nonzero))
                continue;
#pragma unroll
            for (int ti = 0; ti < RT; ++ti) {
                EntryParts a = load_parts<CA>(a_h, a_l, a_at[ti] + k * a_ks);
                if (a.re_hi == 0.0 && a.im_hi == 0.0)
                    continue;
                if (CA && conj_a) {
                    a.im_hi = -a.im_hi;
                    a.im_lo = -a.im_lo;
                }
#pragma unroll
                for (int tj = 0; tj < CT; ++tj) {
                    double *s = run[ti][tj], *e = low[ti][tj];
                    grid_fma(s[0], e[0], a.re_hi, a.re_lo, c[tj].re_hi, c[tj].re_lo);
                    if (CB)
                        grid_fma(s[1], e[1], a.re_hi, a.re_lo, c[tj].im_hi, c[tj].im_lo);
                    if (CA) {
                        grid_fma(s[1], e[1], a.im_hi, a.im_lo, c[tj].re_hi, c[tj].re_lo);
                        if (CB)
                            grid_fma(s[0], e[0], -a.im_hi, -a.im_lo, c[tj].im_hi, c[tj].im_lo);
                    }
                }
            }
        }
#pragma unroll
        for (int ti = 0; ti < RT; ++ti)
#pragma unroll
            for (int tj = 0; tj < CT; ++tj) {
                sum_exact_ordered(run[ti][tj][0], low[ti][tj][0], run[ti][tj][0], low[ti][tj][0]);
                if (CX)
                    sum_exact_ordered(run[ti][tj][1], low[ti][tj][1], run[ti][tj][1], low[ti][tj][1]);
            }
    }


    CBall v[RT][CT];
#pragma unroll
    for (int ti = 0; ti < RT; ++ti)
#pragma unroll
        for (int tj = 0; tj < CT; ++tj) {
            CBall &x = v[ti][tj];
            sum_exact(sub_rn(run[ti][tj][0], shift[ti][tj]), low[ti][tj][0], x.hi, x.lo);
            if (CX) {
                sum_exact(sub_rn(run[ti][tj][1], shift[ti][tj]), low[ti][tj][1], x.ihi, x.ilo);
            } else {
                x.ihi = 0.0;
                x.ilo = 0.0;
            }
            x.rad = R[ti][tj];
        }

    if constexpr (SPLIT_K) {
        __shared__ double partial[3][RT][CT][5][32];
        if (w > 0) {
#pragma unroll
            for (int ti = 0; ti < RT; ++ti)
#pragma unroll
                for (int tj = 0; tj < CT; ++tj) {
                    double *p = &partial[w - 1][ti][tj][0][lane];
                    p[0] = v[ti][tj].hi;
                    p[32] = v[ti][tj].lo;
                    p[64] = v[ti][tj].ihi;
                    p[96] = v[ti][tj].ilo;
                    p[128] = v[ti][tj].rad;
                }
        }
        __syncthreads();
        if (w != 0)
            return;
        for (int u = 0; u < 3; ++u)
#pragma unroll
            for (int ti = 0; ti < RT; ++ti)
#pragma unroll
                for (int tj = 0; tj < CT; ++tj) {
                    const double *p = &partial[u][ti][tj][0][lane];
                    const CBall y = {p[0], p[32], p[64], p[96], p[128]};
                    if (mag(y) == 0.0 && y.rad == 0.0)
                        continue;
                    v[ti][tj] = ball_add(v[ti][tj], y);
                }
    }

#pragma unroll
    for (int ti = 0; ti < RT; ++ti)
#pragma unroll
        for (int tj = 0; tj < CT; ++tj) {
            const int row = row0 + ti;
            const i64 col = col0 + 32 * tj;
            if (row >= nrow || col >= ncol)
                continue;
            const i64 at = (z * nrow + row) * ncol + col;
            const CBall &x = v[ti][tj];
            if (RADIUS_FIRST) {
                if (CX) {
                    o_h[2 * at] = x.hi;
                    o_h[2 * at + 1] = x.ihi;
                    o_l[2 * at] = x.lo;
                    o_l[2 * at + 1] = x.ilo;
                } else {
                    o_h[at] = x.hi;
                    o_l[at] = x.lo;
                }
            } else if (CX) {
                store_ball(o_h, o_l, orad, at, x);
            } else {
                store_ball(o_h, o_l, orad, at, RBall{x.hi, x.lo, x.rad});
            }
        }
}


template <int CA, int CB, int RT, int CT, int SPLITK>
__global__ void __launch_bounds__(128)
short_product_two_pass(i64 a_zs, i64 b_zs,
                       const double *a_h, const double *a_l, const double *a_rd,
                       i64 a_rs, i64 a_ks, int conj_a,
                       const double *b_h, const double *b_l, const double *b_rd,
                       i64 b_ks, i64 b_cs, int nrow, i64 ncol, int depth,
                       double *o_h, double *o_l, double *orad)
{
    tile_product<CA != 0, CB != 0, RT, CT, SPLITK != 0, false>(a_zs, b_zs, a_h, a_l, a_rd, a_rs, a_ks, conj_a,
        b_h, b_l, b_rd, b_ks, b_cs, nrow, ncol, depth, o_h, o_l, orad);
}


template <int CA, int CB>
__global__ void __launch_bounds__(128, 3)
short_product_staged(i64 a_zs, i64 b_zs,
                     const double *a_h, const double *a_l, const double *a_rd,
                     i64 a_rs, i64 a_ks, int conj_a,
                     const double *b_h, const double *b_l, const double *b_rd,
                     i64 b_ks, i64 b_cs, int nrow, i64 ncol, int depth,
                     double *o_h, double *o_l, double *orad)
{
    tile_product<CA != 0, CB != 0, 4, 2, false, true>(a_zs, b_zs, a_h, a_l, a_rd, a_rs, a_ks, conj_a,
        b_h, b_l, b_rd, b_ks, b_cs, nrow, ncol, depth, o_h, o_l, orad);
}

#endif
