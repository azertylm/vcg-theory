/* Note V44, round 18: projected velocity templates of wide binaries, and the pair likelihood (script 56).
   gcc -O3 -march=native -ffast-math -shared -fPIC -o libwb.so wb_templates.c -lm
   Units: kau, solar masses, velocities in sqrt(G Msun / kau). Radial force g = M B(r) / r^2 (angle-averaged boost B).  */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
typedef struct { uint64_t s[4]; } rng_t;
static inline double rnd(rng_t *g) {
    uint64_t *s = g->s, r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return (r >> 11) * 0x1.0p-53;
}
static void seed_rng(rng_t *g, uint64_t x) {
    for (int i = 0; i < 4; i++) { x += 0x9e3779b97f4a7c15ULL; uint64_t z = x; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; g->s[i] = z ^ (z >> 31); }
}
static inline double lin(const double *f, double x, int n) {
    if (x < 0) x = 0;
    if (x > n - 1.000001) x = n - 1.000001;
    int i = (int)x; double w = x - i;
    return f[i] * (1 - w) + f[i + 1] * w;
}

/* hist[ns][ne][nu]: weight per bin of log s, eccentricity and u = v_sky / sqrt(M / s).
   B and phi (= -int_r^inf B/r^2 dr, times r) are tabulated on ln r = l0 + i dl.  Semi-major axes: a^-slope. */
void orbits(long n, uint64_t seed, double l0, double dl, int nr, const double *B, const double *rphi, double slope, double amin, double amax,
            double ls0, double dls, int ns, int ne, double du, int nu, double *hist) {
    enum { K = 24 };
    rng_t g; seed_rng(&g, seed);
    double la0 = log(amin), la1 = log(amax);
    for (long i = 0; i < n; i++) {
        double la = la0 + (la1 - la0) * rnd(&g), a = exp(la), wa = pow(a, 1 - slope);
        int ie = (int)(i % ne); double e = (ie + rnd(&g)) / ne;
        double Ba = lin(B, (la - l0) / dl, nr), pa = lin(rphi, (la - l0) / dl, nr) / a;
        double vc2 = Ba / a, E2 = vc2 + 2 * pa, L2 = a * a * vc2 * (1 - e * e);
        double r1, r2;
        for (int side = 0; side < 2; side++) {
            double in = la, out = side ? la + log(8.0) : la + log(1e-7);
            for (int k = 0; k < 60; k++) {
                if (E2 - 2 * lin(rphi, (out - l0) / dl, nr) * exp(-out) - L2 * exp(-2 * out) < 0) break;
                out += side ? 0.7 : -3.0;
            }
            for (int k = 0; k < 46; k++) {
                double m = 0.5 * (in + out), f = E2 - 2 * lin(rphi, (m - l0) / dl, nr) * exp(-m) - L2 * exp(-2 * m);
                if (f > 0) in = m; else out = m;
            }
            if (side) r2 = exp(in); else r1 = exp(in);
        }
        double rm = 0.5 * (r1 + r2), D = 0.5 * (r2 - r1), sum = 0, wt[K], ss[K], uu[K], off = rnd(&g);
        for (int k = 0; k < K; k++) {
            double x = M_PI * (k + off) / K, r = rm - D * cos(x), lr = log(r);
            double vt2 = L2 / (r * r), vr2 = E2 - 2 * lin(rphi, (lr - l0) / dl, nr) / r - vt2;
            if (vr2 < 1e-14 * vc2) vr2 = 1e-14 * vc2;
            double vr = sqrt(vr2), vt = sqrt(vt2);
            wt[k] = D > 1e-9 * rm ? D * sin(x) / vr : 1.0;
            sum += wt[k];
            if (rnd(&g) < 0.5) vr = -vr;
            double c = 2 * rnd(&g) - 1, sn = sqrt(1 - c * c), p = 2 * M_PI * rnd(&g), vx = vr * sn + vt * cos(p) * c, vy = vt * sin(p);
            ss[k] = r * sn; uu[k] = sqrt((vx * vx + vy * vy) * ss[k]);
        }
        for (int k = 0; k < K; k++) {
            double x = (log(ss[k]) - ls0) / dls; int is = (int)floor(x), iu = (int)(uu[k] / du);
            if (is >= 0 && is < ns && iu < nu) hist[(is * ne + ie) * (long)nu + iu] += wa * wt[k] / sum;
        }
    }
}

/* V[pair][nu node][amp node][comp][ecc] = observed density of v at the pair, selection ceiling included.
   P, C: density and cumulative tables [amp][mass][sep][ecc][tau][v]; lnM grid and lns grid given by (first, step, n). */
