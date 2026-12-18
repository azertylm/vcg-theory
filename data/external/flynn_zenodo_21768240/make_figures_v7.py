#!/usr/bin/env python3
"""
Corpus Validation Figures for A&C Data Descriptor
Flynn, D.C. (2026) — Rotation Curve Corpus v7.0

Figure 1: DDO 161 (SPARC Tier 1) — Vobs with errorbars + Vbar baryonic decomposition
          + omega correction overlay
Figure 2: WALLABY J165901-601241 (Tier 2) — Vrot vs R
Figure 3: Corpus population overview — (a) Vrot_max histogram by survey,
          (b) r_max vs Vrot_max scatter by quality tier

All data loaded directly from rotation_curve_corpus_v7.json v7.0 (clean, schema-normalized).
Schema change from pre-v7.0: WALLABY now uses 'data' key with columns Rad/Vrot/Vdisp
(previously 'rotation_curve' with rad_kpc/vrot_kms/vdisp_kms).
"""

import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ── Style ──────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 11,
    'axes.linewidth': 0.8,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'xtick.major.size': 4,
    'ytick.major.size': 4,
    'figure.dpi': 150,
})

# Color palette
C_OBS   = '#2166AC'   # blue - observed
C_BAR   = '#B2182B'   # red - baryonic
C_OMEGA = '#4DAF4A'   # green - omega corrected
C_KEPLER = '#FF7F00'  # orange - expected kepler
C_SPARC = '#2166AC'
C_THINGS = '#D6604D'
C_LT    = '#4393C3'
C_WALLABY = '#B2182B'
C_T1    = '#333333'
C_T2    = '#D6604D'

# ── Load corpus ────────────────────────────────────────────────────
# Update this path to point to rotation_curve_corpus_v7.json on your system
CORPUS_PATH = r'D:\Documents\$P-RAG Project\SPARC RAG\Zenodo2\rotation_curve_corpus_v7_clean.json'

with open(CORPUS_PATH) as f:
    corpus = json.load(f)

galaxies = corpus['galaxies']


# ══════════════════════════════════════════════════════════════════
# FIGURE 1: DDO 161 — SPARC Tier 1
# ══════════════════════════════════════════════════════════════════

ddo161 = next(g for g in galaxies if g['galaxy'] == 'DDO161')
d = ddo161['data']

R    = np.array([p['Rad']   for p in d])
Vobs = np.array([p['Vobs']  for p in d])
errV = np.array([p['errV']  for p in d])
Vgas = np.array([p['Vgas']  for p in d])
Vdisk = np.array([p['Vdisk'] for p in d])
Vbul = np.array([p['Vbul']  for p in d])

# Baryonic velocity with sign-preserving quadrature (corpus convention)
Vbar_sq = Vgas**2 + Vdisk**2 + Vbul**2
# Where Vgas < 0, apply sign convention
Vbar = np.where(Vgas < 0,
                -np.sqrt(np.abs(Vgas)**2 + Vdisk**2 + Vbul**2),
                np.sqrt(Vgas**2 + Vdisk**2 + Vbul**2))

# Omega correction: V_adj = Vobs - R*omega
# DDO161 omega from Flynn & Cannaliato (2025) Table 2
omega = 4.6904  # rad/Gyr -> but in the paper units are km/s/kpc
V_omega_corrected = Vobs - R * omega

# Expected Kepler from endpoint method (Eqn 5)
R1, V1 = R[0], Vobs[0]
VKe = np.array([V1 * (Ri/R1) * np.sqrt((R1/Ri)**3) if Ri > 0 else V1 for Ri in R])

fig1, ax1 = plt.subplots(figsize=(7, 4.5))

ax1.errorbar(R, Vobs, yerr=errV, fmt='o', ms=4, color=C_OBS, ecolor='#AAAAAA',
             elinewidth=0.8, capsize=2, label=r'$V_{\rm obs}$ (SPARC)', zorder=3)
ax1.plot(R, Vbar, 's-', ms=3, color=C_BAR, linewidth=1.2,
         label=r'$V_{\rm bar}$ (quadrature, $\Upsilon=1$)', zorder=2)
ax1.plot(R, V_omega_corrected, '^-', ms=3, color=C_OMEGA, linewidth=1.2,
         label=r'$V_{\rm obs} - R\omega$ ($\omega=4.69$)', zorder=2)
ax1.plot(R, VKe, '--', color=C_KEPLER, linewidth=1.0, alpha=0.7,
         label=r'Expected Kepler (Eqn 5)', zorder=1)

ax1.set_xlabel('Radius (kpc)')
ax1.set_ylabel('Velocity (km/s)')
ax1.set_title('DDO 161 — SPARC Tier 1, loaded from corpus JSON', fontsize=12, fontweight='bold')
ax1.legend(fontsize=9, loc='lower right', framealpha=0.9)
ax1.set_xlim(0, R.max() * 1.05)
ax1.set_ylim(0, None)
ax1.grid(True, alpha=0.2)

fig1.tight_layout()
fig1.savefig('./fig1_ddo161.png', dpi=300, bbox_inches='tight')
fig1.savefig('./fig1_ddo161.pdf', bbox_inches='tight')
print("Figure 1 saved.")


# ══════════════════════════════════════════════════════════════════
# FIGURE 2: WALLABY J165901-601241 — Tier 2
# ══════════════════════════════════════════════════════════════════

wal = next(g for g in galaxies if g['galaxy'] == 'WALLABY_J165901-601241')
rc = wal['data']  # normalized from rotation_curve in v7.0 clean JSON

