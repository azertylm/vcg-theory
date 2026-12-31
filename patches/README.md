# Correctif de CLASS pour le khronon cosmique (Note V61, tour 11)

`class_v3.4.5_c2_khronon.patch` ajoute un paramètre, `c2_khronon`, à CLASS v3.4.5 (https://github.com/lesgourg/class_public).
La théorie est L = (M²/2)(R − c₂θ²), soit le khronon avec α = β = 0. CLASS reste sous sa propre licence : seul le correctif est ici.

## Ce que change le correctif

Avec Ḣ la dérivée de H par rapport au temps cosmique, g = Ḣ/(k²/a² − 3Ḣ) et F = 1 − (9/2) c₂ g :

| Endroit | Équation |
| :--- | :--- |
| Fond | H² = (8πG_N/3) ρ/(1 + 3c₂/2) ; Λ ferme le budget |
| Jauge synchrone, 00 | h′ = (k²η + 4πG a² δρ)/(½ aH F) |
| Jauge synchrone, 0i | η′ = 4πG a² (ρ+p)θ/k² − ¾ c₂ g h′ |
| Jauge synchrone, trace | h″ = −2aH h′ + (2k²η − 24πG a² δP + (9/2) c₂ g′ h′)/F |
| Jauge newtonienne | φ′ + aHψ = 4πG a² (ρ+p)θ/(k² F) ; φ − ψ et Poisson inchangés |
| Conditions initiales | série adiabatique d'ordre (kτ)², recalculée avec c₂ |
| Hélium | la table BBN est lue avec H abaissé par G_cos/G_N (`khronon_bbn = no` pour l'ancien traitement) |

Loin sous l'horizon, F → 1 : la gravité locale reste G_N. Loin au-dessus, F → 1 + 3c₂/2.
Le khronon n'a ni vitesse du son ni contrainte anisotrope : dans ce coin, il obéit à une contrainte, pas à une équation d'onde.

Limites : univers plat, matière noire froide, pas de fluide d'énergie noire en plus de Λ.

## Reproduire

```bash
git clone --branch v3.4.5 https://github.com/lesgourg/class_public class_ref
cp -r class_ref class_c2 && (cd class_c2 && git apply /chemin/vcg-theory/patches/class_v3.4.5_c2_khronon.patch)
pip install --no-deps --no-build-isolation --target py_ref ./class_ref
pip install --no-deps --no-build-isolation --target py_c2 ./class_c2
export CLASS_REF=$PWD/py_ref CLASS_C2=$PWD/py_c2
python scripts/33_tour11_validation_c2_v44.py      # 1 min : tests de validation
export TOUR11_DATA=/chemin/donnees                 # voir scripts/tour11_likelihoods.py
python scripts/tour11_likelihoods.py               # contrôle des vraisemblances contre les codes officiels
python scripts/34_tour11_entrainement_c2_v44.py 321  # 45 min sur deux cœurs (321 modèles utilisés)
python scripts/35_tour11_contraintes_c2_v44.py     # chaînes et repondération, 1 h 30
python scripts/36_tour11_robustesse_c2_v44.py      # contrôles ajoutés après coup, 10 min

# Tour 12 : neutrinos libres, A_L, w0wa (données : bloc round12 de paris_v44.yaml)
python scripts/37_tour12_entrainement_v44.py c2 360 && python scripts/37_tour12_entrainement_v44.py w 360   # 1 h 45
python scripts/38_tour12_croissance_v44.py         # validation de la croissance, 5 min
python scripts/39_tour12_duel_v44.py               # 40 min
python scripts/40_tour12_robustesse_v44.py         # 5 min

# Tour 13 : sans polarisation à grande échelle (tau libre entre 0,01 et 0,15)
python scripts/41_tour13_entrainement_v44.py c2 360 && python scripts/41_tour13_entrainement_v44.py w 360   # 1 h 40
python scripts/43_tour13_tau_v44.py                # 25 min
```

# Correctif de CLASS pour la poussière du khronon (Note V99, complément du tour 49)

`class_v3.4.5_khronon_dbi.patch` remplace la matière noire froide par le fluide de Blanchet et Skordis (2024, arXiv:2404.06584), avec leur fonction DBI :
K(Q) = (2μ²/λ_D) [1 − √(1 − λ_D (Q − 1)²)]. Le fond suit ρ = Q K_Q − K ; les ondulations suivent leurs équations 4.34 et 4.35, avec la vitesse du son 4.31.

| Paramètre | Valeur |
| :--- | :--- |
| `fluid_equation_of_state` | `KDBI`, avec `use_ppf = no` |
| `Omega_fld` | densité de la poussière (garder `omega_cdm` très petit, par exemple 10⁻⁶, pour la jauge synchrone) |
| `khr_mu` | μ en 1/Mpc |
| `khr_lambda` | λ_D |
| `khr_jy` | −J_Y, soit 1 en cosmologie linéaire |
| `khr_table` | facultatif (tour 50) : fichier d'une fonction quelconque, à la place de DBI. Première ligne : nombre de points, premier ln n, pas ; puis trois colonnes : s, K, ds/d ln n. Le script 142 l'écrit |

Limites : ordre linéaire seulement ; `mPk` de CLASS ne compte pas ce fluide, il faut additionner `d_b` et `d_fld` (voir le script).

```bash
git clone --branch v3.4.5 https://github.com/lesgourg/class_public class_gdm
cd class_gdm && git apply /chemin/vcg-theory/patches/class_v3.4.5_khronon_dbi.patch && pip install --no-deps --no-build-isolation --target ../py_gdm . && cd ..
export CLASS_KDBI=$PWD/py_gdm TOUR11_DATA=/chemin/donnees
python scripts/140_tour49_cmb_khronon_v99.py checks    # 2 min
```

