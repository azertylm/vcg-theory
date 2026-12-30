/* Note V99, tour 49 : flux q de (1 - mu) grad S sur une grille periodique.
   Probleme convexe : q = F(grad S), div q = c (n - n_in), S = S(n) en escalier.
   Newton avec recherche lineaire sur la derivee de l'energie ; si les marches sont trop raides, on part de marches douces
   et on les raidit peu a peu. Compile par scripts/134_tour49_nappes_v99.py : gcc -Ofast -shared -fPIC nappes_v99.c -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>

#define NT 20000
static double T[NT + 2], FMAX, XMAX;

static double flux(double x) { double u = sqrt(2 * x); return x * (1 + u) * exp(-u); }

void prepare(void) {
    XMAX = 2 + sqrt(3.0); FMAX = flux(XMAX);
    for (int i = 0; i <= NT; i++) {
        double q = FMAX * (double)i / NT * (double)i / NT, lo = 0, hi = XMAX;
        for (int k = 0; k < 200; k++) { double m = 0.5 * (lo + hi); if (flux(m) < q) lo = m; else hi = m; }
        T[i] = i ? 0.5 * (lo + hi) / q : 1.0;
    }
    T[NT + 1] = T[NT];
}

typedef struct { double base, d, w; int ne; const double *le; double cl2; } Med;

static void medium(const Med *m, int n, const double *nn, double *s, double *sn) {
    const double nmin = 6.144212353328210e-06, k = 1e8;              /* exp(-12) ; below, a steep line keeps the density positive */
    double y[n], b[n];
    for (int i = 0; i < n; i++) y[i] = log(nn[i] < nmin ? nmin : nn[i]);
    for (int i = 0; i < n; i++) b[i] = m->base * exp(y[i] * (1.0 / 3));
    double p = 4 / m->w, cut = 40 / p;
    for (int i = 0; i < n; i++) {
        double v = b[i], dv = b[i] / 3;
        if (m->d > 0) for (int j = 0; j < m->ne; j++) {
            double z = y[i] - m->le[j];
            if (z < -cut) break;                                     /* the steps are sorted */
            if (z > cut) v += m->d;
            else { double u = 1 / (1 + exp(-p * z)); v += m->d * u; dv += m->d * p * u * (1 - u); }
        }
        if (nn[i] < nmin) { s[i] = v * m->cl2 + k * (nn[i] - nmin); sn[i] = k; }
        else { s[i] = v * m->cl2; sn[i] = dv * m->cl2 / nn[i]; }
    }
}

typedef struct { int n; double *nn, *s, *sn, *gr, *gs, *fi; } St;

static double state(const Med *m, const double *q, const double *nin, double c, double acc, double dx, St *t) {
    int n = t->n; double mx = 0;
    double f1 = 1 / (dx * c), xx[n];
    t->nn[0] = nin[0] + (q[0] - q[n - 1]) * f1;
    for (int i = 1; i < n; i++) t->nn[i] = nin[i] + (q[i] - q[i - 1]) * f1;
    medium(m, n, t->nn, t->s, t->sn);
    for (int i = 0; i < n; i++) {
        double a = fabs(q[i]) / acc;
        if (a < FMAX) {
            double r = sqrt(a / FMAX) * NT; int j = (int)r; double f = r - j;
            xx[i] = a * (T[j] + f * (T[j + 1] - T[j]));
        } else xx[i] = XMAX + (a - FMAX) / 1e-3;
    }
    for (int i = 0; i < n; i++) {
        double x = xx[i], u = sqrt(2 * (x < XMAX ? x : XMAX)), fp = (1 + u - 0.5 * u * u) * exp(-u);
        t->fi[i] = 1 / (fp < 1e-3 ? 1e-3 : fp);
    }
    for (int i = 0; i < n; i++) {
        double x = xx[i];
        t->gs[i] = (t->s[i + 1 < n ? i + 1 : 0] - t->s[i]) / dx;
        t->gr[i] = (q[i] < 0 ? -x : x) * acc - t->gs[i];
        if (fabs(t->gr[i]) > mx) mx = fabs(t->gr[i]);
    }
    return mx;
}

