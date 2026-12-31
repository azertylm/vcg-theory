/* Note V101, tour 51 : poussiere du khronon sur une grille periodique a trois dimensions.
   Equation : n(S) - (1/C) div[(1 - mu) grad S] = n_in, S = c^2 s croissant avec la densite n.
   Methode : multigrille non lineaire (FAS), Gauss-Seidel rouge-noir, equation locale resolue exactement dans chaque cellule.
   Depot et interpolation des particules : nuage dans la cellule (CIC). Compile par scripts/147_tour51_simulation_v101.py. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

typedef long L;
#define ID(i, j, k) (((L)(i) * n + (j)) * n + (k))

static double XMAX, FMAX;
static float *WT; static const int NW = 1 << 14; static const double XTOP = 64.0;        /* (1 - mu) against sqrt(x), x up to XTOP^2/... */

static double flux(double x) { double u = sqrt(2 * x); return x < XMAX ? x * (1 + u) * exp(-u) : FMAX + 1e-3 * (x - XMAX); }

void threads(int n) { omp_set_num_threads(n); }

void prepare(void) {
    XMAX = 2 + sqrt(3.0); FMAX = XMAX * (1 + sqrt(2 * XMAX)) * exp(-sqrt(2 * XMAX));
    WT = malloc(sizeof(float) * (NW + 2));
    for (int i = 0; i <= NW + 1; i++) { double r = XTOP * i / NW, x = r * r; WT[i] = i ? flux(x) / x : 1.0; }
}

static inline double weight(double x2) {                                                     /* x2 = (|grad S| / a a0)^2 */
    double r = sqrt(sqrt(x2)) * (NW / XTOP);
    if (r >= NW) { double x = sqrt(x2); return flux(x) / x; }
    int i = (int)r; double t = r - i;
    return WT[i] + t * (WT[i + 1] - WT[i]);
}

/* medium: nodes uniform in ln n, linear between nodes, linear to zero below the first node */
typedef struct { int m; double y0, h; const double *nn, *ss; double k0; } Med;

/* n + d S(n) = r, exact on the table ; returns S and stores n */
static inline double local(const Med *t, double d, double r, double *nout) {
    if (r <= 0) { *nout = 0; return 0; }
    if (r <= t->nn[0] + d * t->ss[0]) { double v = r / (1 + d * t->k0); *nout = v; return t->k0 * v; }
    int lo = 0, hi = t->m - 1, i;
    double g = *nout > t->nn[0] ? *nout : t->nn[0];
    i = (int)((log(g) - t->y0) / t->h);
    for (int it = 0; it < 60; it++) {
        if (i < lo) i = lo; if (i > hi - 1) i = hi - 1;
        double a = t->nn[i] + d * t->ss[i] - r, b = t->nn[i + 1] + d * t->ss[i + 1] - r;
        if (a <= 0 && b >= 0) { double f = b > a ? -a / (b - a) : 0; *nout = t->nn[i] + f * (t->nn[i + 1] - t->nn[i]); return t->ss[i] + f * (t->ss[i + 1] - t->ss[i]); }
        if (a > 0) hi = i; else lo = i + 1;
        double st = a > 0 ? -a / (b - a) : -b / (b - a) + 1;                                   /* Newton step in units of the grid */
        int j = i + (int)floor(st);
        if (it > 6 || j <= lo || j >= hi) j = (lo + hi) / 2;
        i = j;
        if (hi <= lo) { i = lo < t->m - 1 ? lo : t->m - 2; break; }
    }
    *nout = t->nn[i]; return t->ss[i];
}

static double s_of_n(const Med *t, double v) {
    if (v <= t->nn[0]) return t->k0 * (v > 0 ? v : 0);
    double q = (log(v) - t->y0) / t->h; int i = (int)q; if (i > t->m - 2) i = t->m - 2;
    double f = (v - t->nn[i]) / (t->nn[i + 1] - t->nn[i]);
    return t->ss[i] + f * (t->ss[i + 1] - t->ss[i]);
}

typedef struct { int n; double *S, *N, *R, *T; float *w; } Lev;                                /* R: right-hand side ; T: work */

