



#ifndef BALLS_CUH
#define BALLS_CUH

struct RBall { double hi, lo, rad; };
struct CBall { double hi, lo, ihi, ilo, rad; };




INLINE void pair_sum(double ah, double al, double bh, double bl, double &h, double &l)
{
    double s, e;
    sum_exact(ah, bh, s, e);
    e = add_rn(e, add_rn(al, bl));
    sum_exact(s, e, h, l);
}


INLINE void pair_prod(double ah, double al, double bh, double bl, double &p, double &e)
{
    const double top = mul_rn(ah, bh);
    const double err = fma_rn(ah, bh, -top);
    const double cross = fma_rn(al, bh, err);
    e = fma_rn(ah, bl, cross);
    p = top;
}


INLINE void pair_fma_unnormalised(double &gh, double &gl, double ah, double al, double bh, double bl)
{
    double p, e, t;
    pair_prod(ah, al, bh, bl, p, e);
    sum_exact(gh, p, gh, t);
    gl = add_rn(gl, add_rn(t, e));
}




INLINE double mag(const RBall &a) { return fabs(a.hi); }
INLINE double mag(const CBall &a) { return add_ru(fabs(a.hi), fabs(a.ihi)); }


INLINE double mid_bound(double m) { return fma_ru(m, 0x1p-52, m); }


INLINE double ball_bound(const RBall &a) { return add_ru(mid_bound(mag(a)), a.rad); }
INLINE double ball_bound(const CBall &a) { return add_ru(mid_bound(mag(a)), a.rad); }



INLINE RBall ball_neg(RBall a) { return RBall{-a.hi, -a.lo, a.rad}; }
INLINE CBall ball_neg(CBall a) { return CBall{-a.hi, -a.lo, -a.ihi, -a.ilo, a.rad}; }

INLINE RBall ball_conj(RBall a) { return a; }
INLINE CBall ball_conj(CBall a) { return CBall{a.hi, a.lo, -a.ihi, -a.ilo, a.rad}; }


INLINE CBall ball_times_i(RBall a) { return CBall{0.0, 0.0, a.hi, a.lo, a.rad}; }
INLINE CBall ball_times_i(CBall a) { return CBall{-a.ihi, -a.ilo, a.hi, a.lo, a.rad}; }

INLINE RBall ball_re(RBall a) { return a; }
INLINE RBall ball_re(CBall a) { return RBall{a.hi, a.lo, a.rad}; }
INLINE RBall ball_im(CBall a) { return RBall{a.ihi, a.ilo, a.rad}; }

INLINE CBall ball_to_complex(CBall a) { return a; }
INLINE CBall ball_to_complex(RBall a) { return CBall{a.hi, a.lo, 0.0, 0.0, a.rad}; }


INLINE RBall ball_shuffle(RBall a, int lane_mask)
{
    RBall b;
    b.hi = __shfl_xor_sync(0xffffffffu, a.hi, lane_mask);
    b.lo = __shfl_xor_sync(0xffffffffu, a.lo, lane_mask);
    b.rad = __shfl_xor_sync(0xffffffffu, a.rad, lane_mask);
    return b;
}




INLINE RBall ball_add(RBall a, RBall b)
{
    RBall s;
    pair_sum(a.hi, a.lo, b.hi, b.lo, s.hi, s.lo);
    s.rad = fma_ru(add_ru(mag(a), mag(b)), 0x1p-104, add_ru(a.rad, b.rad));
    return s;
}

INLINE CBall ball_add(CBall a, CBall b)
{
    CBall s;
    pair_sum(a.hi, a.lo, b.hi, b.lo, s.hi, s.lo);
    pair_sum(a.ihi, a.ilo, b.ihi, b.ilo, s.ihi, s.ilo);
    s.rad = fma_ru(add_ru(mag(a), mag(b)), 0x1p-104, add_ru(a.rad, b.rad));
    return s;
}


INLINE CBall ball_add(CBall a, RBall b)
{
    CBall s = a;
    pair_sum(a.hi, a.lo, b.hi, b.lo, s.hi, s.lo);
    s.rad = fma_ru(add_ru(fabs(a.hi), mag(b)), 0x1p-104, add_ru(a.rad, b.rad));
    return s;
}

INLINE CBall ball_add(RBall a, CBall b) { return ball_add(b, a); }





INLINE double product_radius(double ma, double ra, double mb, double rb, double c)
{
    const double A = mid_bound(ma);
    const double B = mid_bound(mb);
    return fma_ru(A, fma_ru(B, c, rb), fma_ru(add_ru(B, rb), ra, 0x1p-1000));
}

