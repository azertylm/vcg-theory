# Inspection du corpus Zenodo V41 (étape 2 du protocole)

*Calculs assistés par IA, non relus par des pairs. Aucun résidu ni score μ₂D / McGaugh n'est calculé à cette étape.*

Protocole gelé : [`docs/PROTOCOL_INDEPENDENT_V41.md`](../docs/PROTOCOL_INDEPENDENT_V41.md).

## 1. Accès au corpus

- Enregistrement : `10.5281/zenodo.21768240` (API `https://zenodo.org/api/records/21768240`)
- Statut : **bloqué : URLError (Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host))**
- Fiche publique (doi.org / API) non lue non plus : l'API refuse les robots et le service de lecture web était saturé. Aucune donnée Zenodo n'a donc été vue ; le recouvrement LITTLE THINGS / THINGS reste à mesurer en local.

## 2. Colonnes et recouvrement

Non inspectés : le corpus n'a pas pu être obtenu. Relancer en local :

```bash
python scripts/10_inspect_zenodo_v41.py                      # avec accès réseau à zenodo.org
python scripts/10_inspect_zenodo_v41.py --local-dir chemin/vers/archive.zip  # archive téléchargée à la main
```


## 4. Inventaire neutre de `data/sparc/`

| Étape | Galaxies |
|---|--:|
| Fichiers `*_rotmod.dat` | 175 |
| Q == 1 (table 1) | 99 |
| Q == 1 et ≥ 10 points bruts (sans filtre errV) | 88 |
| Q == 1 et ≥ 10 points retenus (r > 0, V > 0, errV/V < 0,15) | 77 |
| … et 30° ≤ i ≤ 85° (contrôle SPARC haute qualité du protocole) | **62** |

Parmi les 99 galaxies Q = 1 : 6 ont i < 30° et 14 ont i > 85° (quasi par la tranche).

Comparaison : 99 galaxies Q = 1 annoncées pour SPARC ; 84 retenues par Flynn (avec ses exclusions propres à ω, non appliquées ici). Écart avec Flynn : -22 galaxie(s).

Liste du contrôle haute qualité : `results/zenodo_v41_inspection.json` (clé `sparc_hq`).