/* weights of the three faces on the + side of each cell */
static void weights(Lev *q, double dx, double acc) {
    int n = q->n; double *S = q->S; double c = 1 / (dx * acc), c2 = c * c;
#pragma omp parallel for schedule(static)
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
        int ip = i + 1 < n ? i + 1 : 0, im = i ? i - 1 : n - 1, jp = j + 1 < n ? j + 1 : 0, jm = j ? j - 1 : n - 1;
        for (int k = 0; k < n; k++) {
            int kp = k + 1 < n ? k + 1 : 0, km = k ? k - 1 : n - 1; L o = ID(i, j, k);
            double s = S[o], a, b, d;
            double x0 = S[ID(ip, j, k)] - S[ID(im, j, k)], y0 = S[ID(i, jp, k)] - S[ID(i, jm, k)], z0 = S[ID(i, j, kp)] - S[ID(i, j, km)];
            a = S[ID(ip, j, k)] - s; b = 0.25 * (y0 + S[ID(ip, jp, k)] - S[ID(ip, jm, k)]); d = 0.25 * (z0 + S[ID(ip, j, kp)] - S[ID(ip, j, km)]);
            q->w[3 * o] = weight((a * a + b * b + d * d) * c2);
            a = S[ID(i, jp, k)] - s; b = 0.25 * (x0 + S[ID(ip, jp, k)] - S[ID(im, jp, k)]); d = 0.25 * (z0 + S[ID(i, jp, kp)] - S[ID(i, jp, km)]);
            q->w[3 * o + 1] = weight((a * a + b * b + d * d) * c2);
            a = S[ID(i, j, kp)] - s; b = 0.25 * (x0 + S[ID(ip, j, kp)] - S[ID(im, j, kp)]); d = 0.25 * (y0 + S[ID(i, jp, kp)] - S[ID(i, jm, kp)]);
            q->w[3 * o + 2] = weight((a * a + b * b + d * d) * c2);
        }
    }
}

/* one sweep over both colours: e = 1 / (C dx^2) */
static void smooth(Lev *q, const Med *t, double e) {
    int n = q->n; double *S = q->S, *N = q->N, *R = q->R; float *w = q->w;
    for (int col = 0; col < 2; col++)
#pragma omp parallel for schedule(static)
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
            int ip = i + 1 < n ? i + 1 : 0, im = i ? i - 1 : n - 1, jp = j + 1 < n ? j + 1 : 0, jm = j ? j - 1 : n - 1;
            for (int k = (i + j + col) & 1; k < n; k += 2) {
                int kp = k + 1 < n ? k + 1 : 0, km = k ? k - 1 : n - 1; L o = ID(i, j, k), a = ID(im, j, k), b = ID(i, jm, k), c = ID(i, j, km);
                double w1 = w[3 * o], w2 = w[3 * o + 1], w3 = w[3 * o + 2], w4 = w[3 * a], w5 = w[3 * b + 1], w6 = w[3 * c + 2];
                double d = w1 + w2 + w3 + w4 + w5 + w6;
                double s = w1 * S[ID(ip, j, k)] + w2 * S[ID(i, jp, k)] + w3 * S[ID(i, j, kp)] + w4 * S[a] + w5 * S[b] + w6 * S[c];
                S[o] = local(t, e * d, R[o] + e * s, &N[o]);
            }
        }
}

/* T = R - [N - div] ; N must be consistent with S */
static double residual(Lev *q, double e) {
    int n = q->n; double *S = q->S, *N = q->N, *R = q->R, *T = q->T; float *w = q->w; double tot = 0;
#pragma omp parallel for schedule(static) reduction(+ : tot)
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
        int ip = i + 1 < n ? i + 1 : 0, im = i ? i - 1 : n - 1, jp = j + 1 < n ? j + 1 : 0, jm = j ? j - 1 : n - 1;
        for (int k = 0; k < n; k++) {
            int kp = k + 1 < n ? k + 1 : 0, km = k ? k - 1 : n - 1; L o = ID(i, j, k), a = ID(im, j, k), b = ID(i, jm, k), c = ID(i, j, km);
            double s = S[o];
            double v = w[3 * o] * (S[ID(ip, j, k)] - s) + w[3 * o + 1] * (S[ID(i, jp, k)] - s) + w[3 * o + 2] * (S[ID(i, j, kp)] - s)
                     + w[3 * a] * (S[a] - s) + w[3 * b + 1] * (S[b] - s) + w[3 * c + 2] * (S[c] - s);
            T[o] = R[o] - N[o] + e * v; tot += T[o] * T[o];
        }
    }
    return sqrt(tot / ((double)n * n * n));
}

