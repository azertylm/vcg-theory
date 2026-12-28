/* Note V86 : coquilles sphériques sans collision (la poussière) repoussées par une paroi qui avance à vitesse constante.
   gcc -O3 -march=native -o piston piston_v86.c -lm ; ./piston in.bin out.bin
   Unités : kpc, km/s, Msun. Hors de la paroi (phi = 0), gravité de Newton : baryons + poussière plus proche du centre.
   in.bin  : 8 double (n, mb, rd, r0, r1, vw, eta, m) puis r[n], vr[n], L[n].  Baryons : mb (1 - (1 + x) exp(-x)), x = r / rd. vw < 0 : paroi fixe pendant r1.
   out.bin : 160 tranches de (rayon moyen de la paroi, pression) en double, puis r final. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define G 4.30091e-6
#define NB 6000
#define NO 160
static double cum[NB + 2];
int main(int c, char **v) {
    double h[8];
    FILE *f = fopen(v[1], "rb");
    if (!f || fread(h, 8, 8, f) != 8) return 1;
    long n = (long)h[0];
    double mb = h[1], rd = h[2], r0 = h[3], r1 = h[4], vw = h[5], eta = h[6], m = h[7];
    double *r = malloc(8 * n), *u = malloc(8 * n), *L = malloc(8 * n);
    if (fread(r, 8, n, f) != (size_t)n || fread(u, 8, n, f) != (size_t)n || fread(L, 8, n, f) != (size_t)n) return 1;
    fclose(f);
    int fixed = vw < 0;
    double tend = fixed ? r1 : (r1 - r0) / vw, w = r0, t = 0, lmin = log(0.02), dl = log(5e4 / 0.02) / NB;
    if (fixed) vw = 0;
    double imp[NO] = {0}, tim[NO] = {0}, rad[NO] = {0};
    for (long i = 0; i < n; i++) if (r[i] < w) r[i] = w * (1 + 1e-6);
    double dt = 0;
    while (t < tend) {
        for (int k = 0; k < NB + 2; k++) cum[k] = 0;
        for (long i = 0; i < n; i++) {
            int k = (int)((log(r[i]) - lmin) / dl);
            cum[(k < 0 ? 0 : k >= NB ? NB : k) + 1] += m;
        }
        for (int k = 1; k < NB + 2; k++) cum[k] += cum[k - 1];
        double dn = eta * w;
        double kick = 0.5 * (dt + dn);
        dt = dn;
        double wn = w + vw * dt, p = 0;
        for (long i = 0; i < n; i++) {
            double x = (log(r[i]) - lmin) / dl;
            int k = x < 0 ? 0 : x >= NB ? NB - 1 : (int)x;
            double q = r[i] / rd, M = mb * (1 - (1 + q) * exp(-q)) + cum[k] + (x - k) * (cum[k + 1] - cum[k]);
            u[i] += kick * (L[i] * L[i] / (r[i] * r[i] * r[i]) - G * M / (r[i] * r[i]));
            r[i] += u[i] * dt;
            if (r[i] < wn) {
                p += 2 * (vw - u[i]);
                u[i] = 2 * vw - u[i];
                r[i] = 2 * wn - r[i];
                if (r[i] < wn) r[i] = wn * (1 + 1e-9);
            }
        }
        int b = fixed ? (int)(NO * t / tend) : (int)(NO * log(w / r0) / log(r1 / r0));
        if (b < 0) b = 0;
        if (b >= NO) b = NO - 1;
        double a = 0.5 * (w + wn);
        imp[b] += m * p / (4 * M_PI * a * a);
        tim[b] += dt;
        rad[b] += a * dt;
        w = wn;
        t += dt;
    }
    f = fopen(v[2], "wb");
    for (int b = 0; b < NO; b++) {
        double o[2] = {tim[b] > 0 ? rad[b] / tim[b] : 0, tim[b] > 0 ? imp[b] / tim[b] : 0};
        fwrite(o, 8, 2, f);
    }
    fwrite(r, 8, n, f);
    fclose(f);
    return 0;
}
