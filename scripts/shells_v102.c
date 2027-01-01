/* Note V102, tour 52 : une galaxie a symetrie spherique, poussiere du khronon en coquilles avec moment cinetique.
   Champ : n(S) - (1/C) div[(1 - mu) grad S] = n_in, comme scripts/khronon3d_v101.c, sur des cellules spheriques, par Newton.
   Coordonnees comobiles x (Mpc), v = a^2 dx/dt, temps en Mpc/(km/s). Compile par scripts/150_tour52_coquilles_v102.py. */
#include <math.h>
#include <stdlib.h>
#include <string.h>

static const double PI = 3.14159265358979323846;
static double XMAX, FMAX;
static void prep(void) { XMAX = 2 + sqrt(3.0); FMAX = XMAX * (1 + sqrt(2 * XMAX)) * exp(-sqrt(2 * XMAX)); }
static double flux(double x, double *d) {
    double s = x < 0 ? -1 : 1; x *= s;
    if (x >= XMAX) { *d = 1e-3; return s * (FMAX + 1e-3 * (x - XMAX)); }
    double u = sqrt(2 * x), e = exp(-u); *d = (1 + u - u * u / 2) * e; if (*d < 1e-3) *d = 1e-3;
    return s * x * (1 + u) * e;
}

typedef struct { int m; double y0, h; const double *nn, *ss; } Med;
static int node(const Med *t, double n) { int i = (int)((log(n) - t->y0) / t->h); return i < 0 ? 0 : i > t->m - 2 ? t->m - 2 : i; }
static double s_of_n(const Med *t, double n, double *slope) {                                 /* slope = dS/dn */
    if (n <= t->nn[0]) { *slope = t->ss[0] / t->nn[0]; return *slope * (n > 0 ? n : 0); }
    int i = node(t, n); *slope = (t->ss[i + 1] - t->ss[i]) / (t->nn[i + 1] - t->nn[i]);
    return t->ss[i] + *slope * (n - t->nn[i]);
}

typedef struct { int nc; double *xf, *xc, *V, *A, *d; double *S, *N, *R, *lo, *di, *up, *b, *S1, *N1, *g, *R1; } Grid;

/* n + d S(n) = r, exact on the table (same routine as in khronon3d_v101.c) ; returns S and stores n */
static double local(const Med *t, double d, double r, double *nout) {
    double k0 = t->ss[0] / t->nn[0];
    if (!(r > 0)) { *nout = 0; return 0; }
    if (r <= t->nn[0] + d * t->ss[0]) { double v = r / (1 + d * k0); *nout = v; return k0 * v; }
    int lo = 0, hi = t->m - 1, i = node(t, *nout > t->nn[0] ? *nout : t->nn[0]);
    for (int it = 0; it < 80; it++) {
        if (i < lo) i = lo; if (i > hi - 1) i = hi - 1;
        double a = t->nn[i] + d * t->ss[i] - r, b = t->nn[i + 1] + d * t->ss[i + 1] - r;
        if (a <= 0 && b >= 0) { double f = b > a ? -a / (b - a) : 0; *nout = t->nn[i] + f * (t->nn[i + 1] - t->nn[i]); return t->ss[i] + f * (t->ss[i + 1] - t->ss[i]); }
        if (a > 0) hi = i; else lo = i + 1;
        if (hi <= lo) { i = lo < t->m - 1 ? lo : t->m - 2; break; }
        double z = a > 0 ? i - a / (b - a) : i + 1 - b / (b - a); int j = it > 6 || !(z > lo && z < hi) ? (lo + hi) / 2 : (int)z;
        i = j;
    }
    *nout = t->nn[i]; return t->ss[i];
}

/* residual V (n_in - n) + (1/C) [A F] ; returns the flux error at a face, over acc, mean square per interval of ln x */
static double resid(Grid *q, const double *nin, const double *S, const double *N, double C, double acc, double sout, double *R) {
    int nc = q->nc; double prev = 0, dd, err = 0, cum = 0, vol = 0;
    for (int i = 0; i < nc; i++) {
        double s1 = i + 1 < nc ? S[i + 1] : sout, x = (s1 - S[i]) / q->d[i] / acc, f = q->A[i] * flux(x, &dd) * acc / C;
        R[i] = q->V[i] * (nin[i] - N[i]) + f - prev; prev = f;
        cum += R[i]; double e = cum * C / q->A[i] / acc; double w = q->d[i] / q->xf[i + 1]; err += e * e * w; vol += w;
    }
    return sqrt(err / vol);
}

