/* Note V107, tour 57: a spherical halo that condenses while its energy is conserved.
 * Units: Mpc, Msun, km/s ; time in Mpc/(km/s) = 977.79 Gyr.
 * glued():  one set of shells, condensed fraction f in each shell, heat conduction (Balberg, Shapiro and Inagaki 2002, equations 3, 10 and 13), Bose statistics.
 * loose():  shells of normal gas + one condensate in its own equilibrium (equation of state with phonons, beta = 2, or polytrope P = K rho^3).
 * At every step the energy lost or gained by the new equilibrium is given back to the normal gas: total energy is constant.
 * gcc -O3 -march=native -shared -fPIC -o condense_v107.so condense_v107.c -lm */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define PI 3.14159265358979323846
#define NMAX 700
#define Z32 2.612375
#define TH1 0.513512                       /* zeta(5/2) / zeta(3/2) */

typedef struct {                           /* physics */
    double G, K, sm, m4, rho_ev, clight;   /* K of P = K rho_c^3 ; sm = sigma/m in Mpc^2/Msun ; m^4 in eV^4 ; Msun/Mpc^3 in eV^4 ; c in km/s */
    double ca, cb, kappa;                  /* conduction constants and a multiplier for the controls */
    double bose;                           /* 1: Bose statistics and enhancement ; 0: ordinary collisions */
    double smfp;                           /* 1: both regimes ; 0: long mean free path only */
    double ky, kr, kp, a0, yedge;          /* phonon equation of state (script 162) ; a0 in (km/s)^2/Mpc */
    int phon, ntab; double ly0, dly; const double *xt; int nneg; const double *xn;
    int nb; const double *lrb, *mb;        /* atoms: uniform grid in ln r, enclosed mass */
} Phys;

static double mbar(const Phys *p, double r) {
    double u = (log(r) - p->lrb[0]) / (p->lrb[1] - p->lrb[0]);
    if (u <= 0) return p->mb[0] * pow(r / exp(p->lrb[0]), 3);
    int i = (int)u; if (i >= p->nb - 1) return p->mb[p->nb - 1];
    u -= i; return p->mb[i] * (1 - u) + p->mb[i + 1] * u;
}

/* ---- Bose gas ---- */
static double rhocrit(const Phys *p, double tau) { return Z32 * p->m4 * pow(tau / (2 * PI * p->clight * p->clight), 1.5) / p->rho_ev; }
/* P/rho^(5/3) at the threshold */
static double acrit(const Phys *p) { return TH1 * 2 * PI * p->clight * p->clight * pow(p->rho_ev / (Z32 * p->m4), 2. / 3); }
/* P/(rho tau) of the normal gas as a function of q = (P/rho^(5/3)) / acrit */
static double thq(const Phys *p, double q) {
    if (!p->bose) return 1;
    if (q <= 1) return TH1;
    static double lq[200], th[200]; static int ok = 0;
#pragma omp critical
    if (!ok) {
        for (int i = 0; i < 200; i++) {
            double z = 1 - pow(i / 199., 3) * 0.9999, a = 0, b = 0, t = z;
            if (i) { for (int k = 1; k < 20000; k++) { a += t / (k * sqrt((double)k)); b += t / (k * (double)k * sqrt((double)k)); t *= z; if (t < 1e-14) break; } }
            else { a = Z32; b = TH1 * Z32; }
            lq[i] = log(b / (TH1 * Z32) * pow(Z32 / a, 5. / 3)); th[i] = b / a;
        }
        ok = 1;
    }
    double l = log(q); if (l >= lq[199]) return 1;
    int a = 0, b = 199; while (b - a > 1) { int c = (a + b) / 2; if (lq[c] <= l) a = c; else b = c; }
    return th[a] + (th[b] - th[a]) * (l - lq[a]) / (lq[b] - lq[a]);
}
/* collision rate ; rho: what is hit ; rhon: normal gas, gives the occupation of the waves ; s2: one-dimensional dispersion squared */
static double rate(const Phys *p, double rho, double rhon, double s2) {
    double v = sqrt(3 * s2), n = p->bose ? rhon * p->rho_ev / p->m4 * pow(2 * PI * p->clight / v, 3) : 0;
    if (!p->bose) return p->ca * p->sm * rho * sqrt(s2);
    return p->sm * rho * v * (1 + n);
}

