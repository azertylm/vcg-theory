/* Note V103, tour 53 : les coquilles du tour 52 avec des collisions qui perdent de l'energie. Compile par scripts/153_tour53_collisions_v103.py.
   Dans chaque cellule, l'ecart de chaque coquille a l'ecoulement moyen (droite ajustee en x) et le mouvement tangentiel sont divises par 1 + rythme x dt.
   Les coquilles freinees tombent au centre : la force centrifuge est adoucie sous 0,2 kpc, et une coquille qui ne peut plus sortir du premier kpc y reste (les mesures commencent a 1 kpc).
   La quantite de mouvement de chaque cellule est conservee, son energie ne peut que baisser. */
#include "shells_v102.c"

static double RN = 20e-3, CN = 0.005;
void precision(double rn, double cn) { RN = rn; CN = cn; }
static void fine(int on) { SOFT = on ? 2e-4 : 0; MINSUB = on ? 1e-6 : 1e-3; MAXSUB = on ? 200000 : 4000; RPARK = on ? 1e-3 : 0; MARGIN = on ? 8e5 : 0; RNEAR = on ? RN : 0; CNEAR = on ? CN : 0.05; }      /* the khronon can give a shell at most 7.4e5 (km/s)^2 */

static double EVEN = 0, EVEN_A = 0;                                  /* after the fact: same rate everywhere, towards the local flow, once a > EVEN_A */
static double KAPPA = 0, NU = 0;                                     /* Mpc^2 / Msun ; Mpc km/s */

static void collide(const Par *p, const Grid *q, double a, double H, double dt, double *x, double *v, double *L, const double *mass, const int *kind) {
    int nc = q->nc; (void)H; double lx0 = log(p->x0), dl = log(p->x1 / p->x0) / (nc - 1), *s = calloc(9 * (size_t)nc, 8);
    int *c1 = malloc(4 * (size_t)p->np); double *w2 = malloc(8 * (size_t)p->np);
    for (int i = 0; i < p->np; i++) {                                /* same cloud as the deposit of the mass */
        c1[i] = -1; if (kind[i]) continue;
        double u = x[i] <= p->x0 ? 0 : (log(x[i]) - lx0) / dl + 1; if (u >= nc) continue;
        int c = (int)u; double f = u - c - 0.5; int c2 = f > 0 ? c + 1 : c - 1; f = fabs(f); if (c == 0 || c2 < 0 || c2 >= nc) { f = 0; c2 = c; }
        c1[i] = c; w2[i] = c2 > c ? f : -f;
        for (int k = 0; k < 2; k++) { int o = k ? c2 : c; double w = mass[i] * (k ? f : 1 - f), y = (x[i] - q->xc[o]) / q->xc[o], g = v[i] / a, *z = s + 9 * (size_t)o; if (w <= 0) continue;
            z[0] += w; z[1] += w * y; z[2] += w * y * y; z[3] += w * g; z[4] += w * g * y; z[5] += w / mass[i]; }
    }
    for (int c = 0; c < nc; c++) { double *z = s + 9 * (size_t)c; if (z[0] <= 0) continue; double det = z[0] * z[2] - z[1] * z[1];      /* straight line, or plain mean if there are too few shells */
        if (z[5] >= 5 && det > 1e-9 * z[0] * z[0] * dl * dl) { z[7] = (z[0] * z[4] - z[1] * z[3]) / det; z[6] = (z[3] - z[7] * z[1]) / z[0]; } else { z[7] = 0; z[6] = z[3] / z[0]; } }
    for (int i = 0; i < p->np; i++) if (c1[i] >= 0) {
        double f = fabs(w2[i]), t = L[i] / (a * x[i]); int c2 = w2[i] > 0 ? c1[i] + 1 : w2[i] < 0 ? c1[i] - 1 : c1[i];
        for (int k = 0; k < 2; k++) { int o = k ? c2 : c1[i]; double w = mass[i] * (k ? f : 1 - f), *z = s + 9 * (size_t)o, e = v[i] / a - z[6] - z[7] * (x[i] - q->xc[o]) / q->xc[o]; z[8] += w * (e * e + t * t); }
    }
    for (int c = 0; c < nc; c++) { double *z = s + 9 * (size_t)c; if (z[0] <= 0) continue;              /* z[8] becomes the share of the random motion lost in this step */
        double r = a * q->xc[c], ra = z[0] / (q->V[c] * a * a * a) * KAPPA * sqrt(z[8] / z[0]) * dt, ke = 1 / (1 + ra) * exp(-PI * PI * NU * dt / (r * r) - (a > EVEN_A ? EVEN : 0) * dt); z[8] = 1 - ke; }
    for (int i = 0; i < p->np; i++) if (c1[i] >= 0) {
        double f = fabs(w2[i]), g = v[i] / a, dv = 0, sh = 0; int c2 = w2[i] > 0 ? c1[i] + 1 : w2[i] < 0 ? c1[i] - 1 : c1[i];
        for (int k = 0; k < 2; k++) { int o = k ? c2 : c1[i]; double w = k ? f : 1 - f, *z = s + 9 * (size_t)o; dv += w * z[8] * (g - z[6] - z[7] * (x[i] - q->xc[o]) / q->xc[o]); sh += w * z[8]; }
        v[i] = a * (g - dv); L[i] *= 1 - sh;
    }
    free(s); free(c1); free(w2);
}

