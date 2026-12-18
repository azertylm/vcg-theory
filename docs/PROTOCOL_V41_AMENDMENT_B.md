# Amendement B au protocole V41 : la loi stable du Selle 1 (hypothèse H_B)

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Rédigé et gelé le :** 18 décembre 2026, en fin d'après-midi, **avant toute recherche, inspection ou score de données indépendantes** pour cette hypothèse.
**Rattachement :** protocole [`PROTOCOL_INDEPENDENT_V41.md`](PROTOCOL_INDEPENDENT_V41.md) (texte principal `5ce2c44`, amendement A `0201182`). Ces fichiers ne sont pas modifiés ; leurs empreintes sont dans [`V41_SHA256SUMS.txt`](../V41_SHA256SUMS.txt).
**Origine :** [Note V42](NOTE_V42_ACTION_SELLE1.md) (commit `28f3d43`) : dans un plongement khronométrique, μ₂D est instable au-delà de (2 + √3) a₀ ; une loi stable est nécessaire.

## 0. Statut de transparence

- Travail exploratoire, calculs assistés par IA, **non relu par des pairs**.
- **Rédigé après :** (a) l'exécution V41.1 (commits `883f461` et `f274593`) : contrôle SPARC calculé ; aucune galaxie indépendante admissible ; seules la structure des tables d'Oh et al. 2015 (VizieR J/AJ/149/180 : courbes totales et « matière noire seule » normalisées, masses intégrées) et celle de Walter et al. 2008 ont été vues, **sans aucun résidu** ; (b) la Note V42, qui choisit H_B **sur SPARC**, c'est-à-dire sur les données mêmes qui ont servi à ajuster μ₂D et McGaugh.
- **Rédigé avant :** toute recherche d'un nouveau jeu, toute lecture de profils indépendants et tout résidu calculé hors SPARC, pour quelque loi que ce soit.
- Le texte principal et l'amendement A restent l'analyse principale de μ₂D. L'amendement B **ajoute** une hypothèse, un élargissement des sources et une règle de décision ; il ne retire rien.
- Les §1 à §8 ont été écrits **avant** le calcul du contrôle SPARC de H_B. Le §9 (valeurs de contrôle, lecture et règle secondaire 9.3) l'a été **après** ce contrôle, qui ne porte que sur SPARC ; la règle secondaire est rapportée à côté de la règle principale, jamais à sa place.

## 1. Hypothèse ajoutée H_B (gelée)

Loi « McGaugh stabilisée stricte » (Note V42, §5), avec y = g_bar / a₀ :

- ν_B(y) = 1 / (1 − e^(−√y)) si y ≤ y* ;
- ν_B(y) = 1 + [D_max + ε ln(y / y*)] / y si y > y*.

| Constante | Valeur gelée | Origine |
| :--- | :--- | :--- |
| t*, solution de 1 − t/2 = e^(−t) | 1,59362 | point où d(g_obs)/d(g_bar) = 1 pour la loi de McGaugh |
| y* = t*² | 2,53964 | idem |
| D_max = y* (ν(y*) − 1) | 0,64761 | continuité en y* |
| ε | 0,01 | choisi dans la Note V42, **non ajusté** |
| a₀ | **1,071 × 10⁻¹⁰ m/s²** | ajustement hiérarchique SPARC (`scripts/13_action_selle1_v42.py`, valeur exacte 1,0710 × 10⁻¹⁰) |

Propriétés : d(g_obs)/d(g_bar) ≥ 1 partout (stabilité du plongement khronométrique) ; H_B coïncide avec la loi de McGaugh pour y ≤ y*. Code gelé : `scripts/14_run_v41b.py` (fonction `nu_B`), dont les constantes sont vérifiées contre la formule à l'import.

## 2. Ce qui ne change pas

Les a₀ gelés des trois modèles d'origine (0,77 ; 1,062 ; 1,20), la règle M/L M1 (principale) et M2a (secondaire), le filtre errV/V < 0,15, les critères d'inclusion du §2, les métriques du §3, les seuils de verdict du §4, la graine **20261218**, les **2 000** tirages, les variantes S1 à S4 de l'amendement A et la règle de recouvrement avec SPARC. Aucun ajustement par galaxie (M/L, distance, inclinaison). Le moteur de calcul reste `scripts/11_run_v41_independent.py`, importé sans modification.

## 3. Métriques pour H_B