/* ---- hydrostatic shells: P_j = A_j rho_j^(5/3) + K (f_j rho_j)^3, external enclosed mass me[i] at r[i] interpolated by a callback table ---- */
typedef struct { int n; double *m, *A, *f, *r; } Sh;   /* r[0]=0, r[1..n] ; shells 1..n stored at index j=1..n */
typedef double (*Ext)(void *, double);
static double vol(const double *r, int j) { return 4 * PI / 3 * (r[j] * r[j] * r[j] - r[j - 1] * r[j - 1] * r[j - 1]); }

static int relax(const Phys *p, Sh *s, Ext ext, void *ctx, double tol) {
    int n = s->n; double *r = s->r;
    double Me[NMAX + 2], a[NMAX + 2], b[NMAX + 2], c[NMAX + 2], d[NMAX + 2], P[NMAX + 2], G1[NMAX + 2], V[NMAX + 2];
    Me[0] = 0; for (int j = 1; j <= n; j++) Me[j] = Me[j - 1] + s->m[j];
    for (int it = 0; it < 200; it++) {
        for (int j = 1; j <= n; j++) {
            V[j] = vol(r, j); double rho = s->m[j] / V[j], pn = s->A[j] * pow(rho, 5. / 3), pc = p->K * pow(s->f[j] * rho, 3);
            P[j] = pn + pc; G1[j] = (5. / 3 * pn + 3 * pc) / V[j];   /* -dP/dV */
        }
        P[n + 1] = 0; G1[n + 1] = 0;
        double worst = 0;
        for (int i = 1; i <= n; i++) {
            double mb = i < n ? 0.5 * (s->m[i] + s->m[i + 1]) : 0.5 * s->m[i], R = r[i], S = 4 * PI * R * R, M = Me[i] + ext(ctx, R), h = 1e-4 * R;
            double dM = (ext(ctx, R + h) - ext(ctx, R - h)) / (2 * h), g = p->G * mb / (R * R);
            double F = S * (P[i] - P[i + 1]) - g * M;
            double Sm = 4 * PI * r[i - 1] * r[i - 1], Sp = i < n ? 4 * PI * r[i + 1] * r[i + 1] : 0;
            a[i] = S * G1[i] * Sm; c[i] = S * G1[i + 1] * Sp;
            b[i] = -S * (G1[i] + G1[i + 1]) * S + 2 * S / R * (P[i] - P[i + 1]) + 2 * g * M / R - g * dM;
            d[i] = -F; double w = fabs(F) / (g * M + 1e-300); if (w > worst) worst = w;
        }
        if (worst < tol) return it;
        for (int i = 2; i <= n; i++) { double w = a[i] / b[i - 1]; b[i] -= w * c[i - 1]; d[i] -= w * d[i - 1]; }
        double x[NMAX + 2]; x[n] = d[n] / b[n]; for (int i = n - 1; i >= 1; i--) x[i] = (d[i] - c[i] * x[i + 1]) / b[i];
        double lam = 1;
        for (int i = 1; i <= n; i++) {
            double gap = r[i] - r[i - 1], dg = x[i] - (i > 1 ? x[i - 1] : 0);
            if (lam * dg < -0.4 * gap) lam = -0.4 * gap / dg;
            if (lam * dg > 1.5 * gap) lam = 1.5 * gap / dg;
        }
        for (int i = 1; i <= n; i++) r[i] += lam * x[i];
    }
    return -1;
}
static double ekin(const Sh *s) { double e = 0; for (int j = 1; j <= s->n; j++) e += 1.5 * s->A[j] * s->m[j] * pow(s->m[j] / vol(s->r, j), 2. / 3); return e; }