R_w = np.array([p['Rad']   for p in rc])
V_w = np.array([p['Vrot']  for p in rc])
Vd_w = np.array([p['Vdisp'] for p in rc])

fig2, ax2 = plt.subplots(figsize=(7, 4.5))

ax2.plot(R_w, V_w, 'o-', ms=4, color=C_WALLABY, linewidth=1.2,
         label=r'$V_{\rm rot}$ (3DBarolo)', zorder=3)
# shade the <50 km/s caution zone
ax2.axhspan(0, 50, color='#FFEEEE', alpha=0.5, zorder=0)
ax2.axhline(50, color='#CC0000', linewidth=0.6, linestyle=':', alpha=0.5, zorder=1)
ax2.text(R_w.max()*0.75, 42, r'$V_{\rm rot} < 50$ km/s caution zone',
         fontsize=8, color='#CC0000', alpha=0.7)

# Annotate distance and inclination
ax2.text(0.03, 0.95, f"D = {wal['distance_mpc']:.1f} Mpc\n"
         f"inc = {wal['inc_deg']:.1f}°\n"
         f"{len(rc)} rings",
         transform=ax2.transAxes, fontsize=9, va='top',
         bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

ax2.set_xlabel('Radius (kpc)')
ax2.set_ylabel('Velocity (km/s)')
ax2.set_title('WALLABY J165901−601241 — Tier 2, loaded from corpus JSON',
              fontsize=12, fontweight='bold')
ax2.legend(fontsize=9, loc='lower right', framealpha=0.9)
ax2.set_xlim(0, R_w.max() * 1.05)
ax2.set_ylim(0, None)
ax2.grid(True, alpha=0.2)

fig2.tight_layout()
fig2.savefig('./fig2_wallaby.png', dpi=300, bbox_inches='tight')
fig2.savefig('./fig2_wallaby.pdf', bbox_inches='tight')
print("Figure 2 saved.")


# ══════════════════════════════════════════════════════════════════
# FIGURE 3: Corpus Population Overview
# ══════════════════════════════════════════════════════════════════

# Gather summary stats from all galaxies with per-point data
survey_colors = {
    'SPARC': C_SPARC,
    'THINGS': C_THINGS,
    'LITTLE_THINGS': C_LT,
    'WALLABY': C_WALLABY,
}

vmax_by_survey = {s: [] for s in survey_colors}
rmax_vals = []
vmax_vals = []
tier_vals = []
survey_vals = []

for g in galaxies:
    pts = g.get('data', [])
    if not pts:
        continue

    s = g['survey']

    # All surveys now use unified 'data' key with Rad/Vrot columns (v7.0)
    vs = [p.get('Vrot', p.get('Vobs', 0)) for p in pts]
    rs = [p.get('Rad', 0) for p in pts]

    if not vs or max(vs) <= 0:
        continue

    vm = max(vs)
    rm = max(rs)

    vmax_by_survey.setdefault(s, []).append(vm)
    rmax_vals.append(rm)
    vmax_vals.append(vm)
    tier_vals.append(g.get('quality_tier', 2))
    survey_vals.append(s)

rmax_vals = np.array(rmax_vals)
vmax_vals = np.array(vmax_vals)
tier_vals = np.array(tier_vals)

fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(12, 4.5))

# Panel (a): Vrot_max histogram by survey
bins = np.linspace(0, 350, 36)
bottom = np.zeros(len(bins)-1)
for s_name, color in [('SPARC', C_SPARC), ('THINGS', C_THINGS),
                       ('LITTLE_THINGS', C_LT), ('WALLABY', C_WALLABY)]:
    vals = vmax_by_survey.get(s_name, [])
    if not vals:
        continue
    counts, _ = np.histogram(vals, bins=bins)
    label = s_name.replace('_', ' ')
    ax3a.bar(bins[:-1], counts, width=np.diff(bins), bottom=bottom,
             color=color, alpha=0.8, label=f'{label} ({len(vals)})',
             edgecolor='white', linewidth=0.3)
    bottom += counts

ax3a.set_xlabel(r'$V_{\rm rot,max}$ (km/s)')
ax3a.set_ylabel('Number of galaxies')
ax3a.set_title('(a) Peak rotation velocity distribution', fontsize=11, fontweight='bold')
ax3a.legend(fontsize=8, loc='upper right', framealpha=0.9)
ax3a.set_xlim(0, 350)
ax3a.grid(True, alpha=0.2, axis='y')

# Panel (b): r_max vs Vrot_max by tier
mask1 = tier_vals == 1
mask2 = tier_vals == 2

ax3b.scatter(rmax_vals[mask1], vmax_vals[mask1], s=15, c=C_T1, alpha=0.6,
             label=f'Tier 1 ({mask1.sum()})', edgecolors='none', zorder=2)
ax3b.scatter(rmax_vals[mask2], vmax_vals[mask2], s=15, c=C_T2, alpha=0.6,
             label=f'Tier 2 ({mask2.sum()})', edgecolors='none', zorder=2)

ax3b.set_xlabel(r'$R_{\rm max}$ (kpc)')
ax3b.set_ylabel(r'$V_{\rm rot,max}$ (km/s)')
ax3b.set_title('(b) Parameter space by quality tier', fontsize=11, fontweight='bold')
ax3b.legend(fontsize=9, loc='upper left', framealpha=0.9)
ax3b.set_xlim(0, None)
ax3b.set_ylim(0, None)
ax3b.grid(True, alpha=0.2)

fig3.tight_layout()
fig3.savefig('./fig3_population.png', dpi=300, bbox_inches='tight')
fig3.savefig('./fig3_population.pdf', bbox_inches='tight')
print("Figure 3 saved.")

print("\nAll figures complete.")