static void vcycle(Lev *q, int lev, int nl, const Med *t, double dx, double C, int pre, int post) {
    double e = 1 / (C * dx * dx);
    if (lev == nl - 1) { for (int i = 0; i < 30; i++) smooth(&q[lev], t, e); return; }
    for (int i = 0; i < pre; i++) smooth(&q[lev], t, e);
    residual(&q[lev], e);
    Lev *f = &q[lev], *g = &q[lev + 1]; int n = f->n, m = g->n;
    /* coarse guess: mean density, S(mean density) ; coarse weights: mean of the four fine faces */
#pragma omp parallel for schedule(static)
    for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) for (int k = 0; k < m; k++) {
        double a = 0, r = 0; double w0 = 0, w1 = 0, w2 = 0;
        for (int x = 0; x < 2; x++) for (int y = 0; y < 2; y++) for (int z = 0; z < 2; z++) {
            L o = ID(2 * i + x, 2 * j + y, 2 * k + z); a += f->N[o]; r += f->T[o];
            if (x) w0 += f->w[3 * o]; if (y) w1 += f->w[3 * o + 1]; if (z) w2 += f->w[3 * o + 2];
        }
        L c = ((L)i * m + j) * m + k;
        g->N[c] = a / 8; g->S[c] = s_of_n(t, a / 8); g->R[c] = r / 8;                               /* R holds the restricted residual for now */
        g->w[3 * c] = w0 / 4; g->w[3 * c + 1] = w1 / 4; g->w[3 * c + 2] = w2 / 4;
    }
    L mm = (L)m * m * m;
    double *rs = malloc(sizeof(double) * mm), *s0 = malloc(sizeof(double) * mm);
    memcpy(rs, g->R, sizeof(double) * mm); memcpy(s0, g->S, sizeof(double) * mm);
    memset(g->R, 0, sizeof(double) * mm);
    residual(g, 1 / (C * 4 * dx * dx));                                                             /* T = -L(guess) */
#pragma omp parallel for schedule(static)
    for (L o = 0; o < mm; o++) g->R[o] = rs[o] - g->T[o];
    vcycle(q, lev + 1, nl, t, 2 * dx, C, pre, post);
#pragma omp parallel for schedule(static)
    for (L o = 0; o < mm; o++) s0[o] = g->S[o] - s0[o];
#pragma omp parallel for schedule(static)
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) {
        int a = i / 2, b = j / 2, c = k / 2, a2 = (a + (i & 1 ? 1 : m - 1)) % m, b2 = (b + (j & 1 ? 1 : m - 1)) % m, c2 = (c + (k & 1 ? 1 : m - 1)) % m;
#define G(x, y, z) s0[((L)(x) * m + (y)) * m + (z)]
        double v = (27 * G(a, b, c) + 9 * (G(a2, b, c) + G(a, b2, c) + G(a, b, c2)) + 3 * (G(a2, b2, c) + G(a2, b, c2) + G(a, b2, c2)) + G(a2, b2, c2)) / 64;
        double s = f->S[ID(i, j, k)] + v;
        f->S[ID(i, j, k)] = s > 0 ? s : 0;
    }
    free(rs); free(s0);
    for (int i = 0; i < post; i++) smooth(&q[lev], t, e);
}

/* S and N are updated ; res receives the residual ; returns its rms. S must hold a first guess. */
double solve(int n, double *S, double *N, double *nin, double *res, double C, double acc, double dx, int cycles, int pre, int post, int m, double y0, double h, const double *nn, const double *ss) {
    Med t = {m, y0, h, nn, ss, ss[0] / nn[0]};
    Lev q[12]; int nl = 0;
    for (int k = n; k >= 4 && nl < 12; k /= 2) {
        L c = (L)k * k * k; q[nl].n = k;
        if (nl) { q[nl].S = malloc(8 * c); q[nl].N = malloc(8 * c); q[nl].R = malloc(8 * c); q[nl].T = malloc(8 * c); } else { q[0].S = S; q[0].N = N; q[0].R = nin; q[0].T = res; }
        q[nl].w = malloc(sizeof(float) * 3 * c); nl++;
        if (k & 1) break;
    }
    double e = 1 / (C * dx * dx), r = 0;
    for (int i = 0; i < cycles; i++) { weights(&q[0], dx, acc); vcycle(q, 0, nl, &t, dx, C, pre, post); }
    weights(&q[0], dx, acc);
    r = residual(&q[0], e);
    for (int l = 0; l < nl; l++) { if (l) { free(q[l].S); free(q[l].N); free(q[l].R); free(q[l].T); } free(q[l].w); }
    return r;
}

