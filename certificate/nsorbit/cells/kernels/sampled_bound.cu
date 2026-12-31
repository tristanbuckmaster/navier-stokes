









constexpr double UNIT = 0x1p-53;
constexpr int ANGLES = 16;
constexpr int WIDTH = 128;

INLINE double modulus_sq(double2 z) { return add_rn(mul_rn(z.x, z.x), mul_rn(z.y, z.y)); }

INLINE double modulus_l1(double2 z) { return add_rn(fabs(z.x), fabs(z.y)); }

INLINE double2 as_complex(double r) { return make_double2(r, 0.0); }



INLINE bool hermitian_positive(double d1, double d2, double d3, double2 e12, double2 e13, double2 e23)
{
    const double m12 = modulus_sq(e12);
    const double m13 = modulus_sq(e13);
    const double m23 = modulus_sq(e23);
    const double d12 = mul_rn(d1, d2);
    const double minor2 = sub_rn(d12, m12);

    const double triple = add_rn(mul_rn(sub_rn(mul_rn(e12.x, e23.x), mul_rn(e12.y, e23.y)), e13.x),
                                 mul_rn(add_rn(mul_rn(e12.x, e23.y), mul_rn(e12.y, e23.x)), e13.y));
    const double d123 = mul_rn(d12, d3);
    const double w1 = mul_rn(d1, m23);
    const double w2 = mul_rn(d2, m13);
    const double w3 = mul_rn(d3, m12);
    const double minor3 = sub_rn(sub_rn(sub_rn(add_rn(d123, add_rn(triple, triple)), w1), w2), w3);
    const double scale = (((fabs(d123) + ((2.0 * modulus_l1(e12)) * modulus_l1(e13)) * modulus_l1(e23))
                           + fabs(w1)) + fabs(w2)) + fabs(w3);
    const bool two = minor2 > fma_rn(add_rn(fabs(d12), m12), 5.0 * UNIT, 1e-290);
    const bool three = minor3 > fma_rn(scale, 16.0 * UNIT, 1e-290);
    return (d1 > 0) && two && three;
}



INLINE void eigen_range(double d1, double d2, double d3, double2 e12, double2 e13, double2 e23,
                        double& lowest, double& highest)
{
    const double mean = ((d1 + d2) + d3) / 3.0;
    d1 = d1 - mean;
    d2 = d2 - mean;
    d3 = d3 - mean;
    const double m12 = modulus_sq(e12);
    const double m13 = modulus_sq(e13);
    const double m23 = modulus_sq(e23);
    const double rho = sqrt(((((d1 * d1) + (d2 * d2)) + (d3 * d3)) + 2.0 * ((m12 + m13) + m23)) / 6.0);
    const double triple = ((e12.x * e23.x) - (e12.y * e23.y)) * e13.x + ((e12.x * e23.y) + (e12.y * e23.x)) * e13.y;
    const double c = (((((d1 * d2) * d3 + 2.0 * triple) - d1 * m23) - d2 * m13) - d3 * m12)
                     / (((2.0 * rho) * rho) * rho + 1e-300);
    const double theta = acos(fmin(1.0, fmax(-1.0, c))) / 3.0;
    lowest = mean + (2.0 * rho) * cos(theta + (2.0 * M_PI) / 3.0);
    highest = mean + (2.0 * rho) * cos(theta);
}

