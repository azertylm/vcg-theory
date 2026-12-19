/*
 * sidm_ren2019.c  (Note V44, round 5)
 * Isothermal SIDM core with baryons, matched to an outer NFW halo at r1
 * (Ren, Kwa, Kaplinghat and Yu 2019, Phys. Rev. X 9, 031020; Kaplinghat, Tulin and Yu 2016, PRL 116, 041302).
 * Units: kpc, km/s, Msun. Baryons treated as spherical. AI-assisted code, not peer-reviewed.
 *
 * State along s = ln r: h(s) = [Phi_tot(r) - Phi_tot(0)] / sigma0^2 and M(s), the dark-matter mass inside r:
 *     dh/ds = (G M / r + Vb^2(r)) / sigma0^2,      dM/ds = 4 pi r^3 rho0 exp(-h).
 * Vb^2 is given at the RK4 stage points s0 + k hs / 2, k = 0..2n.
 * r1 is where rho(r1) = rho0 exp(-h) = 1 / (kappa sigma0), kappa = (sigma/m) (4 / sqrt(pi)) t_age.
 * "reverse": (ln rho0, ln sigma0) -> the NFW halo (log10 M200, log10 c200) that matches density and mass at r1.
 * "sidm_solve": the inverse, for a given NFW halo: grid search, Newton from every local minimum, and the
 * solution with the lowest central density is kept (the core-forming branch). The sign of the Jacobian
 * determinant labels the branch, so that warm starts cannot slip onto the dense branch unnoticed.
 *
 * Build: gcc -O3 -march=native -shared -fPIC sidm_ren2019.c -o sidm_ren2019.so -lm
 */
#include <math.h>

#define GK 4.300917270e-6
#define PI 3.14159265358979323846

static int integrate(double lrho0, double lsig0, const double *vb2, double s0, double hs, int n,
                     double lrho_t, double *r1, double *m1, double *mg, int *kend)
{
    double rho0 = exp(lrho0), sig2 = exp(2.0 * lsig0);
    if (lrho0 <= lrho_t) return 1;
    double s = s0, r = exp(s), y0 = 0.0, y1 = 4.0 / 3.0 * PI * r * r * r * rho0;
    if (mg) mg[0] = y1;
    for (int i = 0; i < n; i++) {
        double ra = exp(s), rb = exp(s + 0.5 * hs), rc = exp(s + hs);
        double k1h = (GK * y1 / ra + vb2[2 * i]) / sig2;
        double k1m = 4.0 * PI * ra * ra * ra * rho0 * exp(-y0);
        double a0 = y0 + 0.5 * hs * k1h, a1 = y1 + 0.5 * hs * k1m;
        double k2h = (GK * a1 / rb + vb2[2 * i + 1]) / sig2;
        double k2m = 4.0 * PI * rb * rb * rb * rho0 * exp(-a0);
        a0 = y0 + 0.5 * hs * k2h; a1 = y1 + 0.5 * hs * k2m;
        double k3h = (GK * a1 / rb + vb2[2 * i + 1]) / sig2;
        double k3m = 4.0 * PI * rb * rb * rb * rho0 * exp(-a0);
        a0 = y0 + hs * k3h; a1 = y1 + hs * k3m;
        double k4h = (GK * a1 / rc + vb2[2 * i + 2]) / sig2;
        double k4m = 4.0 * PI * rc * rc * rc * rho0 * exp(-a0);
        double n0 = y0 + hs / 6.0 * (k1h + 2.0 * k2h + 2.0 * k3h + k4h);
        double n1 = y1 + hs / 6.0 * (k1m + 2.0 * k2m + 2.0 * k3m + k4m);
        if (mg) mg[i + 1] = n1;
        if (lrho0 - n0 <= lrho_t) {
            double f0 = lrho0 - y0 - lrho_t, f1 = lrho0 - n0 - lrho_t;
            double t = f0 / (f0 - f1);
            *r1 = exp(s + t * hs);
            *m1 = exp(log(y1) + t * (log(n1) - log(y1)));
            if (kend) *kend = i;
            return 0;
        }
        y0 = n0; y1 = n1; s += hs;
    }
    return 2;
}