/* potential of the atoms at r, zero at infinity: table on the grid of the atoms */
typedef struct { const Phys *p; double phib[4000]; } Bar;
static void bar_init(Bar *b, const Phys *p) {
    b->p = p; int n = p->nb; double h = p->lrb[1] - p->lrb[0];
    b->phib[n - 1] = -p->G * p->mb[n - 1] / exp(p->lrb[n - 1]);
    for (int i = n - 2; i >= 0; i--) b->phib[i] = b->phib[i + 1] - 0.5 * h * p->G * (p->mb[i] / exp(p->lrb[i]) + p->mb[i + 1] / exp(p->lrb[i + 1]));
}
static double tabv(const Phys *p, const double *t, double r) {
    double u = (log(r) - p->lrb[0]) / (p->lrb[1] - p->lrb[0]); if (u <= 0) return t[0];
    int i = (int)u; if (i >= p->nb - 1) return t[p->nb - 1] * exp(p->lrb[p->nb - 1]) / r; u -= i; return t[i] * (1 - u) + t[i + 1] * u;
}
static double eshell(const Phys *p, const Bar *b, const Sh *s) {   /* self gravity and atoms */
    double e = 0, M = 0;
    for (int i = 1; i <= s->n; i++) { M += s->m[i]; double mb = i < s->n ? 0.5 * (s->m[i] + s->m[i + 1]) : 0.5 * s->m[i]; e += mb * (-p->G * M / s->r[i] + tabv(p, b->phib, s->r[i])); }
    return e;
}
static double ext_bar(void *c, double r) { return mbar((const Phys *)c, r); }