/* Newton on y = S + k n, k = V / (sum of the weights): the equation of one cell alone is then linear, on slopes and plateaus alike.
   The equation is the minimum of a convex energy: the length of each step is found by bisection on the slope of that energy, so it always goes down.
   Returns the number of steps, the error in *last. */
static int solve(Grid *q, const Med *t, const double *nin, double C, double acc, double sout, double tol, int itmax, double *last) {
    int nc = q->nc, it = 0; double e = resid(q, nin, q->S, q->N, C, acc, sout, q->R), dd, sl, *w = q->g, *sy = q->lo, *k1 = q->up;
    while (it < itmax && e > tol) {
        for (int i = 0; i < nc; i++) { double s1 = i + 1 < nc ? q->S[i + 1] : sout; flux((s1 - q->S[i]) / q->d[i] / acc, &dd); w[i] = q->A[i] * dd / q->d[i] / C; }
        for (int i = 0; i < nc; i++) { double W = w[i] + (i ? w[i - 1] : 0), k = q->V[i] / W; k1[i] = W / q->V[i]; s_of_n(t, q->N[i], &sl); sy[i] = sl / (sl + k); q->di[i] = W; q->b[i] = q->R[i]; }
        for (int i = 1; i < nc; i++) { double m = w[i - 1] * sy[i - 1] / q->di[i - 1]; q->di[i] -= m * w[i - 1] * sy[i]; q->b[i] += m * q->b[i - 1]; }
        q->b[nc - 1] /= q->di[nc - 1];
        for (int i = nc - 2; i >= 0; i--) q->b[i] = (q->b[i] + w[i] * sy[i + 1] * q->b[i + 1]) / q->di[i];
        double p0 = 0, lo = 0, hi = 1, lam = 1, e1 = e;
        for (int i = 0; i < nc; i++) p0 += q->R[i] * sy[i] * q->b[i];
        for (int k = 0; k < 25; k++) {
            for (int i = 0; i < nc; i++) { q->N1[i] = q->N[i]; q->S1[i] = local(t, k1[i], q->N[i] + k1[i] * (q->S[i] + lam * q->b[i]), &q->N1[i]); }
            e1 = resid(q, nin, q->S1, q->N1, C, acc, sout, q->R1);
            double p1 = 0; for (int i = 0; i < nc; i++) { s_of_n(t, q->N1[i], &sl); p1 += q->R1[i] * sl / (sl + 1 / k1[i]) * q->b[i]; }
            if (p1 >= -0.3 * p0 && (p1 <= 0.7 * p0 || lam == 1)) break;                      /* the energy still falls, or hardly rises again */
            if (p1 < 0) hi = lam; else lo = lam;
            lam = 0.5 * (lo + hi);
        }
        memcpy(q->S, q->S1, 8 * nc); memcpy(q->N, q->N1, 8 * nc); memcpy(q->R, q->R1, 8 * nc); e = e1; it++;
    }
    *last = e; return it;
}

static Grid *grid(int nc, double x0, double x1) {
    Grid *q = calloc(1, sizeof(Grid)); q->nc = nc; double **p[] = {&q->xf, &q->xc, &q->V, &q->A, &q->d, &q->S, &q->N, &q->R, &q->lo, &q->di, &q->up, &q->b, &q->S1, &q->N1, &q->g, &q->R1};
    for (int i = 0; i < 16; i++) *p[i] = calloc(nc + 1, 8);
    q->xf[0] = 0; for (int i = 1; i <= nc; i++) q->xf[i] = x0 * pow(x1 / x0, (i - 1.0) / (nc - 1));
    for (int i = 0; i < nc; i++) { double a = q->xf[i], b = q->xf[i + 1]; q->xc[i] = i ? sqrt(a * b) : 0.7 * b; q->V[i] = 4 * PI / 3 * (b * b * b - a * a * a); q->A[i] = 4 * PI * b * b; }
    for (int i = 0; i < nc; i++) q->d[i] = i + 1 < nc ? q->xc[i + 1] - q->xc[i] : q->xf[nc] - q->xc[i];
    return q;
}
static void release(Grid *q) { double *p[] = {q->xf, q->xc, q->V, q->A, q->d, q->S, q->N, q->R, q->lo, q->di, q->up, q->b, q->S1, q->N1, q->g, q->R1}; for (int i = 0; i < 16; i++) free(p[i]); free(q); }