void pair_tensor(long n, int nc, int ne, int nn, int na, int nm, int ns, int nt, int nv, const float *P, const float *C, double dv, double lt0, double dlt,
                 double lm0, double dlm, double ls0, double dls, const double *lm, const double *ls, const double *v, const double *ceil_, const double *tau, const double *nu, float *V) {
    const long stv = nv, stt = (long)nt * stv, ste = (long)ne * stt, sts = (long)ns * ste, stm = (long)nm * sts;
    for (long i = 0; i < n; i++) {
        double xm = (lm[i] - lm0) / dlm, xs = (ls[i] - ls0) / dls;
        if (xm < 0) xm = 0; if (xm > nm - 1.000001) xm = nm - 1.000001;
        if (xs < 0) xs = 0; if (xs > ns - 1.000001) xs = ns - 1.000001;
        int im = (int)xm, is = (int)xs; double wm = xm - im, ws = xs - is;
        for (int c = 0; c < nc; c++) for (int q = 0; q < nn; q++) {
            double xt = (log(tau[i * nc + c] / nu[q]) - lt0) / dlt, xv = v[i] / nu[q] / dv, xc = ceil_[i] / nu[q] / dv;
            if (xt < 0) xt = 0; if (xt > nt - 1.000001) xt = nt - 1.000001;
            if (xv > nv - 1.000001) xv = nv - 1.000001; if (xc > nv - 1.000001) xc = nv - 1.000001;
            int it = (int)xt, iv = (int)xv, ic = (int)xc; double wt = xt - it, wv = xv - iv, wc = xc - ic;
            for (int a = 0; a < na; a++) for (int e = 0; e < ne; e++) {
                double p = 0, z = 0;
                for (int b = 0; b < 8; b++) {
                    double w = ((b & 1) ? wm : 1 - wm) * ((b & 2) ? ws : 1 - ws) * ((b & 4) ? wt : 1 - wt);
                    long o = a * stm + (im + (b & 1)) * sts + (is + ((b >> 1) & 1)) * ste + e * stt + (it + ((b >> 2) & 1)) * stv;
                    p += w * (P[o + iv] * (1 - wv) + P[o + iv + 1] * wv);
                    z += w * (C[o + ic] * (1 - wc) + C[o + ic + 1] * wc);
                }
                V[((((i * nn + q) * na) + a) * nc + c) * (long)ne + e] = (float)(p / nu[q] / (z > 1e-6 ? z : 1e-6));
            }
        }
    }
}

/* ln L. th: nu0, beta, eta0, eta1, w[nc-1], F, A. */
double loglike(long n, int nc, int ne, int nn, int na, const float *V, const double *lm, const double *ls, const double *pch, const double *gch, double nu_0, double dnu, double a_0, double da, const double *th) {
    double eta0 = th[2], eta1 = th[3], F = th[3 + nc], A = th[4 + nc], s = 0, tot = 0;
    float w[16], le[33];
    enum { B = 256 };
    for (int c = 1; c < nc; c++) { w[c] = (float)th[3 + c]; s += th[3 + c]; }
    w[0] = (float)(1 - s);
    for (int e = 1; e <= ne; e++) le[e] = (float)log((double)e / ne);
    double xa = (A - a_0) / da; if (xa < 0) xa = 0; if (xa > na - 1.000001) xa = na - 1.000001;
    int ia = na > 1 ? (int)xa : 0; double wa = na > 1 ? xa - ia : 0;
    const long blk = (long)nc * ne, row = (long)na * blk, pr = nn * row, o1 = na > 1 ? blk : 0;
    float nu[B], z[33]; double L[B];
    for (long i0 = 0; i0 < n; i0 += B) {
        int m = (int)(n - i0 < B ? n - i0 : B);
        for (int k = 0; k < m; k++) nu[k] = expf((float)(th[1] * lm[i0 + k]));
        for (int k = 0; k < m; k++) {
            long i = i0 + k;
            float g = (float)(1 + eta0 + eta1 * (ls[i] - 0.405465108) / 2.302585093); if (g < 0.1f) g = 0.1f;
            z[0] = 0;
            for (int e = 1; e <= ne; e++) z[e] = expf(g * le[e]);
            double xn = (th[0] * nu[k] - nu_0) / dnu; if (xn < 0) xn = 0; if (xn > nn - 1.000001) xn = nn - 1.000001;
            int iq = (int)xn; double wn = xn - iq;
            const float *b0 = V + i * pr + iq * row + ia * blk, *b1 = b0 + o1, *b2 = b0 + row, *b3 = b2 + o1;
            for (int q = 0; q < (int)(2 * blk); q += 16) { __builtin_prefetch(b0 + 6 * pr + q); __builtin_prefetch(b2 + 6 * pr + q); }
            const float c0 = (float)((1 - wn) * (1 - wa)), c1 = (float)((1 - wn) * wa), c2 = (float)(wn * (1 - wa)), c3 = (float)(wn * wa);
            float p = 0;
            for (int c = 0; c < nc; c++) {
                float q = 0; const int j = c * ne;
                for (int e = 0; e < ne; e++) q += (z[e + 1] - z[e]) * (c0 * b0[j + e] + c1 * b1[j + e] + c2 * b2[j + e] + c3 * b3[j + e]);
                p += w[c] * q;
            }
            double f = F * gch[i]; if (f > 0.9) f = 0.9;
            L[k] = (1 - f) * p + f * pch[i] + 1e-30;
        }
        double u = 0;
        for (int k = 0; k < m; k++) u += log(L[k]);
        tot += u;
    }
    return tot;
}