/* symmetric cyclic tridiagonal system: diagonal b, coupling e[i] between i - 1 and i (e[0] between n - 1 and 0) */
static void cyclic(int n, const double *b, const double *e, const double *r, double *x, double *w1, double *w2, double *z) {
    double ga = -b[0], al = e[0];
    double b0 = b[0] - ga, bn = b[n - 1] - al * al / ga;
    double be = b0; x[0] = r[0] / be; z[0] = ga / be;
    for (int i = 1; i < n; i++) {
        w1[i] = e[i] / be;
        be = (i == n - 1 ? bn : b[i]) - e[i] * w1[i];
        x[i] = (r[i] - e[i] * x[i - 1]) / be;
        z[i] = ((i == n - 1 ? al : 0) - e[i] * z[i - 1]) / be;
    }
    for (int i = n - 2; i >= 0; i--) { x[i] -= w1[i + 1] * x[i + 1]; z[i] -= w1[i + 1] * z[i + 1]; }
    double f = (x[0] + al * x[n - 1] / ga) / (1 + z[0] + al * z[n - 1] / ga);
    for (int i = 0; i < n; i++) x[i] -= f * z[i];
    (void)w2;
}

static int newton(const Med *m, double *q, const double *nin, double c, double acc, double dx, double scale, double tol, int nit, St *a, St *b, double *wk, double *err) {
    int n = a->n; double *di = wk, *e = wk + n, *rh = wk + 2 * n, *dq = wk + 3 * n, *q2 = wk + 4 * n, *w1 = wk + 5 * n, *w2 = wk + 6 * n, *z = wk + 7 * n;
    *err = state(m, q, nin, c, acc, dx, a) / scale;
    int it;
    for (it = 0; it < nit && !(*err < tol); it++) {
        double cc = 1 / (c * dx * dx);
        for (int i = 0; i < n; i++) {
            e[i] = -a->sn[i] * cc;
            di[i] = a->fi[i] + (a->sn[i] + a->sn[i + 1 < n ? i + 1 : 0]) * cc;
            rh[i] = -a->gr[i];
        }
        cyclic(n, di, e, rh, dq, w1, w2, z);
        double d0 = 0; for (int i = 0; i < n; i++) d0 += a->gr[i] * dq[i];
        double lo = 0, hi = 1, t = 1, mx = 0;
        for (int k = 0; k < 50; k++) {
            for (int i = 0; i < n; i++) q2[i] = q[i] + t * dq[i];
            mx = state(m, q2, nin, c, acc, dx, b);
            double d1 = 0; for (int i = 0; i < n; i++) d1 += b->gr[i] * dq[i];
            if (d1 > -0.5 * d0) hi = t; else if (d1 < 0.5 * d0 && t < 1) lo = t; else break;
            t = 0.5 * (lo + hi);
        }
        memcpy(q, q2, n * sizeof(double));
        St s = *a; *a = *b; *b = s;
        *err = mx / scale;
    }
    return it;
}

/* returns the number of Newton steps ; q is updated, gs receives grad S on the faces and nn the density rho_K */
int solve_s(int n, double *q, double *gs, double *nn, const double *nin, double c, double acc, double dx, double scale, double tol,
            double base, double d, double w, int ne, const double *le, double cl2, double *err) {
    double *mem = malloc(sizeof(double) * n * 20); St a, b; double *p = mem;
    a.n = b.n = n;
    double **f[] = {&a.nn, &a.s, &a.sn, &a.gr, &a.gs, &a.fi, &b.nn, &b.s, &b.sn, &b.gr, &b.gs, &b.fi};
    for (int i = 0; i < 12; i++) { *f[i] = p; p += n; }
    Med m = {base, d, w, ne, le, cl2};
    int it = newton(&m, q, nin, c, acc, dx, scale, tol, 25, &a, &b, p, err);
    if (!(*err < tol)) {
        const double sm[] = {3.0, 1.5, 0.8, 0.4, 0.2, 0.1, 0.05, 0.025};
        memset(q, 0, n * sizeof(double));
        for (int i = 0; i < 8; i++) if (sm[i] > 1.5 * w) { m.w = sm[i]; it += newton(&m, q, nin, c, acc, dx, scale, tol, 150, &a, &b, p, err); }
        m.w = w; it += newton(&m, q, nin, c, acc, dx, scale, tol, 300, &a, &b, p, err);
    }
    memcpy(gs, a.gs, n * sizeof(double)); memcpy(nn, a.nn, n * sizeof(double));
    free(mem);
    return it;
}
