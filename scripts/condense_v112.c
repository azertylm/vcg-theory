/* Note V112, tour 62: the haloes of round 57 when ALL the dark matter repels, condensed or not.
 * The file of round 57 is included unchanged: Bose gas, collisions, conduction, atoms, units (Mpc, Msun, km/s).
 * Repulsion: P = K rho^gam g(f), energy per unit mass P / (rho (gam - 1)), f = condensed fraction of the shell. Mean field of contact forces:
 *   mode 0: only the condensate repels (round 57)          g = f^gam
 *   mode 1: everything repels, three particles (gam = 3)   g = f^3 + 9 f^2 (1-f) + 18 f (1-f)^2 + 6 (1-f)^3 = 6 - 9 f^2 + 4 f^3
 *           everything repels, two particles (gam = 2)     g = f^2 + 4 f (1-f) + 2 (1-f)^2 = 2 - f^2
 *   mode 2: the weakest case, everything counted as condensed, g = 1
 * settle(): new equilibrium of the shells when the repulsion rises slowly (each shell keeps its entropy). shared(): then condensation and heat, at constant total energy.
 * gcc -O3 -march=native -shared -fPIC -o condense_v112.so condense_v112.c -lm */
#include "condense_v107.c"

typedef struct { int gam, mode; } Rep;

static double gf(const Rep *q, double f) {
    if (q->mode == 2) return 1;
    if (q->mode == 0) return pow(f, q->gam);
    return q->gam == 3 ? 6 - 9 * f * f + 4 * f * f * f : 2 - f * f;
}
static double prep(const Phys *p, const Rep *q, double rho, double f) { return p->K * pow(rho, q->gam) * gf(q, f); }
static double urep(const Phys *p, const Rep *q, double rho, double f) { return prep(p, q, rho, f) / (rho * (q->gam - 1)); }