/* ---- scenario 1: glued ---- */
static double etot_glued(const Phys *p, const Bar *b, const Sh *s) {
    double e = ekin(s) + eshell(p, b, s);
    for (int j = 1; j <= s->n; j++) { double rho = s->m[j] / vol(s->r, j); e += 0.5 * p->K * pow(s->f[j], 3) * rho * rho * s->m[j]; }
    return e;
}
/* hist: nh rows of (t, central density, central dispersion squared, central t_r, energy error) */
int glued(const Phys *p, int n, double *m, double *A, double *f, double *r, double tend, double *hist, int nh, double *err, double dens_stop, double eps) {
    Sh s = {n, m, A, f, r}; Bar *b = malloc(sizeof(Bar)); bar_init(b, p);
    relax(p, &s, ext_bar, (void *)p, 1e-9);
    double e0 = etot_glued(p, b, &s), t = 0, dt = 1e-7, ac = acrit(p), A0[NMAX + 2], f0[NMAX + 2], r0[NMAX + 2]; int step = 0, ih = 0; double tnext = 0;
    *err = 0;
    while (t < tend && step < 2000000) {
        if (t + dt > tend) dt = tend - t;
        memcpy(A0, A, sizeof(double) * (n + 1)); memcpy(f0, f, sizeof(double) * (n + 1)); memcpy(r0, r, sizeof(double) * (n + 1));
        double rho[NMAX + 2], e[NMAX + 2], th[NMAX + 2], tau[NMAX + 2], s2[NMAX + 2], tr[NMAX + 2], c[NMAX + 2], rm[NMAX + 2], big = 0;
        for (int j = 1; j <= n; j++) {
            rho[j] = m[j] / vol(r, j); e[j] = 1.5 * A[j] * pow(rho[j], 2. / 3); rm[j] = pow(0.5 * (pow(r[j], 3) + pow(r[j - 1], 3)), 1. / 3);
            double rn = (1 - f[j]) * rho[j]; s2[j] = e[j] / (1.5 * (1 - f[j])); tr[j] = 1 / rate(p, rho[j], rn, s2[j]);
            /* condensation at constant volume and energy */
            if (p->bose) {
                double et = e[j] + 0.5 * p->K * pow(f[j], 3) * rho[j] * rho[j], lo = 0, hi = 1 - 1e-6;
                double fm = pow(fmax(et - 0.05 * et, 0) / (0.5 * p->K * rho[j] * rho[j] + 1e-300), 1. / 3); if (hi > fm) hi = fm;
                for (int k = 0; k < 50; k++) { double q = 0.5 * (lo + hi), ek = et - 0.5 * p->K * q * q * q * rho[j] * rho[j]; if ((1 - q) * rho[j] > rhocrit(p, ek / (1.5 * (1 - q)) / TH1)) lo = q; else hi = q; }
                double te = tr[j] + 1 / sqrt(p->G * rho[j]), df = (lo - f[j]) * (1 - exp(-dt / te));
                if (fabs(df) > big * eps * 5) big = fabs(df) / (eps * 5);
                f[j] += df; double en = et - 0.5 * p->K * pow(f[j], 3) * rho[j] * rho[j];
                double w = fabs(en / e[j] - 1) / (4 * eps); if (w > big) big = w;
                e[j] = en; rn = (1 - f[j]) * rho[j]; s2[j] = e[j] / (1.5 * (1 - f[j]));
            }
            th[j] = f[j] > 1e-9 ? (p->bose ? TH1 : 1) : thq(p, s2[j] / pow(rn, 2. / 3) / ac); tau[j] = s2[j] / th[j]; c[j] = 1.5 * (1 - f[j]) * th[j] * m[j];
        }
        /* implicit conduction */
        double k[NMAX + 2], al[NMAX + 2] = {0}, be[NMAX + 2] = {0}, ga[NMAX + 2] = {0}, x[NMAX + 2] = {0};
        for (int i = 1; i < n; i++) {
            double w = 0; for (int q = i; q <= i + 1; q++) { double v = sqrt(s2[q]), H2 = s2[q] / (4 * PI * p->G * rho[q]), sh = p->smfp > 0 ? 1 / (p->ca * v * tr[q]) : 0; w += 0.5 * 1.5 * p->cb * (1 - f[q]) * rho[q] * v / (sh + v * tr[q] / H2); }
            k[i] = p->kappa * 4 * PI * r[i] * r[i] * w / (rm[i + 1] - rm[i]);
        }
        k[0] = k[n] = 0;
        for (int j = 1; j <= n; j++) { al[j] = -dt * k[j - 1]; ga[j] = -dt * k[j]; be[j] = c[j] + dt * (k[j - 1] + k[j]); x[j] = c[j] * tau[j]; }
        for (int j = 2; j <= n; j++) { double w = al[j] / be[j - 1]; be[j] -= w * ga[j - 1]; x[j] -= w * x[j - 1]; }
        x[n] /= be[n]; for (int j = n - 1; j >= 1; j--) x[j] = (x[j] - ga[j] * x[j + 1]) / be[j];
        for (int j = 1; j <= n; j++) { double w = fabs(x[j] / tau[j] - 1) / (4 * eps); if (w > big) big = w; }
        if (big > 2 && dt > 1e-13) { dt *= fmax(0.2, 1 / big); memcpy(A, A0, sizeof(double) * (n + 1)); memcpy(f, f0, sizeof(double) * (n + 1)); continue; }
        for (int j = 1; j <= n; j++) A[j] = c[j] * x[j] / m[j] / 1.5 / pow(rho[j], 2. / 3);
        /* new equilibrium, energy given back */
        int ok = 0;
        for (int q = 0; q < 4; q++) { ok = relax(p, &s, ext_bar, (void *)p, 1e-9); if (ok < 0) break; double d = e0 - etot_glued(p, b, &s); if (fabs(d) < 1e-9 * fabs(e0)) break; double ek = ekin(&s); for (int j = 1; j <= n; j++) A[j] *= 1 + d / ek; }
        if (ok < 0) { memcpy(A, A0, sizeof(double) * (n + 1)); memcpy(f, f0, sizeof(double) * (n + 1)); memcpy(r, r0, sizeof(double) * (n + 1)); dt *= 0.3; if (dt < 1e-14) break; continue; }
        t += dt; step++;
        if (ih < nh && (t >= tnext || t >= tend)) { hist[5 * ih] = t; hist[5 * ih + 1] = rho[1]; hist[5 * ih + 2] = s2[1]; hist[5 * ih + 3] = tr[1]; hist[5 * ih + 4] = (etot_glued(p, b, &s) - e0) / fabs(e0); ih++; tnext = t + tend / nh * 0.5; }
        if (dens_stop > 0 && rho[1] > dens_stop) { if (ih < nh) { hist[5 * ih] = t; hist[5 * ih + 1] = rho[1]; hist[5 * ih + 2] = s2[1]; hist[5 * ih + 3] = tr[1]; hist[5 * ih + 4] = 0; ih++; } break; }
        if (dens_stop > 0 && rho[1] > 30 * hist[1]) tnext = 0;
        dt *= fmin(1.3, 1 / fmax(big, 1e-3)); if (dt > tend * eps / 10) dt = tend * eps / 10;
    }
    *err = (etot_glued(p, b, &s) - e0) / fabs(e0); free(b);
    return ih;
}