/* first guess: the flux of all the dust, inverted outside in ; the density cannot exceed the one deposited, nor fall below the mean over 100 */
static void guess(Grid *q, const Med *t, const double *nin, double C, double acc, double sout, double nbar) {
    int nc = q->nc; double cum = 0, *f = q->lo, dd, sl;
    for (int i = 0; i < nc; i++) { cum += q->V[i] * (nin[i] - nbar); f[i] = cum * C / q->A[i] / acc; }
    double s = sout;
    for (int i = nc - 1; i >= 0; i--) {
        double u = fabs(f[i]), x; if (u >= FMAX) x = XMAX; else { double lo = 0, hi = XMAX; for (int k = 0; k < 50; k++) { x = 0.5 * (lo + hi); if (flux(x, &dd) < u) lo = x; else hi = x; } }
        s += (f[i] < 0 ? -x : x) * acc * q->d[i]; double n = nin[i] > nbar ? nin[i] : nbar; if (s < 0) s = 0; local(t, 1e15, 1e15 * s, &n);
        double top = 4 * (nin[i] > nbar ? nin[i] : nbar); if (n > top) n = top; if (n < 0.01 * nbar) n = 0.01 * nbar;
        q->N[i] = n; q->S[i] = s_of_n(t, n, &sl);
    }
}

/* the field alone, for the checks: returns S at the centres, dS/dx at the faces and n */
int field(int nc, double x0, double x1, const double *nin, double C, double acc, double sout, double nbar, int m, double y0, double h, const double *nn, const double *ss, double *S, double *dS, double *N, double *xc, double *xf, double *err) {
    prep(); Med t = {m, y0, h, nn, ss}; Grid *q = grid(nc, x0, x1);
    guess(q, &t, nin, C, acc, sout, nbar);
    int it = solve(q, &t, nin, C, acc, sout, 1e-8, 400, err);
    for (int i = 0; i < nc; i++) { S[i] = q->S[i]; N[i] = q->N[i]; xc[i] = q->xc[i]; xf[i] = q->xf[i + 1]; dS[i] = ((i + 1 < nc ? q->S[i + 1] : sout) - q->S[i]) / q->d[i]; }
    release(q); return it;
}

static double cube(double x) { return x * x * x; }

/* Parameters of a run ; every array is given by Python. kind: 0 dust, 1 gas. */
typedef struct {
    int np, nc, steps, m, nout, ngal, khronon, gravity, hold; double x0, x1, G, rhod, rhom, h0, om, ol, rad, a0, od;
    double y0, h, a_avg, j, a_start, a_end, fric, a_fric;
} Par;

/* collisions between shells, empty here ; filled by scripts/shells_v103.c (round 53) */
static void (*HOOK)(const Par *, const Grid *, double, double, double, double *, double *, double *, const double *, const int *) = 0;
static double SOFT = 0, MINSUB = 1e-3, RPARK = 0, MARGIN = 0, RNEAR = 0, CNEAR = 0.05;        /* round 53: length (Mpc) below which the centrifugal force is softened ; shortest substep over dt ; a shell inside RPARK that cannot climb out,
                                                                       even with MARGIN (km/s)^2 more, stays at its radius and is not integrated ; finer substeps inside RNEAR */
static int MAXSUB = 4000;