/* the solver of round 57 with the general repulsion ; K is multiplied by amp */
static int rest(const Phys *p, const Rep *q, Sh *s, double amp, double tol) {
    int n = s->n; double *r = s->r;
    double Me[NMAX + 2], a[NMAX + 2], b[NMAX + 2], c[NMAX + 2], d[NMAX + 2], P[NMAX + 2], G1[NMAX + 2], V[NMAX + 2];
    Me[0] = 0; for (int j = 1; j <= n; j++) Me[j] = Me[j - 1] + s->m[j];
    for (int it = 0; it < 400; it++) {
        for (int j = 1; j <= n; j++) {
            V[j] = vol(r, j); double rho = s->m[j] / V[j], pn = s->A[j] * pow(rho, 5. / 3), pc = amp * prep(p, q, rho, s->f[j]);
            P[j] = pn + pc; G1[j] = (5. / 3 * pn + q->gam * pc) / V[j];
        }
        P[n + 1] = 0; G1[n + 1] = 0;
        double worst = 0;
        for (int i = 1; i <= n; i++) {
            double mb = i < n ? 0.5 * (s->m[i] + s->m[i + 1]) : 0.5 * s->m[i], R = r[i], S = 4 * PI * R * R, M = Me[i] + mbar(p, R), h = 1e-4 * R;
            double dM = (mbar(p, R + h) - mbar(p, R - h)) / (2 * h), g = p->G * mb / (R * R), F = S * (P[i] - P[i + 1]) - g * M;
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
/* one equilibrium from the present shells, full repulsion ; used by the known cases */
int balance(const Phys *p, int gam, int mode, int n, double *m, double *A, double *f, double *r) { Rep q = {gam, mode}; Sh s = {n, m, A, f, r}; return rest(p, &q, &s, 1, 1e-9); }
static double etot(const Phys *p, const Rep *q, const Bar *b, const Sh *s) {
    double e = ekin(s) + eshell(p, b, s);
    for (int j = 1; j <= s->n; j++) e += s->m[j] * urep(p, q, s->m[j] / vol(s->r, j), s->f[j]);
    return e;
}
/* total energy of the present shells ; added after the first results, for the start at equal energy */
double energy(const Phys *p, int gam, int mode, int n, double *m, double *A, double *f, double *r) { Rep q = {gam, mode}; Sh s = {n, m, A, f, r}; Bar *b = malloc(sizeof(Bar)); bar_init(b, p); double e = etot(p, &q, b, &s); free(b); return e; }
/* the repulsion rises from nothing to K in `steps` equilibria ; res: energy before, energy after, 1 if solved */
int settle(const Phys *p, int gam, int mode, int n, double *m, double *A, double *f, double *r, int steps, double *res) {
    Rep q = {gam, mode}; Sh s = {n, m, A, f, r}; Bar *b = malloc(sizeof(Bar)); bar_init(b, p);
    int ok = rest(p, &q, &s, 0, 1e-9); Phys z = *p; z.K = 0; res[0] = etot(&z, &q, b, &s);
    for (int i = 1; i <= steps && ok >= 0; i++) ok = rest(p, &q, &s, pow(10, -8. * (1 - (double)i / steps)), 1e-9);
    res[1] = etot(p, &q, b, &s); res[2] = ok >= 0; free(b);
    return ok;
}
/* Hartree-Fock: a particle that is not condensed costs D = U_n - mu_c more than a condensed one, so the normal gas is rarer: rho_n = rho_crit(tau) Li_3/2(e^-D/tau) / zeta(3/2).
 * Energy per volume (K/2)(c^3 + 9 c^2 n + 18 c n^2 + 6 n^3) or K (c^2 + 4 c n + 2 n^2), hence D = 3 K c^2 + 9 K c n or 2 K c. */
#define NT 4001
static double L32[NT], L52[NT]; static const double YM = 7;   /* grid in sqrt(x), x = D/tau up to 49 */
void tables(void) {
    for (int i = 0; i < NT; i++) {
        double x = pow(YM * i / (NT - 1), 2), a = 0, b = 0; int N = 3000;
        for (int k = 1; k <= N; k++) { double e = exp(-k * x); a += e / (k * sqrt((double)k)); b += e / ((double)k * k * sqrt((double)k)); if (k * x > 40) break; }
        if (N * x < 40) { double u = N + 0.5, w = exp(-u * x); a += x * u < 1e-9 ? 2 / sqrt(u) : 2 * (w / sqrt(u) - sqrt(PI * x) * erfc(sqrt(u * x))); b += w * 2. / 3 * pow(u, -1.5) * (x * u < 1e-3 ? 1 : 1 / (1 + x * u)); }
        L32[i] = a / Z32; L52[i] = b / Z32;
    }
}
static double look(const double *t, double x) { double u = sqrt(x) / YM * (NT - 1); if (u >= NT - 1) return exp(-x) / Z32; int i = (int)u; u -= i; return t[i] * (1 - u) + t[i + 1] * u; }
static double gapf(const Phys *p, const Rep *q, double rho, double f) { if (q->mode == 2) return 0; return q->gam == 3 ? p->K * rho * rho * (3 * f * f + 9 * f * (1 - f)) : 2 * p->K * rho * f; }
/* temperature from the kinetic energy per normal particle: tau L52/L32 (D/tau) = s2 */
static double temper(double s2, double D) {
    double lo = s2, hi = s2 / TH1;
    for (int i = 0; i < 26; i++) { double t = 0.5 * (lo + hi), x = D / t; if (t * look(L52, x) / look(L32, x) < s2) lo = t; else hi = t; }
    return 0.5 * (lo + hi);
}
/* excess of normal gas over what the heat allows, at condensed fraction f ; et: heat + repulsion per unit mass */
static double excess(const Phys *p, const Rep *q, double rho, double et, double f) {
    double ek = et - urep(p, q, rho, f); if (ek <= 0) return 1;
    double D = gapf(p, q, rho, f), t = temper(ek / (1.5 * (1 - f)), D);
    return (1 - f) * rho / (rhocrit(p, t) * look(L32, D / t)) - 1;
}
/* condensed fraction at equilibrium, near fo ; the whole range is searched at the start of the transition */
static double fraction(const Phys *p, const Rep *q, double rho, double et, double fo) {
    double a, b;
    if (fo <= 0) { if (excess(p, q, rho, et, 0) <= 0) return 0; b = 1 - 1e-9; a = b; int k = 0; while (k++ < 60) { a = 1 - pow(10, -9 + 9. * k / 60); if (a < 0) a = 0; if (excess(p, q, rho, et, a) > 0) break; b = a; } if (k > 60) return 0; }
    else {
        double h = 1e-3, x = excess(p, q, rho, et, fo); a = b = fo;
        if (x > 0) { while (b < 1 - 1e-9 && excess(p, q, rho, et, b) > 0) { a = b; b = fmin(b + h, 1 - 1e-9); h *= 2; } }
        else { while (a > 0 && excess(p, q, rho, et, a) <= 0) { b = a; a = fmax(a - h, 0); h *= 2; } if (a <= 0 && excess(p, q, rho, et, 0) <= 0) return 0; }
    }
    for (int i = 0; i < 40; i++) { double m = 0.5 * (a + b); if (excess(p, q, rho, et, m) > 0) a = m; else b = m; }
    return a;
}
/* scenario « glued » of round 57 with the general repulsion, from the state left by settle() ; gap 0: threshold of an ideal gas (round 57), 1: Hartree-Fock ; hist: nh rows of (t, central density, central dispersion squared, mass fraction condensed, energy error) */
int shared(const Phys *p, int gam, int mode, int n, double *m, double *A, double *f, double *r, double tend, double *hist, int nh, double *err, double eps, int gap) {
    Rep R = {gam, mode}; Sh s = {n, m, A, f, r}; Bar *b = malloc(sizeof(Bar)); bar_init(b, p);
    double e0 = etot(p, &R, b, &s), t = 0, dt = 1e-7, ac = acrit(p), A0[NMAX + 2], f0[NMAX + 2], r0[NMAX + 2], tnext = 0; int step = 0, ih = 0;
    *err = 0;
    while (t < tend && step < 2000000) {
        if (t + dt > tend) dt = tend - t;
        memcpy(A0, A, sizeof(double) * (n + 1)); memcpy(f0, f, sizeof(double) * (n + 1)); memcpy(r0, r, sizeof(double) * (n + 1));
        double rho[NMAX + 2], e[NMAX + 2], th[NMAX + 2], tau[NMAX + 2], s2[NMAX + 2], tr[NMAX + 2], c[NMAX + 2], rm[NMAX + 2], big = 0;
        for (int j = 1; j <= n; j++) {
            rho[j] = m[j] / vol(r, j); e[j] = 1.5 * A[j] * pow(rho[j], 2. / 3); rm[j] = pow(0.5 * (pow(r[j], 3) + pow(r[j - 1], 3)), 1. / 3);
            double rn = (1 - f[j]) * rho[j]; s2[j] = e[j] / (1.5 * (1 - f[j])); tr[j] = 1 / rate(p, rho[j], rn, s2[j]);
            /* condensation at constant volume and energy */
            double et = e[j] + urep(p, &R, rho[j], f[j]), lo = 0, hi = 1 - 1e-6;
            if (mode == 0) { double fm = pow(fmax(0.95 * et, 0) / (urep(p, &R, rho[j], 1) + 1e-300), 1. / gam); if (hi > fm) hi = fm; }
            if (gap) lo = fraction(p, &R, rho[j], et, f[j]);
            else for (int k = 0; k < 50; k++) { double q = 0.5 * (lo + hi), ek = et - urep(p, &R, rho[j], q); if ((1 - q) * rho[j] > rhocrit(p, fmax(ek, 1e-9) / (1.5 * (1 - q)) / TH1)) lo = q; else hi = q; }
            double te = tr[j] + 1 / sqrt(p->G * rho[j]), df = (lo - f[j]) * (1 - exp(-dt / te));
            if (fabs(df) > big * eps * 5) big = fabs(df) / (eps * 5);
            f[j] += df; double en = et - urep(p, &R, rho[j], f[j]);
            double w = fabs(en / e[j] - 1) / (4 * eps); if (w > big) big = w;
            e[j] = en; rn = (1 - f[j]) * rho[j]; s2[j] = e[j] / (1.5 * (1 - f[j]));
            th[j] = f[j] > 1e-9 ? TH1 : thq(p, s2[j] / pow(rn, 2. / 3) / ac); if (gap && f[j] > 1e-9) th[j] = s2[j] / temper(s2[j], gapf(p, &R, rho[j], f[j])); tau[j] = s2[j] / th[j]; c[j] = 1.5 * (1 - f[j]) * th[j] * m[j];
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
        /* new equilibrium, energy given back to the normal gas */
        int ok = 0;
        for (int q = 0; q < 4; q++) { ok = rest(p, &R, &s, 1, 1e-9); if (ok < 0) break; double d = e0 - etot(p, &R, b, &s); if (fabs(d) < 1e-9 * fabs(e0)) break; double ek = ekin(&s); for (int j = 1; j <= n; j++) A[j] *= 1 + d / ek; }
        if (ok < 0) { memcpy(A, A0, sizeof(double) * (n + 1)); memcpy(f, f0, sizeof(double) * (n + 1)); memcpy(r, r0, sizeof(double) * (n + 1)); dt *= 0.3; if (dt < 1e-14) break; continue; }
        t += dt; step++;
        if (ih < nh && (t >= tnext || t >= tend)) { double mc = 0, mt = 0; for (int j = 1; j <= n; j++) { mc += f[j] * m[j]; mt += m[j]; } hist[5 * ih] = t; hist[5 * ih + 1] = rho[1]; hist[5 * ih + 2] = s2[1]; hist[5 * ih + 3] = mc / mt; hist[5 * ih + 4] = (etot(p, &R, b, &s) - e0) / fabs(e0); ih++; tnext = t + tend / nh * 0.5; }
        dt *= fmin(1.3, 1 / fmax(big, 1e-3)); if (dt > tend * eps / 10) dt = tend * eps / 10;
    }
    *err = (etot(p, &R, b, &s) - e0) / fabs(e0); free(b);
    return t >= tend * (1 - 1e-9) ? ih : -1;
}