- Identiques au §3 du protocole : biais, RMS, χ² réduit, Δ(−2 ln L) face à McGaugh, à MOND simple **et à μ₂D(0,77)**, pente Σ₀, naines riches en gaz.
- σ_int de H_B est calibré **une seule fois** sur le contrôle SPARC haute qualité (règles M1 et M2a), puis gelé (§9). Pour les modèles d'origine, les σ_int gelés de V41.1 sont repris tels quels.
- Le bootstrap de H_B utilise la graine 20261218, H_B étant évalué en premier ; les métriques ponctuelles des quatre modèles d'origine restent celles de V41.1 (contrôle de cohérence au §9).
- **Sous-test descriptif T1 (queue stable) :** points tels que g_bar > y* a₀ ; résidu moyen de H_B et de McGaugh. Ce sous-test n'entre pas dans le verdict : l'écart attendu entre les deux lois est inférieur à 0,01 dex (§9), trop faible pour les incertitudes de M/L.

## 4. Verdict pour H_B (écrit avant exécution)

Évalué séparément pour chaque jeu indépendant, en M1 (principal) et M2a (secondaire), avec la règle S4 de l'amendement A (si M1 et M2a diffèrent, le résultat est « non concluant ») :

- **Cohérent** si les trois conditions tiennent : |⟨Δ⟩| < 0,05 dex ; RMS ≤ 1,25 × le RMS du contrôle SPARC de H_B pour la même règle M/L ; pente Σ₀ compatible avec 0 à moins de 2σ (ou non calculable, ce qui est signalé).
- **Échec clair** si au moins une condition tient : |⟨Δ⟩| > 0,10 dex à plus de 3σ sur les naines riches en gaz ; ou Δ(−2 ln L) > 10 face à McGaugh sur un jeu indépendant propre.
- **Non concluant** dans tous les autres cas, ou si un jeu compte moins de 8 galaxies retenues.

## 5. Règle de décision sur la loi du Selle 1 (écrite avant exécution)

Sur l'ensemble des jeux indépendants exploitables, en règle M1 et analyse principale, avec Δ = Σ[−2 ln L(μ₂D) − (−2 ln L(H_B))] (positif : μ₂D moins bonne), dans cet ordre :

1. Si H_B est en **échec clair** sur un jeu : **H_B est rejetée**. La Note V42 reste vraie (μ₂D instable) : la VCG n'a alors plus de loi galactique stable validée, et cela sera publié tel quel.
2. Sinon, si Δ < −10 : **μ₂D est nettement meilleure** ; le plongement khronométrique de la Note V42 est mis en difficulté. La VCG doit alors sauver μ₂D par un autre mécanisme (dynamique de φ) ou renoncer à ce plongement.
3. Sinon, si H_B est **cohérente** sur tous les jeux exploitables et Δ ≥ 0 : **H_B devient la loi de travail du Selle 1** ; μ₂D devient historique.
4. Sinon : **non concluant**. H_B reste la loi de travail provisoire, justifiée par la seule théorie (Note V42), sans validation.

Cette règle est codée dans `decide_law` (`scripts/14_run_v41b.py`).

## 6. Données admissibles (élargissement écrit avant toute recherche)

- **Jeux 1 et 2** du protocole (LITTLE THINGS et THINGS hors SPARC) restent prioritaires, aux mêmes conditions.
- **Jeu 3 (nouveau) :** tout autre relevé hors SPARC dont la décomposition baryonique est publiée et vérifiable : profils Vgas(r), Vdisk(r), Vbul(r) (ces deux derniers pour Υ = 1), ou densités surfaciques converties par la formule du disque fin sans paramètre libre (amendement A, A5).
- **Bande stellaire :** 3,6 µm (Spitzer) ou 3,4 µm (WISE W1), avec les Υ gelés appliqués tels quels ; la bande est indiquée dans le rapport. Toute autre bande est exclue.
- **Interdits :** baryons reconstruits ou approchés (par exemple V_bar² = V_tot² − V_DM²), numérisation de figures, ajustement de M/L, de distance ou d'inclinaison.
- **Hélium :** profils Vgas pris tels quels si l'hélium est inclus ; sinon Vgas est multiplié par √1,33 (masse × 1,33), ce qui est signalé.
- **Points et galaxies :** filtres du protocole ; N_pts ≥ 6 pour les naines, ≥ 10 pour les spirales en analyse principale ; N_pts ≥ 10 pour tous en variante S1 ; 30° ≤ i ≤ 85° si l'inclinaison est fournie. Une galaxie présente dans SPARC (noms normalisés et alias) n'entre que dans le contrôle. M2a n'est calculée que pour les galaxies avec L[3,6], R_d et M_HI publiés.
- **Procédure de recherche, dans cet ordre :** (1) demande aux auteurs de LITTLE THINGS et de THINGS des profils Vgas(r) et V★(r) ; (2) recherche dans VizieR, Zenodo et les suppléments de revues (mots clés « rotation curve », « mass model », « Vgas », « Vdisk »). Chaque source examinée est inscrite dans `results/V41B_SOURCES_LOG.csv` (source, adresse, date, colonnes présentes, admissible ou non, motif) **avant** tout calcul. Avant le gel d'un lecteur, seuls la liste des colonnes et le nombre de points peuvent être lus.