/* mgal(r) = galaxy baryons inside the physical radius r (table uniform in ln r), times grow(a) ; x200(a), grow(a), wgas(a): tables per step */
int evolve(const Par *p, double *x, double *v, double *L, const double *mass, const double *label, const double *rnd, const int *kind, int *turned, const double *nn, const double *ss,
           const double *lr, const double *mgal, const double *x200, const double *grow, const double *wgas, const double *rout, double *mout, double *mbare, double *gdust, double *stat, double *aturn) {
    prep(); Med t = {p->m, p->y0, p->h, nn, ss}; Grid *q = grid(p->nc, p->x0, p->x1); int nc = p->nc, nsnap = 0; double sl;
    double *md = calloc(nc + 1, 8), *mg = calloc(nc + 1, 8), *nin = calloc(nc, 8), *F = calloc(nc + 1, 8), *Dd = calloc(nc + 1, 8); double lx0 = log(p->x0), dl = log(p->x1 / p->x0) / (nc - 1);
    double la0 = log(p->a_start), dla = (log(p->a_end) - la0) / p->steps, worst = 0, iters = 0; int bad = 0, stages = 0, stale = 0;
    double parked = 0, *W = calloc(nc + 1, 8), *Ps = calloc(6 * (size_t)nc, 8), *Pn = Ps + nc, *Pi = Pn + nc, *Cs = Pi + nc, *Cn = Cs + nc, *mix = Cn + nc;
    for (int k = 0; k < p->nout; k++) mout[k] = mbare[k] = gdust[k] = 0;
    for (int st = 0; st < p->steps; st++) {
        double a = exp(la0 + dla * (st + 0.5)), H = p->h0 * sqrt(p->om / cube(a) + p->rad / (a * a * a * a) + p->ol), dt = dla / H;
        /* masses in cells, cloud in cell in ln x */
        memset(md, 0, 8 * (nc + 1)); memset(mg, 0, 8 * (nc + 1));
        for (int i = 0; i < p->np; i++) {
            double w = mass[i] * (kind[i] ? (label[i] < 0 ? wgas[st] : 1) : 1), *mm = kind[i] ? mg : md, u = x[i] <= p->x0 ? 0 : (log(x[i]) - lx0) / dl + 1; if (u >= nc) continue;
            int c = (int)u; double f = u - c - 0.5; int c2 = f > 0 ? c + 1 : c - 1; f = fabs(f); if (c == 0 || c2 < 0 || c2 >= nc) { mm[c] += w; continue; }
            mm[c] += w * (1 - f); mm[c2] += w * f;
        }
        double c1 = 1.5 * p->h0 * p->h0 * p->od * a * a, acc = a * p->a0, nbar = 1 / cube(a);
        if (p->khronon) {
            double sout = s_of_n(&t, nbar, &sl), e;
            for (int i = 0; i < nc; i++) { nin[i] = md[i] / q->V[i] / p->rhod * nbar; }
            if (!st) guess(q, &t, nin, c1, acc, sout, nbar);
            iters += solve(q, &t, nin, c1, acc, sout, 1e-5, st ? 30 : 400, &e);
            if (e > 1e-4) { guess(q, &t, nin, c1, acc, sout, nbar); iters += solve(q, &t, nin, c1, acc, sout, 1e-5, 200, &e); } 
            if (HOOK) {                                                                        /* round 53: dense centres. From the last good field, the new source is brought in by stages ; if nothing works, the last good field is kept */
                if (e > 1e-4 && st) {
                    double t0 = 0, h = 0.25; memcpy(q->S, Ps, 8 * nc); memcpy(q->N, Pn, 8 * nc);
                    for (int k = 0; k < 60 && t0 < 1; k++) {
                        double t1 = t0 + h < 1 ? t0 + h : 1; for (int i = 0; i < nc; i++) mix[i] = (1 - t1) * Pi[i] + t1 * nin[i];
                        iters += solve(q, &t, mix, c1, acc, sout, 1e-5, 60, &e);
                        if (e > 1e-4) { h *= 0.4; memcpy(q->S, Cs, 8 * nc); memcpy(q->N, Cn, 8 * nc); if (!k || t0 == 0) { memcpy(q->S, Ps, 8 * nc); memcpy(q->N, Pn, 8 * nc); } if (h < 1e-4) break; }
                        else { t0 = t1; h *= 1.6; memcpy(Cs, q->S, 8 * nc); memcpy(Cn, q->N, 8 * nc); }
                    }
                    stages++; if (t0 < 1) { e = 1; stale++; memcpy(q->S, Ps, 8 * nc); memcpy(q->N, Pn, 8 * nc); }
                }
                if (e <= 1e-3) { memcpy(Ps, q->S, 8 * nc); memcpy(Pn, q->N, 8 * nc); memcpy(Pi, nin, 8 * nc); }
            }
            if (e > worst) worst = e; if (e > 1e-3) bad++;
        }
        double cd = 0, cg = 0, sg = grow[st];
        F[0] = 0;
        for (int i = 0; i < nc; i++) {
            cd += md[i]; cg += mg[i]; double xf = q->xf[i + 1];
            double f = p->gravity ? -p->G * (cd + cg - 4 * PI / 3 * p->rhom * cube(xf)) / (a * xf * xf) : 0;
            if (p->khronon) f -= ((i + 1 < nc ? q->S[i + 1] : s_of_n(&t, nbar, &sl)) - q->S[i]) / q->d[i]; Dd[i + 1] = f; F[i + 1] = f;
        }
        /* force of the visible galaxy, known at every radius ; F is for the gas as well, without the khronon term */
        int snap = a >= p->a_avg;
        if (snap) {
            nsnap++;
            double cu = 0, cb = 0; int i = 0;
            for (int k = 0; k < p->nout; k++) {
                double xo = rout[k] / a;
                while (i < nc - 1 && q->xf[i + 1] < xo) { cu += md[i]; cb += (p->khronon ? (q->N[i] - nbar) : 0) * cube(a) * p->rhod * q->V[i]; i++; }
                double fr = (cube(xo) - cube(q->xf[i])) / (cube(q->xf[i + 1]) - cube(q->xf[i]));
                double tot = cu + fr * md[i], gas = 0; mout[k] += tot - 4 * PI / 3 * p->rhod * cube(xo); mbare[k] += cb + fr * (p->khronon ? (q->N[i] - nbar) : 0) * cube(a) * p->rhod * q->V[i];
                double u = xo <= p->x0 ? 0 : (log(xo) - lx0) / dl + 1; int c = (int)u; if (c < nc) { double cc = 0; for (int z = 0; z < c; z++) cc += mg[z]; gas = cc; } gdust[k] += gas;
            }
        }
        int cp = 0;
        if (RPARK > 0) {                                                                       /* Newtonian depth between each face and RPARK */
            while (cp < nc - 1 && q->xf[cp] * a < RPARK) cp++;
            W[cp] = 0; double cu = 0; for (int i = 0; i < cp; i++) cu += md[i] + mg[i];
            for (int i = cp - 1; i >= 0; i--) { double xm = i ? sqrt(q->xf[i] * q->xf[i + 1]) : 0.7 * q->xf[1], mb = 0; cu -= 0.5 * (md[i] + mg[i]);
                if (p->ngal) { double z = (log(a * xm) - lr[0]) / (lr[1] - lr[0]); mb = z < 0 ? mgal[0] * exp(3 * (log(a * xm) - lr[0])) : mgal[(int)z < p->ngal ? (int)z : p->ngal - 1]; }
                W[i] = W[i + 1] + p->G * (cu + mb * sg) / (a * xm * xm) * (i ? q->xf[i + 1] - q->xf[i] : 0.5 * q->xf[1]); cu -= 0.5 * (md[i] + mg[i]); }
        }
        for (int i = 0; i < p->np; i++) {
            double xi = x[i], vi = v[i], left = dt, L2 = L[i] * L[i]; int gas = kind[i];
            if (cp && !gas && turned[i] && a * xi < RPARK) {
                double u = xi <= p->x0 ? xi / p->x0 : (log(xi) - lx0) / dl + 1, vr = vi / a + a * H * xi; int c = (int)u; if (c < cp) { double w = W[c] + (u - c) * (W[c + 1] - W[c]);
                    if (0.5 * (vr * vr + L2 / (a * a * xi * xi)) + MARGIN < w) { x[i] = xi * exp(-dla); v[i] = -a * a * H * x[i]; parked++; continue; } }
            }
            for (int sub = 0; left > 0 && sub < MAXSUB; sub++) {
                double g, hs; int c;
                #define FORCE(X) ({ double X_ = (X), u_ = X_ <= p->x0 ? X_ / p->x0 : (log(X_) - lx0) / dl + 1, r_; if (u_ > nc) u_ = nc; c = (int)u_; if (c >= nc) c = nc - 1; r_ = u_ - c; \
                    double f_ = F[c] + r_ * (F[c + 1] - F[c]); \
                    if (gas && p->khronon) { double s0 = c ? ((c < nc ? q->S[c] : 0) - q->S[c - 1]) / q->d[c - 1] : 0, s1 = ((c + 1 < nc ? q->S[c + 1] : q->S[c]) - q->S[c]) / q->d[c]; f_ += s0 + r_ * (s1 - s0); } \
                    if (p->ngal) { double z_ = (log(a * X_) - lr[0]) / (lr[1] - lr[0]), mb_; if (z_ < 0) mb_ = mgal[0] * exp(3 * (log(a * X_) - lr[0])); else { int k_ = (int)z_; if (k_ > p->ngal - 2) mb_ = mgal[p->ngal - 1]; else mb_ = mgal[k_] + (z_ - k_) * (mgal[k_ + 1] - mgal[k_]); } f_ -= p->G * mb_ * sg / (a * X_ * X_); } \
                    f_ + (SOFT > 0 ? L2 * X_ / (a * a * (X_ * X_ + SOFT * SOFT / (a * a)) * (X_ * X_ + SOFT * SOFT / (a * a))) : L2 / (a * a * X_ * X_ * X_)); })
                g = FORCE(xi); double xs = xi + SOFT / a, cs = a * xi < RNEAR ? CNEAR : 0.05, tv = cs * xs * a * a / (fabs(vi) + 1e-30), tg = 2 * cs * a * sqrt(xs / (fabs(g) + 1e-30)); hs = tv < tg ? tv : tg; if (hs > left) hs = left; if (hs < dt * MINSUB) hs = dt * MINSUB < left ? dt * MINSUB : left;
                vi += 0.5 * hs * g; xi += hs * vi / (a * a); if (xi < 0) { xi = -xi; vi = -vi; } if (xi < 1e-7) xi = 1e-7; g = FORCE(xi); vi += 0.5 * hs * g; left -= hs;
            }
            if (gas && p->hold && xi < x200[st]) { xi = x200[st]; vi = 0; }
            if (!turned[i] && vi / a + a * H * xi < 0) {                                       /* turnaround: the shell receives its angular momentum */
                turned[i] = 1; double r = a * xi, ml = fabs(label[i]), vt2 = p->j * p->j * p->G * ml / r * rnd[i], vc = 0.8 * p->G * ml / r; if (vt2 > vc) vt2 = vc; L[i] = gas ? 0 : r * sqrt(vt2);
                if (aturn) aturn[i] = a;
            }
            if (p->fric > 0 && !gas && turned[i] && a > p->a_fric) { double fc = exp(-dt * p->fric), vp = (vi / a + a * H * xi) * fc; vi = a * (vp - a * H * xi); L[i] *= fc; }   /* only in the controls */
            x[i] = xi; v[i] = vi;
        }
        if (HOOK) HOOK(p, q, a, H, dt, x, v, L, mass, kind);
    }
    for (int k = 0; k < p->nout; k++) { mout[k] /= nsnap ? nsnap : 1; mbare[k] /= nsnap ? nsnap : 1; gdust[k] /= nsnap ? nsnap : 1; }
    stat[0] = worst; stat[1] = iters; stat[2] = bad; stat[3] = nsnap; stat[4] = stages; stat[5] = stale; stat[6] = parked / p->steps;
    free(md); free(mg); free(nin); free(F); free(Dd); free(Ps); free(W); release(q); return 0;
}
