/* Note V103, tour 53, volet C : chaque grain de poussiere se rapproche de la vitesse moyenne de ses voisins (meme cellule). Compile par scripts/155_tour53_lentillage_v103.py.
   La moyenne est lue deux fois : la seconde lecture rend aux vagues douces ce que la premiere a lisse. */
#include <math.h>
#include <omp.h>
#include <stdlib.h>
typedef long L;

static void where(const double *x, int n, L *o, double *w) {
    double u[3]; int i[3], j[3];
    for (int d = 0; d < 3; d++) { double q = x[d] - 0.5, f = floor(q); i[d] = (((int)f) % n + n) % n; j[d] = i[d] + 1 < n ? i[d] + 1 : 0; u[d] = q - f; }
    for (int c = 0; c < 8; c++) { o[c] = ((L)(c & 4 ? j[0] : i[0]) * n + (c & 2 ? j[1] : i[1])) * n + (c & 1 ? j[2] : i[2]); w[c] = (c & 4 ? u[0] : 1 - u[0]) * (c & 2 ? u[1] : 1 - u[1]) * (c & 1 ? u[2] : 1 - u[2]); }
}

/* v moves towards the local mean by the share f */
void brake(L np, const double *x, double *v, int n, double f) {
    L nc = (L)n * n * n; int nt = omp_get_max_threads(); double *t = calloc(3 * np, 8), *g = malloc(32 * nc);
    for (int pass = 0; pass < 2; pass++) {
        double **b = malloc(sizeof(double *) * nt);
#pragma omp parallel
        {
            int me = omp_get_thread_num(); double *r = calloc(4 * nc, 8); b[me] = r;
#pragma omp for schedule(static)
            for (L p = 0; p < np; p++) { L o[8]; double w[8]; where(x + 3 * p, n, o, w); for (int c = 0; c < 8; c++) { double *q = r + 4 * o[c]; q[0] += w[c]; for (int d = 0; d < 3; d++) q[d + 1] += w[c] * (v[3 * p + d] - t[3 * p + d]); } }
        }
#pragma omp parallel for schedule(static)
        for (L o = 0; o < nc; o++) { double s[4] = {0, 0, 0, 0}; for (int a = 0; a < nt; a++) for (int d = 0; d < 4; d++) s[d] += b[a][4 * o + d]; for (int d = 1; d < 4; d++) g[4 * o + d] = s[0] > 0 ? s[d] / s[0] : 0; }
        for (int a = 0; a < nt; a++) free(b[a]);
        free(b);
#pragma omp parallel for schedule(static)
        for (L p = 0; p < np; p++) { L o[8]; double w[8]; where(x + 3 * p, n, o, w); for (int c = 0; c < 8; c++) for (int d = 0; d < 3; d++) t[3 * p + d] += w[c] * g[4 * o[c] + d + 1]; }
    }
#pragma omp parallel for schedule(static)
    for (L p = 0; p < 3 * np; p++) v[p] += f * (t[p] - v[p]);
    free(t); free(g);
}