INLINE RBall ball_mul(RBall a, RBall b)
{
    RBall m;
    double p, e;
    pair_prod(a.hi, a.lo, b.hi, b.lo, p, e);
    sum_exact_ordered(p, e, m.hi, m.lo);
    m.rad = product_radius(mag(a), a.rad, mag(b), b.rad, 0x1p-103);
    return m;
}

INLINE CBall ball_mul(CBall a, RBall b)
{
    CBall m;
    double p, e;
    pair_prod(a.hi, a.lo, b.hi, b.lo, p, e);
    sum_exact_ordered(p, e, m.hi, m.lo);
    pair_prod(a.ihi, a.ilo, b.hi, b.lo, p, e);
    sum_exact_ordered(p, e, m.ihi, m.ilo);
    m.rad = product_radius(mag(a), a.rad, mag(b), b.rad, 0x1p-103);
    return m;
}

INLINE CBall ball_mul(RBall a, CBall b) { return ball_mul(b, a); }


INLINE CBall ball_mul(CBall a, CBall b)
{
    CBall m;
    double p, e, q, f;
    pair_prod(a.hi, a.lo, b.hi, b.lo, p, e);
    pair_prod(a.ihi, a.ilo, b.ihi, b.ilo, q, f);
    pair_sum(p, e, -q, -f, m.hi, m.lo);
    pair_prod(a.hi, a.lo, b.ihi, b.ilo, p, e);
    pair_prod(a.ihi, a.ilo, b.hi, b.lo, q, f);
    pair_sum(p, e, q, f, m.ihi, m.ilo);
    m.rad = product_radius(mag(a), a.rad, mag(b), b.rad, 0x1p-102);
    return m;
}





INLINE double scaled_low_part(double h, double lo, double f)
{
#ifdef KEEP_LOW_PARTS
    return mul_rn(lo, f);
#else
    return fabs(h) < 0x1p-969 ? 0.0 : mul_rn(lo, f);
#endif
}

INLINE RBall ball_scale2(RBall a, double f)
{
    RBall s;
    s.hi = mul_rn(a.hi, f);
    s.lo = scaled_low_part(s.hi, a.lo, f);
    s.rad = fma_ru(a.rad, fabs(f), 0x1p-1000);
    return s;
}

INLINE CBall ball_scale2(CBall a, double f)
{
    CBall s;
    s.hi = mul_rn(a.hi, f);
    s.lo = scaled_low_part(s.hi, a.lo, f);
    s.ihi = mul_rn(a.ihi, f);
    s.ilo = scaled_low_part(s.ihi, a.ilo, f);
    s.rad = fma_ru(a.rad, fabs(f), 0x1p-1000);
    return s;
}





INLINE RBall ball_inv(RBall a)
{
    RBall q = {__ddiv_rn(1.0, a.hi), 0.0, 0.0};
    const RBall one = {1.0, 0.0, 0.0};
    RBall centre = a;
    centre.rad = 0.0;
    const RBall defect = ball_add(one, ball_neg(ball_mul(centre, q)));
    sum_exact_ordered(q.hi, mul_rn(q.hi, defect.hi), q.hi, q.lo);
    const double E = ball_bound(ball_add(one, ball_neg(ball_mul(a, q))));
    q.rad = E < 0.5 ? mul_ru(mul_ru(2.0, mid_bound(fabs(q.hi))), E) : plus_infinity();
    return q;
}




template <class B>
INLINE B ball_widen(B a, RBall row1, RBall col1, RBall row2, RBall col2)
{
    a.rad = fma_ru(row1.hi, col1.hi, fma_ru(row2.hi, col2.hi, fma_ru(mag(a), 0x1p-105, a.rad)));
    return a;
}





INLINE RBall load_rball(const double *hi, const double *lo, const double *rad, i64 at)
{
    RBall b;
    b.hi = hi[at];
    b.lo = lo ? lo[at] : 0.0;
    b.rad = rad ? rad[at] : 0.0;
    return b;
}

INLINE CBall load_cball(const double *hi, const double *lo, const double *rad, i64 at)
{
    CBall b;
    b.hi = hi[2 * at];
    b.ihi = hi[2 * at + 1];
    if (lo) {
        b.lo = lo[2 * at];
        b.ilo = lo[2 * at + 1];
    } else {
        b.lo = 0.0;
        b.ilo = 0.0;
    }
    b.rad = rad ? rad[at] : 0.0;
    return b;
}

INLINE CBall load_as_complex(bool cplx, const double *hi, const double *lo, const double *rad, i64 at)
{
    return cplx ? load_cball(hi, lo, rad, at) : ball_to_complex(load_rball(hi, lo, rad, at));
}

INLINE void store_ball(double *hi, double *lo, double *rad, i64 at, const RBall &b)
{
    hi[at] = b.hi;
    lo[at] = b.lo;
    rad[at] = b.rad;
}

