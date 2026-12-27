# Note V77 — Tour 27 : bilan d'énergie de la bulle, et la « masse inversée » de Valentin

[← V76](NOTE_V76_TOUR_26_BORD_DE_LA_BULLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V78 →](NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md)

**En une phrase :** Le bilan échoue ; deux galaxies voisines isolées pèseraient 72 à 77 % de leur somme.

*Sections 56 et 57 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 56. Tour 27 — protocole et engagements avant le calcul (un bilan d'énergie pour la bulle, et la « masse inversée » de Valentin)

*Écrit le 27 décembre 2026, avant tout code du tour 27, avec la règle et les paris de Gemini. Les sections 1 à 55 restent figées.*

**Deux questions.**

- **Volet A :** un seul nombre peut-il fixer le rayon de la bulle, et dire quels objets sont en φ = 1 ?
- **Volet B, idée de Valentin :** « la courbure autour du Soleil influence-t-elle aussi les autres endroits ? N'y aurait-il pas une sorte de masse inversée ? »

**Ce que je savais avant d'écrire.** Les objets du tour 15 sont connus : ce test n'est pas aveugle. J'ai fait des estimations à la main, données plus bas. Aucun calcul n'est lancé.

### Volet A : la règle de Gemini

La phase φ = 1 gagne l'énergie ε(r) = k g_bar²/(8πG). La poussière pousse avec sa pression P(r) (équation de Jeans isotrope, halo NFW). La bulle va jusqu'au dernier rayon où ε ≥ P. Un seul nombre : k.

**Il a raison contre moi.** J'avais proposé un ε constant. La pression baisse vers l'extérieur : un ε constant mettrait donc φ = 1 dehors et φ = 0 au centre. Je garde cette forme comme contrôle.

**Ce que je vérifie ou corrige :**

- **Loin du centre, ε ne gagne que de justesse.** La pression d'un halo NFW tend aussi vers 1/r⁴, à un logarithme près. Le rayon de la bulle devrait donc être très sensible à k.
- **Son score a un plancher.** Mettre tout le monde en φ = 0 donne déjà 0, 100 et 100 %, soit **67 %**. Sa prédiction centrale (62 %) est donc impossible au meilleur k, et le bas de son intervalle aussi.
- **Ma lecture de la règle, à la main :** φ = 1 là où la masse des baryons dépasse environ 1/√k fois celle de la poussière. Dans une elliptique, les baryons dominent jusqu'à R_e. Elle devrait donc être la première en φ = 1, l'inverse de ce que veut la VCG.

**Les objets :**

| Classe | Nombre | Baryons | Halo | Critère |
| :--- | --: | :--- | :--- | :--- |
| Galaxies SPARC | 175 | courbes publiées, Υ = 0,5 et 0,7 | Moster 2013 | φ = 1 : R_b ≥ dernier point |
| Elliptiques (rotateurs lents, ATLAS³D) | 22 | profil de Hernquist, M★ = 0,8 L_K | Moster 2013 | φ = 0 : R_b ≤ R_e |
| Amas (X-COP) | 12 | gaz : modèle β (β = 2/3, r_c = 0,15 R₅₀₀) calé sur f_gaz publié ; étoiles : 1,5 % de la masse | M₅₀₀ publié | φ = 0 : R_b ≤ 0,2 R₅₀₀ |

Concentrations de Dutton et Macciò 2014 partout. La forme du gaz et la part d'étoiles des amas sont adoptées.

**Score :** S = moyenne des trois taux de réussite. Je prends le k qui le maximise. Si plusieurs k font aussi bien, je prends le milieu (en logarithme). Si le meilleur score est celui de k → 0, je le dis : la règle ne trie rien.

**Contrôles prévus :** ε constant ; baryons ajoutés dans la pression ; halos selon le type (Mandelbaum 2016) ; critères plus souples (5 R_e, R₅₀₀) ; bilan d'énergie de la galaxie de référence ; SPARC contre amas seuls.

### Volet B : la « masse inversée »

**Réponse courte à la première question : oui.** La gravité du Soleil agit partout. Elle s'affaiblit avec le carré de la distance, sans jamais s'annuler.

**Pour la seconde, cela dépend de la théorie.** Chez Newton et Einstein, une matière ordinaire ne crée aucune masse inversée. Dans les théories de type MOND, donc dans la VCG, la gravité de deux objets ne s'additionne pas simplement. Quand on lit alors le ciel avec les lois de Newton, certaines zones semblent contenir une masse **négative**. Milgrom l'a montré en 1986. Oria et al. (arXiv:2109.10160) ont cartographié ces zones autour des galaxies proches. Bílek (arXiv:2408.02725) les calcule entre deux masses. Le tour 26 en contenait une sans le dire : la bosse vient de là.

**Pourquoi c'est intéressant :** une matière noire faite de particules ne peut pas avoir une densité négative. Une telle zone, bien mesurée, départagerait les deux idées.

**Le calcul,** avec μ₂D en QUMOND : densité apparente ρ = −∇·[(ν − 1) g_N]/(4πG), hors de la matière.

1. **Autour du Soleil,** dans le champ de la Galaxie (1,917 × 10⁻¹⁰ m/s²) : masse négative à moins de 1 parsec, sans le filtre ξ.
2. **Entre deux galaxies** de 6 × 10¹⁰ M☉ séparées de 100 à 1 000 kpc, isolées ou dans un champ externe de 0,01.
3. **Avec la bulle du tour 26,** qui coupe l'effet au-delà de 260 kpc.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Meilleur score S entre 66 et 72 % | 75 % |
| W2 | Meilleur k inférieur à 1 | 75 % |
| W3 | Au k qui sépare le mieux SPARC et les amas : moins de 10 % des elliptiques en φ = 0 | 85 % |
| W4 | k pour 90 % de SPARC entre 100 et 500 | 65 % |
| W5 | SPARC contre amas seuls : 65 à 85 % de réussite moyenne | 65 % |
| W6 | Échec selon le tableau de Gemini (cas 3) | 92 % |
| W7 | Contrôle ε constant : S au-dessus de 85 % | 60 % |
| W8 | Exposant d ln R_b / d ln k entre 0,8 et 2,5 vers 100 kpc | 65 % |
| W9 | Entre deux galaxies à 500 kpc : masse négative de 0,3 à 3 fois leurs baryons | 75 % |
| W10 | Un champ externe de 0,01 la change de moins de 40 % | 65 % |
| W11 | Autour du Soleil, moins de 0,2 M☉ négative dans 1 parsec | 70 % |
| W12 | Avec la bulle, à 500 kpc de séparation, il en reste moins de la moitié | 75 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Meilleur k | [6 ; 45] |
| 2 | Exposant de R_b avec M_bar (SPARC, 10⁹ à 10¹¹ M☉) | [0,45 ; 0,90] |
| 3 | R_b pour 6 × 10¹⁰ M☉ | [25 ; 95] kpc |
| 4 | SPARC en φ = 1 | [35 ; 70] % |
| 5 | Amas en φ = 0 | [50 ; 95] % |
| 6 | Elliptiques en φ = 0 | [35 ; 75] % |
| 7 | Score maximal S | [48 ; 76] % |
| 8 | k pour 90 % de SPARC | [80 ; 450] |

Les paris 1 à 6 sont lus au meilleur k.

### Mises à jour prévues

| Cas (tableau de Gemini) | Hybride, Gemini | Hybride, moi |
| :--- | --: | --: |
| 1. Succès complet : S_min ≥ 90 % et énergie suffisante | 4,0 % | 15 % |
| 2. Partiel : S ≥ 75 % et S_min ≥ 60 % | 2,0 % | 8 % |
| 3. Échec : le reste | 1,0 % | 6,2 % |

**Pourquoi ma baisse est si petite en cas d'échec :** je m'y attends à 92 %. Un résultat attendu doit peu changer un avis. Le volet B et le contrôle ε constant ne changent aucun partage : ils servent à choisir la suite.

**Ce que ce tour ne dira pas.** Un échec fermerait cette règle-là, pas toute idée de phase. Et le volet B dit où chercher une masse inversée, pas si elle existe.

## 57. Tour 27 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 56 (commit e983c45).*

- `scripts/76_tour27_energie_bulle_v44.py` → [`results/tour27_energie_bulle_v44.json`](../results/tour27_energie_bulle_v44.json) et [`results/tour27_controles_v44.json`](../results/tour27_controles_v44.json).
- `scripts/77_tour27_controles_v44.py` → [`results/tour27_controles_apres_coup_v44.json`](../results/tour27_controles_apres_coup_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **La règle de Gemini échoue (cas 3).** Son meilleur score, 67 %, est celui d'une règle qui met tout le monde en φ = 0.
- **Ce sont les elliptiques qui bloquent.** Lue seulement au rayon de test (contrôle après coup), la règle trie bien les spirales et les amas : 97 %, avec k ≈ 141.
- **L'idée de Valentin est juste pour la VCG :** entre deux galaxies, une zone paraît avoir une masse négative. Elle est petite (8 % des baryons à 500 kpc).
- **Mais elle mène à un test bien plus fort :** deux galaxies voisines, bien isolées, ne pèsent ensemble que 72 à 77 % de leur somme. Un et un ne font pas deux.

### Volet A : un seul nombre pour la bulle ?

k nécessaire pour que la bulle atteigne le rayon de test :

| Classe | Médiane, dernier rayon (officiel) | Médiane, au rayon de test * | Ce que veut la VCG |
| :--- | --: | --: | :--- |
| Elliptiques | 0,6 | 0,6 | φ = 0, donc k grand |
| Spirales SPARC | 22 | 22 | φ = 1, donc k petit |
| Amas | 6,5 | 215 | φ = 0, donc k grand |

Les colonnes et lignes marquées * sont des contrôles ajoutés après coup.

- **Les elliptiques sont du mauvais côté.** Au rayon R_e, leurs baryons pèsent 2,7 fois leur poussière, contre 0,23 au bord des spirales. La règle les met donc en φ = 1 les premières.
- **Les amas sont un cas à part.** Dans la définition officielle, ils échouent à cause du gaz que j'ai supposé jusqu'à 3 R₅₀₀, bien au-delà du rayon testé. Lue au rayon de test, la règle les classe tous bien.
- **Avec k = 18, le choix de Gemini,** 41 % des spirales sont en φ = 1, et le score tombe à 14 %.

| k | Spirales en φ = 1 | Elliptiques en φ = 0 | Amas en φ = 0 | Score |
| :--- | --: | --: | --: | --: |
| Meilleur k officiel (k → 0) | 0 % | 100 % | 100 % | 67 % |
| k = 18 | 41 % | 0 % | 0 % | 14 % |
| k = 112 (90 % des spirales) | 90 % | 0 % | 0 % | 30 % |
| k = 141, au rayon de test * | 94 % | 0 % | 100 % | 65 % |

**Les autres contrôles prévus ne sauvent pas la règle :** baryons dans la pression (67 %), halos selon le type (67 %), critères plus souples (68 %).

**Énergie de la galaxie de référence :** insuffisante à k = 18 (2,3 contre 4,0 × 10⁵⁹ erg), suffisante à k = 112.

**Le rayon de la bulle reste fragile** * : à k = 141, la médiane des spirales massives passe de 89 à 461 kpc selon la table de halos choisie.

### Ma propre idée, ε constant : un faux succès

Mettre φ = 1 là où la pression est assez basse trie les trois classes à 97 %, au rayon de test. Le seuil vaut 1,6 fois a₀²/(8πG). C'est tentant, mais trompeur :

- **Sur toute la zone mesurée des spirales,** le score tombe à 77 % : leur centre serait en φ = 0.
- **Plus loin du centre** *, tout bascule : à 5 R_e, il ne reste que 32 % des elliptiques en φ = 0 ; à R₅₀₀, 0 % des amas.
- **La règle sépare surtout les endroits,** pas les objets : la gravité y vaut 0,4 a₀ pour les spirales, 2,5 pour les amas et 4,8 pour les elliptiques.

Gemini avait donc raison de l'écarter.

### Volet B : la masse inversée de Valentin

**Autour du Soleil,** sans le filtre ξ : −0,58 M☉ dans les zones négatives et +0,96 M☉ dans les zones positives, à moins de 1 parsec. Cette version sans filtre est déjà exclue (Cassini, Note V45 ; étoiles binaires, tour 18). Dans la branche principale (ξ = 40 pc), l'effet devrait disparaître à cette échelle (non recalculé).

**Entre deux galaxies** de 6 × 10¹⁰ M☉ : un disque plat, à mi-chemin, perpendiculaire à la ligne qui les joint. Masse négative, en part de leurs baryons :

| Séparation | Isolées | Champ externe de 0,01 | Avec la bulle du tour 26 |
| :--- | --: | --: | --: |
| 100 kpc | 1,7 % | 1,7 % | 1,7 % |
| 200 kpc | 3,3 % | 3,3 % | 3,3 % |
| 300 kpc | 4,9 % | 4,9 à 5,0 % | 4,9 % |
| 500 kpc | 8,1 % | 8,3 à 8,4 % | 5,6 % |
| 1 000 kpc | 16,1 % | 21,3 à 29,5 % | 0,0 % |

**C'est trop peu pour être vu directement.** Mais la même cause a un effet bien plus grand sur l'ensemble de la paire.

### Un et un ne font pas deux *

Masse apparente de deux galaxies voisines, divisée par la somme des deux prises séparément (rayon égal à trois fois leur distance) :

| Séparation | Isolées | Champ 0,01 | Champ 0,03 | Paires pour 5σ, aujourd'hui | Paires pour 5σ, avec Rubin |
| :--- | --: | --: | --: | --: | --: |
| 100 kpc | 0,73 | 0,73 | 0,89 | 26 500 | 3 500 |
| 200 kpc | 0,72 | 0,78 | 0,99 | 45 900 | 6 000 |
| 300 kpc | 0,72 | 0,91 | 0,99 | 81 500 | 10 600 |

- **La limite théorique est 0,71** (1/√2) : dans ce régime, la gravité grandit comme la racine de la masse.
- **Avec des particules, les masses s'ajoutent :** on attend un rapport proche de 1, à vérifier avec des simulations. C'est donc un vrai test de MOND, et de la VCG à l'intérieur de sa bulle.
- **L'idée n'est pas nouvelle chez les spécialistes :** Bílek (arXiv:2408.02725) propose déjà de comparer le halo d'une paire à la somme de deux halos.
- **Ces nombres de paires sont optimistes :** erreurs statistiques seules (celles de Li et al.), au champ externe de 0,01. Avec un champ de 0,03, il en faut 1,7 à 4,8 fois plus.
- **Dans la VCG, la poussière chassée rétablit la masse au-delà de la bulle.** Il faudra refaire ce calcul avec elle.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| W1 | Meilleur score entre 66 et 72 % | 66,7 % | ✓ |
| W2 | Meilleur k inférieur à 1 | k → 0 | ✓ |
| W3 | Au k spirales–amas, moins de 10 % des elliptiques en φ = 0 | 5 % | ✓ |
| W4 | k pour 90 % de SPARC entre 100 et 500 | 112 | ✓ |
| W5 | Spirales contre amas : 65 à 85 % | 52 % | ✗ |
| W6 | Échec (cas 3) | cas 3 | ✓ |
| W7 | ε constant : score au-dessus de 85 % | 77 % | ✗ |
| W8 | Exposant d ln R_b / d ln k entre 0,8 et 2,5 | 0,84 | ✓ |
| W9 | Paire à 500 kpc : 0,3 à 3 fois les baryons | 0,08 | ✗ |
| W10 | Champ externe de 0,01 : moins de 40 % d'effet | 3 % | ✓ |
| W11 | Soleil : moins de 0,2 M☉ négative | 0,58 | ✗ |
| W12 | Avec la bulle, moins de la moitié | 69 % | ✗ |

**7 justes sur 12.** Pour W7, j'ai pris la lecture stricte du critère de Gemini (φ = 1 jusqu'au dernier point, donc sur toute la zone). Au seul dernier point, le score serait de 97 %. Pour W5, les deux lectures (52 et 97 %) sortent de ma fourchette.

| | Pari de Gemini | Intervalle | Résultat | |
| :--- | :--- | :--- | --: | :--: |
| 1 | Meilleur k | [6 ; 45] | k → 0 | ✗ |
| 2 | Exposant de R_b | [0,45 ; 0,90] | aucune bulle | ✗ |
| 3 | R_b, 6 × 10¹⁰ M☉ | [25 ; 95] kpc | 0 kpc | ✗ |
| 4 | SPARC en φ = 1 | [35 ; 70] % | 0 % | ✗ |
| 5 | Amas en φ = 0 | [50 ; 95] % | 100 % | ✗ |
| 6 | Elliptiques en φ = 0 | [35 ; 75] % | 100 % | ✗ |
| 7 | Score maximal | [48 ; 76] % | 66,7 % | ✓ |
| 8 | k pour 90 % de SPARC | [80 ; 450] | 112 | ✓ |

**2 justes sur 8.** Ses six erreurs ont une seule cause : le plancher de 67 %, signalé avant le calcul. Avec son k = 18, il aurait eu raison sur SPARC (41 %), et presque sur R_b (24 kpc), mais pas sur l'exposant (0,37), les amas ni les elliptiques. Son pronostic de fond était le bon : aucun k ne satisfait les trois classes.

**Cumul depuis le début :** 194 prédictions justes sur 279 pour moi, 136 sur 180 pour Gemini.

### Mise à jour

**Cas 3, prévu à 92 %. L'hybride passe de 6,5 à 6,2 % chez moi,** au profit des particules (87,3 %). MOND et les autres restent à 6,5 %.

### Ce que je retiens

- **Un bilan d'énergie local ne suffit pas à reconnaître une elliptique.** À son centre, elle ressemble trop à une spirale dense.
- **Mais faut-il vraiment que les elliptiques soient en φ = 0 à R_e ?** Les baryons y dominent : on y voit mal la différence entre les deux phases. La VCG le suppose, sans que ce dépôt le démontre. Si on lève cette exigence, la règle redevient intéressante, et il faudra la tester sur des objets qui n'ont pas servi à la régler.
- **L'idée de Valentin ouvre un test nouveau pour ce projet :** peser des paires de spirales isolées par lentillage.

**Limites.** Objets déjà vus. Halos moyens, sans dispersion. Gaz et étoiles des amas adoptés. Profil adopté pour la galaxie de référence (échelle de 4 kpc). Volet B : galaxies ponctuelles, μ₂D partout sauf dans la colonne « bulle ». **Une erreur corrigée en route :** mon premier calcul autour du Soleil donnait −2,5 M☉ négatives, parce que je sortais de ma table tout près de lui. Un test de conservation l'a révélé ; les autres chiffres n'ont pas changé.