/* ln(1 + x) - x / (1 + x), with its series for small x */
static double mu_nfw(double x)
{
    if (x < 1e-3) return x * x * (0.5 - x * (2.0 / 3.0 - x * (0.75 - x * (0.8 - x * 5.0 / 6.0))));
    return log1p(x) - x / (1.0 + x);
}

/* M_NFW(<r) / (4 pi r^3 rho_NFW(r)) at x = r / rs */
static double q_nfw(double x) { return mu_nfw(x) * (1.0 + x) * (1.0 + x) / (x * x); }

static int reverse(const double *u, const double *vb2, double s0, double hs, int n, double kappa, double rhoc,
                   double *lm, double *lc, double *r1o, double *m1o)
{
    double lrho_t = -log(kappa) - u[1];
    double r1, m1;
    int st = integrate(u[0], u[1], vb2, s0, hs, n, lrho_t, &r1, &m1, 0, 0);
    if (st) return st;
    double rho_t = exp(lrho_t);
    double q = m1 / (4.0 * PI * r1 * r1 * r1 * rho_t);
    if (q <= 0.5 + 1e-9) return 3;
    double a = log(1e-7), b = log(1e7);
    if (q_nfw(exp(b)) < q) return 4;
    for (int it = 0; it < 60; it++) { double m = 0.5 * (a + b); if (q_nfw(exp(m)) < q) a = m; else b = m; }
    double x = exp(0.5 * (a + b));
    double rs = r1 / x, rhos = rho_t * x * (1.0 + x) * (1.0 + x);
    double target = 3.0 * rhos / (200.0 * rhoc);
    a = log(1e-3); b = log(1e5);
    for (int it = 0; it < 60; it++) { double m = 0.5 * (a + b), c = exp(m); if (c * c * c / mu_nfw(c) < target) a = m; else b = m; }
    double c = exp(0.5 * (a + b));
    double r200 = c * rs;
    *lm = log10(4.0 / 3.0 * PI * 200.0 * rhoc * r200 * r200 * r200);
    *lc = log10(c);
    if (r1o) *r1o = r1;
    if (m1o) *m1o = m1;
    return 0;
}

int sidm_reverse(const double *u, const double *vb2, double s0, double hs, int n, double kappa, double rhoc, double *out)
{
    return reverse(u, vb2, s0, hs, n, kappa, rhoc, &out[0], &out[1], &out[2], &out[3]);
}

static int newton(double *u, double lmt, double lct, const double *vb2, double s0, double hs, int n,
                  double kappa, double rhoc, double *det_out)
{
    double lm, lc;
    if (reverse(u, vb2, s0, hs, n, kappa, rhoc, &lm, &lc, 0, 0)) return -1;
    for (int it = 0; it < 40; it++) {
        double R0 = lm - lmt, R1 = lc - lct;
        double d = 1e-6, ua[2] = {u[0] + d, u[1]}, ub[2] = {u[0], u[1] + d}, lma, lca, lmb, lcb;
        if (reverse(ua, vb2, s0, hs, n, kappa, rhoc, &lma, &lca, 0, 0)) return -2;
        if (reverse(ub, vb2, s0, hs, n, kappa, rhoc, &lmb, &lcb, 0, 0)) return -2;
        double J00 = (lma - lm) / d, J10 = (lca - lc) / d, J01 = (lmb - lm) / d, J11 = (lcb - lc) / d;
        double det = J00 * J11 - J01 * J10;
        if (fabs(R0) < 1e-8 && fabs(R1) < 1e-8) { *det_out = det; return it; }
        if (det == 0.0 || !isfinite(det)) return -3;
        double du0 = -(J11 * R0 - J01 * R1) / det, du1 = -(-J10 * R0 + J00 * R1) / det;
        double nrm = fmax(fabs(du0), fabs(du1));
        if (nrm > 1.0) { du0 /= nrm; du1 /= nrm; }
        double lam = 1.0, best = R0 * R0 + R1 * R1;
        int ok = 0;
        for (int ls = 0; ls < 14; ls++) {
            double ut[2] = {u[0] + lam * du0, u[1] + lam * du1}, lm2, lc2;
            if (!reverse(ut, vb2, s0, hs, n, kappa, rhoc, &lm2, &lc2, 0, 0)) {
                double rr = (lm2 - lmt) * (lm2 - lmt) + (lc2 - lct) * (lc2 - lct);
                if (rr < best) { u[0] = ut[0]; u[1] = ut[1]; lm = lm2; lc = lc2; ok = 1; break; }
            }
            lam *= 0.5;
        }
        if (!ok) return -4;
    }
    return -5;
}