/* After the fact: drag of the dust on the atoms of the galaxy, at rest. rb: density of the galaxy today (Msun / Mpc^3, uniform in ln r), gr: share already there at each step. */
static double KB = 0, *RB = 0, *GR = 0, LR0, DLR; static int NR = 0, STEP = 0;
static void drag(const Par *p, const Grid *q, double a, double H, double dt, double *x, double *v, double *L, const double *mass, const int *kind) {
    double g = GR[STEP++]; if (KAPPA > 0) collide(p, q, a, H, dt, x, v, L, mass, kind);
    for (int i = 0; i < p->np; i++) if (!kind[i]) {
        double r = a * x[i], z = (log(r) - LR0) / DLR, vr = v[i] / a + a * H * x[i], vt = L[i] / r; if (z >= NR - 1) continue; if (z < 0) z = 0;
        int k = (int)z; double d = g * (RB[k] + (z - k) * (RB[k + 1 < NR ? k + 1 : k] - RB[k])), f = 1 / (1 + KB * d * sqrt(vr * vr + vt * vt) * dt);
        v[i] = a * (f * vr - a * H * x[i]); L[i] *= f;
    }
}
void drag_on_atoms(double kb, int n, const double *rb, double lr0, double dlr, int steps, const double *gr) {
    free(RB); free(GR); RB = malloc(8 * n); GR = malloc(8 * steps); memcpy(RB, rb, 8 * n); memcpy(GR, gr, 8 * steps); KB = kb * 2.08854e-16; NR = n; LR0 = lr0; DLR = dlr; STEP = 0; HOOK = drag; fine(1);
}

/* kappa in cm^2/g, nu in kpc^2 per Gyr */
void even_rate(double gyr, double a0) { EVEN = gyr > 0 ? 977.792 / gyr : 0; EVEN_A = a0; }
void collisions(double kappa, double nu) { KAPPA = kappa * 2.08854e-16; NU = nu * 1e-6 * 977.792; HOOK = kappa > 0 || nu > 0 ? collide : 0; fine(HOOK != 0); }

/* n steps of collisions alone, nothing moves (known case) */
void collide_only(const Par *p, double a, double dt, int n, double *x, double *v, double *L, const double *mass, const int *kind) {
    Grid *q = grid(p->nc, p->x0, p->x1); for (int i = 0; i < n; i++) collide(p, q, a, 0, dt, x, v, L, mass, kind); release(q);
}