## 7. Étapes et code

1. Cet amendement, le moteur `scripts/14_run_v41b.py` et le test `tests/test_v41b_protocol.py` sont gelés ensemble (empreintes dans `V41B_SHA256SUMS.txt`).
2. Contrôle SPARC de H_B (σ_int, RMS de référence) : `python scripts/14_run_v41b.py --control`, gelé avec le reste (§9).
3. Recherche des sources (§6), consignée dans le journal.
4. Pour chaque jeu admis : un convertisseur versionné écrit le format standard (`MANIFEST.json`, `galaxies.csv`, fichiers `*_rotmod.dat`). **Le convertisseur ne calcule aucun résidu et n'importe aucune loi** ; un test le vérifie. Il est versionné avant le premier score.
5. Score : `python scripts/14_run_v41b.py --independent <dossier> --label <nom>`. Un jeu n'est scoré qu'une fois ; le script refuse d'écraser un résultat.

## 8. Engagements et hors protocole

- Le verdict et la décision du §5 sont publiés intégralement, **y compris en cas d'échec** de H_B ou de μ₂D. Tout écart au présent texte est signalé comme tel.
- Hors protocole : si H_B est adoptée, les chiffres V38.3 qui dépendent de a₀ et de la vitesse du khronon (rayons de quench, bilan de la poussière, binaires larges, trou noir R306) seront recalculés ; ce n'est pas une partie du test. L'horodatage externe (DOI) reste à faire ([`DOI_V41_A_RENSEIGNER.md`](DOI_V41_A_RENSEIGNER.md)).

## 9. Valeurs de contrôle (SPARC, calculées après la rédaction des §1 à §8, avant le gel)

Rapport : [`results/V41B_CONTROL_REPORT.md`](../results/V41B_CONTROL_REPORT.md) ; données : `results/v41b_control.json`.

### 9.1 Valeurs gelées pour H_B

62 galaxies SPARC haute qualité, 1 543 points (sélection de V41.1). Les métriques ponctuelles des quatre modèles d'origine sont identiques à celles de V41.1 (écart maximal : 0).

| Règle M/L | σ_int (gelé) | RMS de référence | Biais (dex) | Δ(−2 ln L) face à McGaugh | face à MOND simple | μ₂D − H_B | Pente Σ₀ |
| :--- | --: | --: | --: | --: | --: | --: | --: |
| M1 | 0,1211 | 0,1302 | +0,026 ± 0,014 | −9,3 | +81,1 | −9,8 | −0,018 ± 0,028 (−0,6σ) |
| M2a | 0,1225 | 0,1321 | +0,002 ± 0,015 | +4,8 | −66,8 | +6,9 | −0,081 ± 0,028 (−2,9σ) |

### 9.2 Lecture

- À M/L fixe et sans nuisances, le classement entre μ₂D et H_B **s'inverse** d'une règle M/L à l'autre : μ₂D fait mieux de 9,8 unités en M1, H_B de 6,9 en M2a. Sur le contrôle, l'écart entre les deux lois est donc du même ordre que l'effet du M/L supposé. La règle principale du §5, fondée sur M1 seule, est fragile : son seuil de 10 unités est à peine supérieur à l'écart du contrôle.
- En M2a, la pente Σ₀ du contrôle est à −2,9σ pour H_B, comme pour μ₂D et McGaugh en V41.1 : c'est l'effet du M/L déjà vu en V40.3, pas une propriété de la loi.
- Sous-test T1 : 194 points (M1) au-dessus de y* a₀ = 2,72 × 10⁻¹⁰ m/s² ; résidus moyens +0,014 dex (H_B) et +0,019 dex (McGaugh). Écart attendu entre les deux lois : au plus 0,009 dex (à 10⁻⁹ m/s²).
- Le contrôle n'est pas un test : le a₀ de H_B a été ajusté sur SPARC.

### 9.3 Règle secondaire (ajoutée après le contrôle)

La décision du §5 est recalculée en M2a. Elle n'est dite **robuste** que si M1 et M2a donnent la même issue ; sinon, l'issue robuste est « non concluant ». Les deux issues (principale et robuste) sont publiées côte à côte. Code : `decide_law_robust` (`scripts/14_run_v41b.py`).