INLINE void store_ball(double *hi, double *lo, double *rad, i64 at, const CBall &b)
{
    hi[2 * at] = b.hi;
    hi[2 * at + 1] = b.ihi;
    lo[2 * at] = b.lo;
    lo[2 * at + 1] = b.ilo;
    rad[at] = b.rad;
}






template <int NTAB, int KLEN, int CX>
__global__ void __launch_bounds__(128)
band_kernel(const double *tab_h, const double *tab_l, const int *first, i64 ncol, i64 n_cols, int rows_fast,
            const double *ch, const double *cl, const double *cr, i64 sk, i64 sj,
            double c_rel, double c_rad, double eta, double *o_h, double *o_l, double *orad)
{
    const i64 tq = (i64)blockIdx.x * 128 + threadIdx.x;
    if (tq >= ncol * n_cols) return;
    i64 i, j;
    if (rows_fast) {
        j = tq / ncol;
        i = tq % ncol;
    } else {
        i = tq / n_cols;
        j = tq % n_cols;
    }

    double re_h[NTAB], re_l[NTAB], im_h[NTAB], im_l[NTAB], mags[NTAB], rads[NTAB];
    for (int t = 0; t < NTAB; ++t) {
        re_h[t] = re_l[t] = im_h[t] = im_l[t] = 0.0;
        mags[t] = rads[t] = 0.0;
    }
    double size = 0.0;

    for (int k = 0; k < KLEN; ++k) {
        const CBall c = load_as_complex(CX, ch, cl, cr, (first[i] + k) * sk + j * sj);
        const double mc = mag(c);
        size = add_ru(size, add_ru(mc, c.rad));
        for (int t = 0; t < NTAB; ++t) {
            const i64 at = (i64)(t * KLEN + k) * ncol + i;
            const double th = tab_h[at];
            const double tl = tab_l[at];
            pair_fma_unnormalised(re_h[t], re_l[t], th, tl, c.hi, c.lo);
            if (CX) pair_fma_unnormalised(im_h[t], im_l[t], th, tl, c.ihi, c.ilo);
            mags[t] = fma_ru(fabs(th), mc, mags[t]);
            rads[t] = fma_ru(fabs(th), c.rad, rads[t]);
        }
    }

    for (int t = 0; t < NTAB; ++t) {
        const double r = fma_ru(mags[t], c_rel, fma_ru(rads[t], c_rad, fma_ru(size, eta, 0x1p-1000)));
        const i64 at = t * ncol * n_cols + tq;
        if (CX) {
            CBall z;
            sum_exact(re_h[t], re_l[t], z.hi, z.lo);
            sum_exact(im_h[t], im_l[t], z.ihi, z.ilo);
            z.rad = r;
            store_ball(o_h, o_l, orad, at, z);
        } else {
            RBall z;
            sum_exact(re_h[t], re_l[t], z.hi, z.lo);
            z.rad = r;
            store_ball(o_h, o_l, orad, at, z);
        }
    }
}







template <int CA, int CB>
INLINE void short_product_step(double (&acc)[4][4], double (&mags)[4], double (&rads)[4], int row0, int nrow,
                               const double *a_h, const double *a_l, const double *a_rd,
                               i64 a_base, i64 a_rs, i64 a_ks, i64 k, int conj_a, const CBall &c)
{
    const double mc = mag(c);
    const double c_bound = add_ru(mid_bound(mc), c.rad);
    for (int u = 0; u < 4 && row0 + u < nrow; ++u) {
        CBall a = load_as_complex(CA, a_h, a_l, a_rd, a_base + (i64)(row0 + u) * a_rs + k * a_ks);
        if (CA && conj_a) a = ball_conj(a);
        const double mt = mag(a);
        if (mt == 0.0 && a.rad == 0.0) continue;
        pair_fma_unnormalised(acc[u][0], acc[u][1], a.hi, a.lo, c.hi, c.lo);
        if (CB) pair_fma_unnormalised(acc[u][2], acc[u][3], a.hi, a.lo, c.ihi, c.ilo);
        if (CA) {
            pair_fma_unnormalised(acc[u][2], acc[u][3], a.ihi, a.ilo, c.hi, c.lo);
            if (CB) pair_fma_unnormalised(acc[u][0], acc[u][1], -a.ihi, -a.ilo, c.ihi, c.ilo);
        }
        mags[u] = fma_ru(mt, mc, mags[u]);

        rads[u] = fma_ru(mid_bound(mt), c.rad, fma_ru(a.rad, c_bound, rads[u]));
    }
}