template <int SHAPE, int COMPLEX>
__global__ void __launch_bounds__(WIDTH)
sampled_extremes(const double2* __restrict__ V, const double2* __restrict__ roots1,
                 const double2* __restrict__ roots2, const int* __restrict__ group_start,
                 int n_harm, int n_groups, int N1, int N2, int mode, double upper, double lower,
                 double* __restrict__ out)
{
    constexpr int NC = (SHAPE == 0) ? 3 : 9;
    extern __shared__ double2 P[];
    __shared__ double best[2][WIDTH];

    const int k = threadIdx.x;
    const int x = blockIdx.x;
    const int a0 = ANGLES * blockIdx.y;
    const int n_angles = min(ANGLES, N1 - a0);
    const double2* Vx = V + (i64)x * n_harm * NC;
    const int slots = n_groups * NC;

    double top = -1e300;
    double bottom = -1e300;
    bool holds = true;


    for (int t = k; t < ANGLES * slots; t += WIDTH) {
        const int a = t % ANGLES;
        const int slot = t / ANGLES;
        const int j = slot / NC;
        const int c = slot - j * NC;
        if (a >= n_angles) continue;
        double re = 0.0, im = 0.0;
        for (int n = group_start[j]; n < group_start[j + 1]; ++n) {
            const double2 v = Vx[(i64)n * NC + c];
            const double2 w = roots1[(i64)n * N1 + a0 + a];
            re = fma_rn(-v.y, w.y, fma_rn(v.x, w.x, re));
            im = fma_rn(v.x, w.y, fma_rn(v.y, w.x, im));
        }
        P[a * slots + slot] = make_double2(re, im);
    }
    __syncthreads();

    for (int t = k; t < n_angles * N2; t += WIDTH) {
        const int a = t / N2;
        const int b = t - a * N2;
        const double2* S = P + a * slots;
        double g[NC], gi[NC];
        for (int c = 0; c < NC; ++c) {
            g[c] = COMPLEX ? S[c].x : 0.0;
            gi[c] = COMPLEX ? S[c].y : 0.0;
        }
        if (!COMPLEX) {

            for (int j = 0; j < n_groups; ++j) {
                const double2 w = roots2[(i64)j * N2 + b];
                for (int c = 0; c < NC; ++c) {
                    const double2 z = S[j * NC + c];
                    g[c] = fma_rn(-z.y, w.y, fma_rn(z.x, w.x, g[c]));
                }
            }
        }
        double lo = 0.0, hi = 0.0;
        if (SHAPE == 0) {

            for (int c = 0; c < 3; ++c) hi = hi + ((g[c] * g[c]) + (gi[c] * gi[c]));
            if (mode == 1) holds = holds && (hi < upper * upper);
        } else if (SHAPE == 2) {
            if (mode == 1) {

                holds = holds
                    && hermitian_positive(g[0] - lower, g[4] - lower, g[8] - lower,
                                          as_complex(g[1]), as_complex(g[2]), as_complex(g[5]))
                    && hermitian_positive(upper - g[0], upper - g[4], upper - g[8],
                                          as_complex(-g[1]), as_complex(-g[2]), as_complex(-g[5]));
            } else {
                eigen_range(g[0], g[4], g[8], as_complex(g[1]), as_complex(g[2]), as_complex(g[5]), lo, hi);
            }
        } else {

            double2 G[3][3];
            for (int r = 0; r < 3; ++r) {
                for (int s = r; s < 3; ++s) {
                    double re = 0.0, im = 0.0;
                    for (int row = 0; row < 9; row += 3) {
                        re = re + g[row + r] * g[row + s];
                        if (COMPLEX) {
                            re = re + gi[row + r] * gi[row + s];
                            im = im + ((g[row + r] * gi[row + s]) - (gi[row + r] * g[row + s]));
                        }
                    }
                    G[r][s] = (mode == 1) ? make_double2(-re, -im) : make_double2(re, im);
                }
            }
            if (mode == 1) {

                const double uu = upper * upper;
                holds = holds && hermitian_positive(uu + G[0][0].x, uu + G[1][1].x, uu + G[2][2].x,
                                                    G[0][1], G[0][2], G[1][2]);
            } else if (((G[0][0].x + G[1][1].x) + G[2][2].x) > top) {
                eigen_range(G[0][0].x, G[1][1].x, G[2][2].x, G[0][1], G[0][2], G[1][2], lo, hi);
            }
        }
        top = fmax(top, hi);
        bottom = fmax(bottom, -lo);
        if (isnan(hi)) top = 1e300;
    }

    if (mode == 1) {
        if (!holds) out[0] = 1.0;
        return;
    }
    best[0][k] = top;
    best[1][k] = bottom;
    __syncthreads();
    if (k < 2) {
        double m = -1e300;
        for (int q = 0; q < WIDTH; ++q) m = fmax(m, best[k][q]);
        out[2 * (blockIdx.y * gridDim.x + blockIdx.x) + k] = m;
    }
}

template <int S, int C>
static int launch_shape(dim3 grid, size_t shared, cudaStream_t stream, const double2* values,
                        const double2* roots1, const double2* roots2, const int* group_start,
                        int n_harm, int n_groups, int n1, int n2, int mode, double upper, double lower,
                        double* out)
{
    sampled_extremes<S, C><<<grid, WIDTH, shared, stream>>>(values, roots1, roots2, group_start,
                                                              n_harm, n_groups, n1, n2, mode,
                                                              upper, lower, out);
    return (int)cudaGetLastError();
}

extern "C" int sampled_bound_launch(int shape, int complex_, const double2* values, const double2* roots1,
                                    const double2* roots2, const int* group_start, int n_points,
                                    int n_harm, int n_groups, int n1, int n2, int mode,
                                    double upper, double lower, double* out, cudaStream_t stream)
{
    const dim3 grid(n_points, (n1 + ANGLES - 1) / ANGLES);
    const size_t shared = (size_t)ANGLES * n_groups * (shape ? 9 : 3) * sizeof(double2);
    if (complex_ == 0) {
        if (shape == 0) return launch_shape<0, 0>(grid, shared, stream, values, roots1, roots2, group_start,
                                                  n_harm, n_groups, n1, n2, mode, upper, lower, out);
        if (shape == 1) return launch_shape<1, 0>(grid, shared, stream, values, roots1, roots2, group_start,
                                                  n_harm, n_groups, n1, n2, mode, upper, lower, out);
        if (shape == 2) return launch_shape<2, 0>(grid, shared, stream, values, roots1, roots2, group_start,
                                                  n_harm, n_groups, n1, n2, mode, upper, lower, out);
    } else if (complex_ == 1) {
        if (shape == 0) return launch_shape<0, 1>(grid, shared, stream, values, roots1, roots2, group_start,
                                                  n_harm, n_groups, n1, n2, mode, upper, lower, out);
        if (shape == 1) return launch_shape<1, 1>(grid, shared, stream, values, roots1, roots2, group_start,
                                                  n_harm, n_groups, n1, n2, mode, upper, lower, out);
    }
    return -1;
}