#define NR 30
#define NS 30
#define MAXC 40

/* Returns 0 and fills u (ln rho0, ln sigma0) on success, 1 if no solution.
   warm: try Newton from u first; accepted only if the Jacobian sign equals *branch_sign.
   nsol: number of distinct solutions found by the grid search (-1 if the warm start was accepted). */
int sidm_solve(double lmt, double lct, const double *vb2, double s0, double hs, int n, double kappa, double rhoc,
               double *u, int warm, double *branch_sign, int *nsol)
{
    double det;
    if (warm) {
        double uw[2] = {u[0], u[1]};
        if (newton(uw, lmt, lct, vb2, s0, hs, n, kappa, rhoc, &det) >= 0 && (det > 0.0) == (*branch_sign > 0.0)) {
            u[0] = uw[0]; u[1] = uw[1]; *nsol = -1;
            return 0;
        }
    }
    static double rr2[NR][NS];
    static int valid[NR][NS];
    double lr_lo = log(1e4), lr_hi = log(1e11), ls_lo = log(2.0), ls_hi = log(800.0);
    for (int i = 0; i < NR; i++)
        for (int j = 0; j < NS; j++) {
            double ug[2] = {lr_lo + (lr_hi - lr_lo) * i / (NR - 1), ls_lo + (ls_hi - ls_lo) * j / (NS - 1)}, lm, lc;
            valid[i][j] = !reverse(ug, vb2, s0, hs, n, kappa, rhoc, &lm, &lc, 0, 0);
            rr2[i][j] = valid[i][j] ? (lm - lmt) * (lm - lmt) + (lc - lct) * (lc - lct) : 1e300;
        }
    double cand[MAXC][2];
    int nc = 0;
    for (int i = 0; i < NR; i++)
        for (int j = 0; j < NS; j++) {
            if (!valid[i][j]) continue;
            int lmin = 1;
            for (int di = -1; di <= 1 && lmin; di++)
                for (int dj = -1; dj <= 1; dj++) {
                    int a = i + di, b = j + dj;
                    if ((di || dj) && a >= 0 && a < NR && b >= 0 && b < NS && valid[a][b] && rr2[a][b] < rr2[i][j]) { lmin = 0; break; }
                }
            if (lmin && nc < MAXC) {
                cand[nc][0] = lr_lo + (lr_hi - lr_lo) * i / (NR - 1);
                cand[nc][1] = ls_lo + (ls_hi - ls_lo) * j / (NS - 1);
                nc++;
            }
        }
    double sols[MAXC][3];
    int ns = 0;
    for (int k = 0; k < nc; k++) {
        double uk[2] = {cand[k][0], cand[k][1]};
        if (newton(uk, lmt, lct, vb2, s0, hs, n, kappa, rhoc, &det) < 0) continue;
        int dup = 0;
        for (int m = 0; m < ns; m++)
            if (fabs(sols[m][0] - uk[0]) < 1e-4 && fabs(sols[m][1] - uk[1]) < 1e-4) { dup = 1; break; }
        if (!dup) { sols[ns][0] = uk[0]; sols[ns][1] = uk[1]; sols[ns][2] = det; ns++; }
    }
    *nsol = ns;
    if (ns == 0) return 1;
    int best = 0;
    for (int m = 1; m < ns; m++) if (sols[m][0] < sols[best][0]) best = m;
    u[0] = sols[best][0]; u[1] = sols[best][1];
    *branch_sign = sols[best][2] > 0.0 ? 1.0 : -1.0;
    return 0;
}

/* Dark-matter mass on the s grid up to the step after r1 (mg[0..kend+1]); returns 0 on success. */
int sidm_mass(const double *u, const double *vb2, double s0, double hs, int n, double kappa, double *mg,
              int *kend, double *r1, double *m1)
{
    double lrho_t = -log(kappa) - u[1];
    return integrate(u[0], u[1], vb2, s0, hs, n, lrho_t, r1, m1, mg, kend);
}
