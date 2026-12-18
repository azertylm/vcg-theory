# Inspection du corpus Zenodo V41 (étape 2 du protocole)

*Calculs assistés par IA, non relus par des pairs. Aucun résidu ni score μ₂D / McGaugh n'est calculé à cette étape.*

Protocole gelé : [`docs/PROTOCOL_INDEPENDENT_V41.md`](../docs/PROTOCOL_INDEPENDENT_V41.md).

## 1. Accès au corpus

- Enregistrement : `10.5281/zenodo.21768240` (API `https://zenodo.org/api/records/21768240`)
- Statut : **téléchargé depuis l'API Zenodo et versionné dans data/external/flynn_zenodo_21768240/**

- Titre : Unified Galaxy Rotation Curve Corpus (v7.1): SPARC + THINGS + LITTLE THINGS + WALLABY DR2 · version : None · publié le 2026-08-03

| Fichier | Taille (octets) | Somme de contrôle |
|---|--:|---|
| `READMEv7.md` | 18512 | `md5:69ccc05399a80dcbd301d69b3a8d3cb1` |
| `update_v7_csv_v1.3.py` | 12861 | `md5:deca8cc378a262d2cb57f089d389a7f6` |
| `rotation_curve_corpus_v7.1_flat.csv` | 98880 | `md5:cdbcb82d3f911c16ba2e465882608e2c` |
| `rotation_curve_corpus_v7.jsonl` | 1430088 | `md5:0fef79e0d6ab04c9d79861738b58c8bb` |
| `corpus_description_sheet_v7.docx` | 19398 | `md5:3c4960781460126dfc32268e4ec9bcd2` |
| `make_v7_jsonl_v1.2.py` | 19060 | `md5:169c1fea52bbaed56cc938ab4ff012a6` |
| `make_figures_v7.py` | 9645 | `md5:6018593786cd79900a79bcb81ecd1e8a` |
| `rotation_curve_corpus_v7.json` | 2114887 | `md5:844f70c91e1e0518f3029ce23bf0979f` |
| `rotation_curve_corpus_v7_by_galaxy.zip` | 614962 | `md5:813b8032a9bd7d7904ee9ff2d750fcae` |
| `rotation_curve_corpus_v7_flat.xlsx` | 85645 | `md5:b928e136967a66e704b96e3c2c82da80` |
| `wallaby_ingest.py` | 11350 | `md5:84238aea9fa84c18d4f5893b6e887ce8` |
| `clean_v7_json_v1.1.py` | 12313 | `md5:ee2fa717561ded78cf852f2de9f0a461` |

Les scripts Python du corpus sont inventoriés mais jamais exécutés.

## 2. Colonnes disponibles par relevé

| Relevé | Galaxies | Colonnes par point | Vobs | errV | Vgas | Vdisk | Vbul | SBdisk | Rdisk | D | i | Q |
|---|--:|---|---|---|---|---|---|---|---|---|---|---|
| LITTLE THINGS | 26 | `Rad, Vobs, errV` | oui | oui | **non** | **non** | **non** | **non** | **non** | oui | oui | **non** |
| SPARC | 175 | `Rad, SBbul, SBdisk, Vbul, Vdisk, Vgas, Vobs, errV` | oui | oui | oui | oui | oui | oui | **non** | oui | oui | **non** |
| THINGS | 34 | `Rad, Vrot, e_Vrot` | oui | oui | **non** | **non** | **non** | **non** | **non** | oui | oui | **non** |
| WALLABY | 203 | `Rad, Vdisp, Vrot` | oui | **non** | **non** | **non** | **non** | **non** | **non** | oui | oui | **non** |

« oui » pour D et i : champs `distance_mpc` et `inc_deg` au niveau de la galaxie. Le champ `quality_tier` du corpus n'est pas le drapeau Q de SPARC.
Champs complets : `results/zenodo_v41_inspection.json`.

## 3. Recouvrement avec `data/sparc/` et éligibilité neutre

Éligibilité neutre = critères du protocole qui ne dépendent d'aucun modèle (points r > 0, V > 0, errV/V < 0,15 ; 30° ≤ i ≤ 85°), avant la condition sur les baryons.

| Relevé | Galaxies | Déjà dans SPARC | Hors SPARC | dont avec courbe | éligibles N ≥ 6 | éligibles N ≥ 10 | Vgas + Vdisk dans Zenodo |
|---|--:|--:|--:|--:|--:|--:|---|
| THINGS | 34 | 15 | 19 | 6 | 6 | 6 | **non** : complément requis |
| LITTLE THINGS | 26 | 8 | 18 | 18 | 11 | 10 | **non** : complément requis |
| WALLABY | 203 | 0 | 203 | 203 | 134 | 45 | **non** : complément requis |

**THINGS**

- Dans SPARC : DDO154 (= DDO154), HoII (= UGC04305), IC2574 (= IC2574), NGC2366 (= NGC2366), NGC2403 (= NGC2403), NGC2841 (= NGC2841), NGC2903 (= NGC2903), NGC2976 (= NGC2976), NGC3198 (= NGC3198), NGC3521 (= NGC3521), NGC4214 (= NGC4214), NGC5055 (= NGC5055), NGC6946 (= NGC6946), NGC7331 (= NGC7331), NGC7793 (= NGC7793)
- Hors SPARC, éligibles (N ≥ 6) : NGC3031, NGC3621, NGC3627, NGC4736, NGC4826, NGC925
- Hors SPARC, sans courbe de rotation : DDO53, HoI, M81DwA, M81DwB, NGC1569, NGC3077, NGC3184, NGC3351, NGC4449, NGC5194, NGC5236, NGC5457, NGC628

**LITTLE THINGS**