/* ---- scenario 2: loose. Condensate on a fixed grid in ln r ---- */
typedef struct { const Phys *p; int n; double l0, h; double r[NMAX], Mn[NMAX], Mc[NMAX], psi[NMAX], rho[NMAX], pr[NMAX], aph[NMAX], phic[NMAX], psi0, mass; } Core;

static double xof(const Phys *p, double y) {
    if (y <= 0) { double u = (y - p->yedge) / (-p->yedge) * (p->nneg - 1); if (u <= 0) return p->xn[0]; int i = (int)u; if (i >= p->nneg - 1) return p->xn[p->nneg - 1]; u -= i; return p->xn[i] * (1 - u) + p->xn[i + 1] * u; }
    double u = (log(y) - p->ly0) / p->dly; if (u <= 0) return 1; int i = (int)u; if (i >= p->ntab - 1) i = p->ntab - 2; u -= i; return exp(p->xt[i] * (1 - u) + p->xt[i + 1] * u);
}
/* density, radial pressure and phonon acceleration ; psi: potential in (km/s)^2 */
static void state(const Phys *p, double psi, double ab, double *rho, double *pr, double *aph) {
    if (!p->phon) { if (psi <= 0) { *rho = *pr = *aph = 0; return; } *rho = sqrt(psi / (1.5 * p->K)); *pr = p->K * pow(*rho, 3); *aph = 0; return; }
    double y = p->ky * psi / (p->clight * p->clight) / ab;
    if (y <= p->yedge * (1 - 1e-9)) { *rho = *pr = *aph = 0; return; }
    double x = xof(p, y), d = sqrt(y + x); *rho = p->kr * sqrt(p->a0 * ab) * (3 * y + x) / d; if (*rho < 0) *rho = 0;
    *pr = p->kp * sqrt(p->a0) * pow(ab, 1.5) * ((y - x) * d + 2 * x * (d - (y - x) / (2 * d))); *aph = sqrt(p->a0 * ab * x);
}
static double core_try(Core *c, double psi0) {
    const Phys *p = c->p; double psi = psi0, M = 0; double rho, pr, aph;
    for (int i = 0; i < c->n; i++) {
        double r = c->r[i], mb = mbar(p, r), ab = fmax(p->G * mb / (r * r), 1e-6);
        state(p, psi, ab, &rho, &pr, &aph); if (i == 0) M = 4 * PI / 3 * r * r * r * rho;
        c->psi[i] = psi; c->rho[i] = rho; c->pr[i] = pr; c->aph[i] = aph; c->Mc[i] = M;
        if (i == c->n - 1) break;
        if (rho <= 0 && i > 0) { for (int k = i + 1; k < c->n; k++) { c->psi[k] = psi; c->rho[k] = c->pr[k] = c->aph[k] = 0; c->Mc[k] = M; } break; }
        double r1 = c->r[i + 1], h = r1 - r, rm = 0.5 * (r + r1), pm = psi - 0.5 * h * p->G * (M + mb + c->Mn[i]) / (r * r), mm = M + 0.5 * h * 4 * PI * r * r * rho, mbm = mbar(p, rm), q, a;
        state(p, pm, fmax(p->G * mbm / (rm * rm), 1e-6), &rho, &q, &a);
        psi -= h * p->G * (mm + mbm + 0.5 * (c->Mn[i] + c->Mn[i + 1])) / (rm * rm); M += h * 4 * PI * rm * rm * rho;
    }
    return M;
}
static void core_solve(Core *c, double target) {
    c->mass = target;
    if (target <= 0) { memset(c->Mc, 0, sizeof c->Mc); memset(c->rho, 0, sizeof c->rho); memset(c->pr, 0, sizeof c->pr); memset(c->aph, 0, sizeof c->aph); for (int i = 0; i < c->n; i++) c->psi[i] = -1; memset(c->phic, 0, sizeof c->phic); return; }
    double a = c->psi0 > 0 ? c->psi0 * 0.9 : 1e-2, b = a * 1.25, fa = core_try(c, a), fb;
    int k = 0; while (fa > target && a > 1e-6) { a *= 0.6; fa = core_try(c, a); }
    if (fa > target) {                     /* smaller than the smallest core with phonons: the same core, thinner */
        c->psi0 = a; double q = target / fa; for (int i = 0; i < c->n; i++) { c->Mc[i] *= q; c->rho[i] *= q; c->pr[i] *= q; c->aph[i] *= q; }
        goto potential;
    }
    b = a * 1.25; fb = core_try(c, b); k = 0; while (fb < target && k++ < 200) { a = b; fa = fb; b *= 1.5; fb = core_try(c, b); }
    double x = b;
    for (int i = 0; i < 60; i++) {
        x = fb > fa ? a + (b - a) * (target - fa) / (fb - fa) : 0.5 * (a + b); if (i % 3 == 2) x = 0.5 * (a + b);
        double fx = core_try(c, x); if (fabs(fx / target - 1) < 1e-9 || (b - a) < 1e-13 * b) break; if (fx < target) { a = x; fa = fx; } else { b = x; fb = fx; }
    }
    c->psi0 = x; double s = target / c->Mc[c->n - 1]; for (int i = 0; i < c->n; i++) { c->Mc[i] *= s; }
potential:
    c->phic[c->n - 1] = -c->p->G * target / c->r[c->n - 1];
    for (int i = c->n - 2; i >= 0; i--) c->phic[i] = c->phic[i + 1] - 0.5 * c->h * c->p->G * (c->Mc[i] / c->r[i] + c->Mc[i + 1] / c->r[i + 1]);
}
static double cint(const Core *c, const double *t, double r, int mass) {
    double u = (log(r) - c->l0) / c->h; if (u <= 0) return mass ? t[0] * pow(r / c->r[0], 3) : t[0]; int i = (int)u; if (i >= c->n - 1) return mass ? t[c->n - 1] : t[c->n - 1] * c->r[c->n - 1] / r; u -= i; return t[i] * (1 - u) + t[i + 1] * u;
}
static double ext_both(void *v, double r) { Core *c = v; return mbar(c->p, r) + cint(c, c->Mc, r, 1); }
static void mn_grid(Core *c, const Sh *s) {
    int j = 1; double M = 0;
    for (int i = 0; i < c->n; i++) { double r = c->r[i]; while (j <= s->n && s->r[j] < r) { M += s->m[j]; j++; } c->Mn[i] = j > s->n ? M : M + s->m[j] * (r * r * r - pow(s->r[j - 1], 3)) / (pow(s->r[j], 3) - pow(s->r[j - 1], 3)); }
}
static double ecore(const Core *c, const Bar *b) {     /* self gravity, atoms, internal energy (P_r / 2), phonons with atoms */
    const Phys *p = c->p; double e = 0, w = 0, pot = 0, last = 0;
    if (c->mass <= 0) return 0;
    for (int i = 1; i < c->n; i++) {
        double d = c->Mc[i] - c->Mc[i - 1];
        e += d * 0.5 * (-p->G * (c->Mc[i] / c->r[i] + c->Mc[i - 1] / c->r[i - 1]) + tabv(p, b->phib, c->r[i]) + tabv(p, b->phib, c->r[i - 1]));
        w += 0.5 * c->h * 4 * PI * (pow(c->r[i], 3) * 0.5 * c->pr[i] + pow(c->r[i - 1], 3) * 0.5 * c->pr[i - 1]);
    }
    if (p->phon) for (int i = c->n - 1; i >= 1; i--) { double q = 0.5 * c->h * (c->aph[i] * c->r[i] + c->aph[i - 1] * c->r[i - 1]); last = pot; pot += q; w -= (mbar(p, c->r[i]) - mbar(p, c->r[i - 1])) * 0.5 * (pot + last); }
    if (p->phon) w -= mbar(p, c->r[0]) * pot;
    return e + w;
}
static int both(const Phys *p, Sh *s, Core *c, double Mc) {
    double old = 0; int ok = 0;
    for (int it = 0; it < 60; it++) {
        mn_grid(c, s); core_solve(c, Mc); ok = relax(p, s, ext_both, c, 1e-8); if (ok < 0) return -1;
        double q = c->psi0; if (it && (Mc <= 0 || fabs(q / old - 1) < 1e-7)) break; old = q;
    }
    return 0;
}
static double etot_loose(const Phys *p, const Bar *b, const Sh *s, const Core *c) {
    double e = ekin(s) + eshell(p, b, s) + ecore(c, b);
    if (c->mass > 0) for (int i = 1; i <= s->n; i++) { double mb = i < s->n ? 0.5 * (s->m[i] + s->m[i + 1]) : 0.5 * s->m[i]; e += mb * cint(c, c->phic, s->r[i], 0); }
    return e;
}
/* out: grid arrays r, Mn, Mc, rho_c, aph (ng each) ; hist: (t, Mc, energy error, heat given back / E0) */
int loose(const Phys *p, int n, double *m, double *A, double *r, double tend, int ng, double rlo, double rhi, double *out, double *hist, int nh, double *info, double eps) {
    double f[NMAX + 2]; memset(f, 0, sizeof f); Sh s = {n, m, A, f, r}; Bar *b = malloc(sizeof(Bar)); bar_init(b, p); Core *c = calloc(1, sizeof(Core)), *c0 = malloc(sizeof(Core));
    c->p = p; c->n = ng; c->l0 = log(rlo); c->h = log(rhi / rlo) / (ng - 1); for (int i = 0; i < ng; i++) c->r[i] = exp(c->l0 + i * c->h);
    both(p, &s, c, 0); double e0 = etot_loose(p, b, &s, c), t = 0, dt = 1e-7, ac = acrit(p), A0[NMAX + 2], m0[NMAX + 2], r0[NMAX + 2], Mc = 0, heat = 0, tnext = 0, rin = r[1], drift = 0; int step = 0, ih = 0, stop = 0;
    while (t < tend && step < 200000) {
        if (t + dt > tend) dt = tend - t;
        memcpy(A0, A, sizeof(double) * (n + 1)); memcpy(m0, m, sizeof(double) * (n + 1)); memcpy(r0, r, sizeof(double) * (n + 1)); memcpy(c0, c, sizeof(Core)); double Mc0 = Mc, w[NMAX + 2], big = 0, dmt = 0;
        for (int j = 1; j <= n; j++) {
            double V = vol(r, j), rn = m[j] / V, s2 = A[j] * pow(rn, 2. / 3), rm = pow(0.5 * (pow(r[j], 3) + pow(r[j - 1], 3)), 1. / 3), rc = Mc > 0 ? cint(c, c->rho, rm, 1) : 0; if (rm > c->r[ng - 1]) rc = 0;
            double te = 1 / rate(p, rn + rc, rn, s2) + 1 / sqrt(p->G * (rn + rc)), q = A[j] / ac, g = 1 - exp(-dt / te), dm = m[j] * (1 - pow(q, 0.6)) * g;
            if (q > 1 && rc <= 0) dm = 0;                        /* nothing to evaporate */
            if (q > 1 && -dm > 0.2 * rc * V) dm = -0.2 * rc * V;
            double z = fabs(dm) / m[j] / (5 * eps); if (z > big) big = z;
            m[j] -= dm; A[j] *= pow(m0[j] / m[j], 5. / 3); dmt += dm; w[j] = g;
        }
        int bad = big > 2; double give = 0;
        if (!bad) {
            Mc += dmt;
            for (int q = 0; q < 6 && !bad; q++) {
                if (both(p, &s, c, Mc) < 0) { bad = 1; break; }
                double d = e0 - etot_loose(p, b, &s, c); if (fabs(d) < 1e-7 * fabs(e0)) break;
                double ek = 0; for (int j = 1; j <= n; j++) ek += w[j] * 1.5 * A[j] * m[j] * pow(m[j] / vol(r, j), 2. / 3);
                double wm = 0; for (int j = 1; j <= n; j++) if (w[j] > wm) wm = w[j];
                if (fabs(d) * wm > 0.2 * ek) { bad = 1; break; }     /* never more than a fifth of the motion of a shell in one step */
                give += d; for (int j = 1; j <= n; j++) A[j] *= 1 + d * w[j] / ek;
            }
        }
        if (bad) {
            memcpy(A, A0, sizeof(double) * (n + 1)); memcpy(m, m0, sizeof(double) * (n + 1)); memcpy(r, r0, sizeof(double) * (n + 1)); memcpy(c, c0, sizeof(Core)); Mc = Mc0;
            dt *= big > 2 ? fmax(0.2, 1 / big) : 0.4; if (dt < 1e-13) { stop = 1; break; } continue;
        }
        heat += give; t += dt; step++;
        if (r[1] < 0.5 * rin && n > 30) {                        /* empty shells at the centre are merged, mass and energy kept */
            double eb = etot_loose(p, b, &s, c);
            while (r[1] < 0.5 * rin && n > 30) {
                double k1 = A[1] * pow(m[1], 5. / 3) * pow(vol(r, 1), -2. / 3), k2 = A[2] * pow(m[2], 5. / 3) * pow(vol(r, 2), -2. / 3), M = m[1] + m[2];
                A[2] = (k1 + k2) * pow(M, -5. / 3) * pow(4 * PI / 3 * r[2] * r[2] * r[2], 2. / 3); m[2] = M;
                for (int j = 1; j < n; j++) { m[j] = m[j + 1]; A[j] = A[j + 1]; r[j] = r[j + 1]; }
                n--; s.n = n;
            }
            both(p, &s, c, Mc); double ea = etot_loose(p, b, &s, c); e0 += ea - eb; drift += fabs(ea - eb);
        }
        if (ih < nh && (t >= tnext || t >= tend)) { hist[4 * ih] = t; hist[4 * ih + 1] = Mc; hist[4 * ih + 2] = (etot_loose(p, b, &s, c) - e0) / fabs(e0); hist[4 * ih + 3] = heat / fabs(e0); ih++; tnext = t * 1.05; }
        dt *= fmin(1.4, 1 / fmax(big, 1e-3)); if (dt > tend / 60) dt = tend / 60;
    }
    mn_grid(c, &s); for (int i = 0; i < ng; i++) { out[i] = c->r[i]; out[ng + i] = c->Mn[i]; out[2 * ng + i] = c->Mc[i]; out[3 * ng + i] = c->rho[i]; out[4 * ng + i] = c->aph[i]; out[5 * ng + i] = c->psi[i]; }
    info[0] = t; info[1] = Mc; info[2] = (etot_loose(p, b, &s, c) - e0) / fabs(e0); info[3] = heat / fabs(e0); info[4] = e0; info[5] = step; info[6] = stop; info[7] = c->psi0; info[8] = ecore(c, b); info[9] = ekin(&s); info[10] = n; info[11] = drift / fabs(e0);
    free(b); free(c); free(c0);
    return ih;
}
/* an isolated core: radius, energy */
void isolated(const Phys *p, double Mc, int ng, double rlo, double rhi, double *res) {
    Core *c = calloc(1, sizeof(Core)); Bar *b = malloc(sizeof(Bar)); bar_init(b, p); c->p = p; c->n = ng; c->l0 = log(rlo); c->h = log(rhi / rlo) / (ng - 1); for (int i = 0; i < ng; i++) c->r[i] = exp(c->l0 + i * c->h);
    core_solve(c, Mc); int i = ng - 1; while (i > 0 && c->rho[i] <= 0) i--; res[0] = c->r[i]; res[1] = ecore(c, b); free(c); free(b);
}