template <int CA, int CB>
INLINE void short_product_store(const double (&acc)[4][4], const double (&mags)[4], const double (&rads)[4],
                                int row0, int nrow, double c_rel, double *o_h, double *o_l, double *orad,
                                i64 out_row0, i64 ncol, i64 j)
{
    for (int u = 0; u < 4 && row0 + u < nrow; ++u) {
        const double r = (mags[u] == 0.0 && rads[u] == 0.0)
                             ? 0.0
                             : fma_ru(mags[u], c_rel, add_ru(rads[u], 0x1p-1000));
        const i64 at = (out_row0 + row0 + u) * ncol + j;
        if (CA || CB) {
            CBall z;
            sum_exact(acc[u][0], acc[u][1], z.hi, z.lo);
            sum_exact(acc[u][2], acc[u][3], z.ihi, z.ilo);
            z.rad = r;
            store_ball(o_h, o_l, orad, at, z);
        } else {
            RBall z;
            sum_exact(acc[u][0], acc[u][1], z.hi, z.lo);
            z.rad = r;
            store_ball(o_h, o_l, orad, at, z);
        }
    }
}


template <int CA, int CB>
INLINE void short_product_columns(i64 b_off, i64 a_base, i64 out_row0,
                                  const double *a_h, const double *a_l, const double *a_rd, i64 a_rs, i64 a_ks,
                                  int conj_a, const double *b_h, const double *b_l, const double *b_rd,
                                  i64 b_ks, i64 b_cs, int nrow, i64 ncol, int KLEN, double c_rel,
                                  double *o_h, double *o_l, double *orad)
{
    const i64 j = (i64)blockIdx.x * 128 + threadIdx.x;
    if (j >= ncol) return;
    const int row0 = blockIdx.y * 4;
    double acc[4][4] = {};
    double mags[4] = {};
    double rads[4] = {};
    for (int k = 0; k < KLEN; ++k) {
        const CBall c = load_as_complex(CB, b_h, b_l, b_rd, b_off + k * b_ks + j * b_cs);
        short_product_step<CA, CB>(acc, mags, rads, row0, nrow, a_h, a_l, a_rd, a_base, a_rs, a_ks, k, conj_a, c);
    }
    short_product_store<CA, CB>(acc, mags, rads, row0, nrow, c_rel, o_h, o_l, orad, out_row0, ncol, j);
}


template <int CA, int CB>
__global__ void __launch_bounds__(128)
short_product_direct(const double *a_h, const double *a_l, const double *a_rd, i64 a_rs, i64 a_ks, int conj_a,
                     const double *b_h, const double *b_l, const double *b_rd, i64 b_ks, i64 b_cs,
                     int nrow, i64 ncol, int KLEN, double c_rel, double *o_h, double *o_l, double *orad)
{
    short_product_columns<CA, CB>(0, 0, 0, a_h, a_l, a_rd, a_rs, a_ks, conj_a, b_h, b_l, b_rd, b_ks, b_cs,
                                  nrow, ncol, KLEN, c_rel, o_h, o_l, orad);
}


template <int CA, int CB>
__global__ void __launch_bounds__(128)
short_product_direct_batch(i64 a_zs, i64 b_zs,
                           const double *a_h, const double *a_l, const double *a_rd, i64 a_rs, i64 a_ks,
                           int conj_a, const double *b_h, const double *b_l, const double *b_rd, i64 b_ks,
                           i64 b_cs, int nrow, i64 ncol, int KLEN, double c_rel,
                           double *o_h, double *o_l, double *orad)
{
    const i64 z = blockIdx.z;
    short_product_columns<CA, CB>(z * b_zs, z * a_zs, z * nrow, a_h, a_l, a_rd, a_rs, a_ks, conj_a,
                                  b_h, b_l, b_rd, b_ks, b_cs, nrow, ncol, KLEN, c_rel, o_h, o_l, orad);
}






template <int CB>
__global__ void __launch_bounds__(128)
accumulate_kernel(double *mh, double *ml, double *mr, i64 ld, const i64 *rows, const i64 *cols,
                  const double *b_h, const double *b_l, const double *b_rd, i64 s0, i64 s1, int conj_b,
                  i64 mq, i64 nq, CBall f, int f_kind)
{
    const i64 tq = (i64)blockIdx.x * 128 + threadIdx.x;
    if (tq >= mq * nq) return;
    const i64 i = tq / nq;
    const i64 j = tq % nq;
    CBall x = load_as_complex(CB, b_h, b_l, b_rd, i * s0 + j * s1);
    if (CB && conj_b) x = ball_conj(x);
    if (mag(x) == 0.0 && x.rad == 0.0) return;
    if (f_kind == 0)
        x = ball_mul(x, f);
    else if (f_kind == 1)
        x = ball_mul(x, ball_re(f));
    else if (f_kind == 3)
        x = ball_scale2(x, f.hi);
    const i64 at = (rows ? rows[i] : i) * ld + (cols ? cols[j] : j);
    store_ball(mh, ml, mr, at, ball_add(load_cball(mh, ml, mr, at), x));
}

#endif