/* cloud in cell, positions in cells, mean density 1 */
void deposit(L np, const double *x, int n, double *rho) {
    L nc = (L)n * n * n; int nt = omp_get_max_threads(); double **b = malloc(sizeof(double *) * nt);
#pragma omp parallel
    {
        int me = omp_get_thread_num(); double *r = calloc(nc, sizeof(double)); b[me] = r;
#pragma omp for schedule(static)
        for (L p = 0; p < np; p++) {
            double u = x[3 * p] - 0.5, v = x[3 * p + 1] - 0.5, w = x[3 * p + 2] - 0.5; double fu = floor(u), fv = floor(v), fw = floor(w);
            int i = (((int)fu) % n + n) % n, j = (((int)fv) % n + n) % n, k = (((int)fw) % n + n) % n; u -= fu; v -= fv; w -= fw;
            int i2 = i + 1 < n ? i + 1 : 0, j2 = j + 1 < n ? j + 1 : 0, k2 = k + 1 < n ? k + 1 : 0;
            r[ID(i, j, k)] += (1 - u) * (1 - v) * (1 - w); r[ID(i, j, k2)] += (1 - u) * (1 - v) * w; r[ID(i, j2, k)] += (1 - u) * v * (1 - w); r[ID(i, j2, k2)] += (1 - u) * v * w;
            r[ID(i2, j, k)] += u * (1 - v) * (1 - w); r[ID(i2, j, k2)] += u * (1 - v) * w; r[ID(i2, j2, k)] += u * v * (1 - w); r[ID(i2, j2, k2)] += u * v * w;
        }
    }
    double f = (double)nc / np;
#pragma omp parallel for schedule(static)
    for (L o = 0; o < nc; o++) { double s = 0; for (int a = 0; a < nt; a++) s += b[a][o]; rho[o] = s * f; }
    for (int a = 0; a < nt; a++) free(b[a]);
    free(b);
}

/* v += c * (-grad U)(x), fourth-order differences, cloud in cell */
void kick(L np, const double *x, double *v, int n, const double *U, double dx, double c) {
    float *F = malloc(sizeof(float) * 3 * (L)n * n * n); double h = -c / (12 * dx);
#pragma omp parallel for schedule(static)
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
        int ip = (i + 1) % n, im = (i + n - 1) % n, jp = (j + 1) % n, jm = (j + n - 1) % n, i2 = (i + 2) % n, i3 = (i + n - 2) % n, j2 = (j + 2) % n, j3 = (j + n - 2) % n;
        for (int k = 0; k < n; k++) {
            int kp = k + 1 < n ? k + 1 : 0, km = k ? k - 1 : n - 1, k2 = kp + 1 < n ? kp + 1 : 0, k3 = km ? km - 1 : n - 1; L o = 3 * ID(i, j, k);
            F[o] = h * (8 * (U[ID(ip, j, k)] - U[ID(im, j, k)]) - U[ID(i2, j, k)] + U[ID(i3, j, k)]);
            F[o + 1] = h * (8 * (U[ID(i, jp, k)] - U[ID(i, jm, k)]) - U[ID(i, j2, k)] + U[ID(i, j3, k)]);
            F[o + 2] = h * (8 * (U[ID(i, j, kp)] - U[ID(i, j, km)]) - U[ID(i, j, k2)] + U[ID(i, j, k3)]);
        }
    }
#pragma omp parallel for schedule(static)
    for (L p = 0; p < np; p++) {
        double u = x[3 * p] - 0.5, q = x[3 * p + 1] - 0.5, w = x[3 * p + 2] - 0.5; double fu = floor(u), fv = floor(q), fw = floor(w);
        int i = (((int)fu) % n + n) % n, j = (((int)fv) % n + n) % n, k = (((int)fw) % n + n) % n; u -= fu; q -= fv; w -= fw;
        int i2 = i + 1 < n ? i + 1 : 0, j2 = j + 1 < n ? j + 1 : 0, k2 = k + 1 < n ? k + 1 : 0;
        double c1 = (1 - u) * (1 - q) * (1 - w), c2 = (1 - u) * (1 - q) * w, c3 = (1 - u) * q * (1 - w), c4 = (1 - u) * q * w, c5 = u * (1 - q) * (1 - w), c6 = u * (1 - q) * w, c7 = u * q * (1 - w), c8 = u * q * w;
        float *a1 = F + 3 * ID(i, j, k), *a2 = F + 3 * ID(i, j, k2), *a3 = F + 3 * ID(i, j2, k), *a4 = F + 3 * ID(i, j2, k2), *a5 = F + 3 * ID(i2, j, k), *a6 = F + 3 * ID(i2, j, k2), *a7 = F + 3 * ID(i2, j2, k), *a8 = F + 3 * ID(i2, j2, k2);
        for (int d = 0; d < 3; d++) v[3 * p + d] += c1 * a1[d] + c2 * a2[d] + c3 * a3[d] + c4 * a4[d] + c5 * a5[d] + c6 * a6[d] + c7 * a7[d] + c8 * a8[d];
    }
    free(F);
}

void drift(L np, double *x, const double *v, double c) {
#pragma omp parallel for schedule(static)
    for (L p = 0; p < 3 * np; p++) x[p] += c * v[p];
}