- Dans SPARC : DDO_126 (= UGC07559), DDO_154 (= DDO154), DDO_168 (= DDO168), DDO_50 (= UGC04305), DDO_87 (= UGC05918), HARO_29 (= UGCA281), NGC_2366 (= NGC2366), WLM (= UGCA444)
- Hors SPARC, éligibles (N ≥ 6) : CVnIdwA, DDO_101, DDO_133, DDO_210, DDO_43, DDO_47, DDO_52, DDO_70, F564-V3, IC_1613, UGC_8508
- Hors SPARC, sans courbe de rotation : aucune

**WALLABY**

- Dans SPARC : aucune
- Hors SPARC, éligibles (N ≥ 6) : WALLABY_J094524-480828, WALLABY_J094944-471059, WALLABY_J100036-465940, WALLABY_J100123-434533, WALLABY_J100239-452950, WALLABY_J100342-270137, WALLABY_J100351-273417, WALLABY_J100426-282638, WALLABY_J100539-282633, WALLABY_J100656-450242, WALLABY_J100916-431959, WALLABY_J101331-434904, WALLABY_J101359-253824, WALLABY_J101441-285221, WALLABY_J101655-485238, WALLABY_J102017-253913, WALLABY_J103023-302336, WALLABY_J103523-281855, WALLABY_J103653-270311, WALLABY_J103702-273359, WALLABY_J103818-285307, WALLABY_J103915-301757, WALLABY_J103918-265030, WALLABY_J104016-274630, WALLABY_J104059-270456, WALLABY_J104309-300301, WALLABY_J104311-261500, WALLABY_J122708+055255, WALLABY_J122710+071549, WALLABY_J123026+041450, WALLABY_J123138+035620, WALLABY_J123228+002315, WALLABY_J123427+021108, WALLABY_J123630+001315, WALLABY_J123805-000137, WALLABY_J123911+004305, WALLABY_J123917-003149, WALLABY_J124111+012435, WALLABY_J124111-013526, WALLABY_J124231+035729, WALLABY_J124232-012111, WALLABY_J124240+012047, WALLABY_J124257-011345, WALLABY_J124317-003841, WALLABY_J124350-003344, WALLABY_J124433-021916, WALLABY_J124508-002747, WALLABY_J124645+055723, WALLABY_J124753-011107, WALLABY_J124947+035042, WALLABY_J124950+025100, WALLABY_J125451+023900, WALLABY_J125548+041805, WALLABY_J125549+040049, WALLABY_J125604+034843, WALLABY_J125907-121329, WALLABY_J125939-145813, WALLABY_J125956-192430, WALLABY_J130017-122041, WALLABY_J130053-132655, WALLABY_J130059-143042, WALLABY_J130148-114530, WALLABY_J130203-145302, WALLABY_J130213-145817, WALLABY_J130235-113803, WALLABY_J130305+035925, WALLABY_J130314-172514, WALLABY_J130315+074816, WALLABY_J130415-102023, WALLABY_J130515-165316, WALLABY_J130516-172641, WALLABY_J130558+035723, WALLABY_J130618-173039, WALLABY_J130739+062006, WALLABY_J130806-144640, WALLABY_J130815-210002, WALLABY_J130818-143213, WALLABY_J130854-163609, WALLABY_J130906+051433, WALLABY_J130943-163617, WALLABY_J130947-101916, WALLABY_J131029-213510, WALLABY_J131035-214450, WALLABY_J131122+032431, WALLABY_J131234-173225, WALLABY_J131237-142630, WALLABY_J131400-164707, WALLABY_J131430-173154, WALLABY_J131658-163757, WALLABY_J131702-104612, WALLABY_J131706-161516, WALLABY_J131712-171511, WALLABY_J131739-213708, WALLABY_J131830-143635, WALLABY_J131840-150339, WALLABY_J132017-144841, WALLABY_J132043-220256, WALLABY_J132148-131222, WALLABY_J132402-243938, WALLABY_J132433-210813, WALLABY_J132441-194214, WALLABY_J132519-210812, WALLABY_J132529-201001, WALLABY_J132635-221419, WALLABY_J133010-240841, WALLABY_J133019-220858, WALLABY_J133041-233009, WALLABY_J133058-215044, WALLABY_J133103-150604, WALLABY_J133103-160750, WALLABY_J133214-210542, WALLABY_J133314-160715, WALLABY_J133348-244525, WALLABY_J133741-150605, WALLABY_J133801-225524, WALLABY_J134019-235122, WALLABY_J163512-580438, WALLABY_J163518-581311, WALLABY_J163650-601632, WALLABY_J163924-565221, WALLABY_J164052-602341, WALLABY_J164249-610527, WALLABY_J164740-600851, WALLABY_J165103-600109, WALLABY_J165644-622413, WALLABY_J165724-595238, WALLABY_J165804-605308, WALLABY_J165901-601241, WALLABY_J165949-584125, WALLABY_J170303-614604, WALLABY_J170915-613637, WALLABY_J171015-615505, WALLABY_J171804-575135, WALLABY_J172007-600928
- Hors SPARC, sans courbe de rotation : aucune

## Conséquence pour le protocole

Le protocole exclut toute galaxie sans décomposition baryonique publiée et vérifiable. Le corpus Zenodo ne fournit Vgas/Vdisk/Vbul que pour SPARC : les galaxies LITTLE THINGS et THINGS hors SPARC ne sont utilisables que si leurs modèles de masse publiés (Oh et al. 2015 pour LITTLE THINGS ; de Blok et al. 2008 pour THINGS) sont récupérés et versionnés. Sans ce complément, elles sont toutes exclues et la validation indépendante V41 n'a pas d'échantillon.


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
