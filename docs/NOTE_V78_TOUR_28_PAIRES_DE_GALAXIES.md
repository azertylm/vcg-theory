# Note V78 — Tour 28 : un et un font-ils deux ? (idée de Valentin)

[← V77](NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V79 →](NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md)

**En une phrase :** Dans MOND, deux spirales voisines pèsent 74 % de leur somme, mais ce test ne donnera que 2,1σ avec Rubin.

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 28, avec les règles et les paris de Gemini.*

**La question.** Deux galaxies voisines pèsent-elles autant que la somme des deux ? Avec des particules, oui à peu près. Dans une théorie de type MOND, non : la gravité ne s'additionne pas.

**Ce que ce tour est.** Une étude théorique, et un calcul de faisabilité. **Aucun partage ne change.**

**Ce que je savais avant d'écrire.** Le tour 27 donne déjà le rapport en μ₂D : environ 0,75 à 300 kpc, pour deux galaxies séparées de 200 kpc. Le pari 1 de Gemini ne prend donc guère de risque. Je n'ai rien calculé pour la VCG avec sa bulle, ni pour ΛCDM.

### La grandeur mesurée

Q(R) = ΔΣ autour du milieu de la paire / somme des ΔΣ des deux galaxies prises seules, placées aux mêmes endroits.

Gemini insiste avec raison sur « aux mêmes endroits » : sinon Q change de 9 % pour une simple raison de géométrie. J'ai vérifié sa formule (0,914 pour une sphère isotherme). Le calcul du tour 27 utilisait déjà cette définition.

### Vérification des affirmations de Gemini

- **« Aucune mesure publiée » : c'est presque vrai.** Gonzalez et al. 2019 (A&A 621, A90, arXiv:1811.04940) mesurent le lentillage de 388 paires, dont 207 bleues. Mais elles sont à moins de 36 kpc l'une de l'autre, sans critère d'isolement, et sans galaxies seules pour comparer. **Je n'ai pas lu leurs masses,** pour garder un test à l'aveugle possible.
- **SDSS :** le catalogue d'Argudo-Fernández et al. 2015 contient 1 240 paires isolées pour 3 702 galaxies isolées. Sa fourchette (1 000 à 2 500) est bonne.
- **Rayon de la bulle commune : il se trompe d'exposant.** Il écrit que le rayon croît comme la racine de la masse, soit 370 kpc. Mais sa propre règle du tour 26 donne une puissance 1/4 : 2^(1/4) × 260 = **309 kpc**. J'utilise sa règle, et je garde 370 kpc comme contrôle.
- **Les autres références** citées de mémoire ne sont pas vérifiées. Je ne m'en sers pas.

### Les modèles

Référence : deux galaxies de 6 × 10¹⁰ M☉ de baryons, à 200 kpc l'une de l'autre, champ externe e = 0,01. Moyenne sur toutes les orientations.

| Modèle | Paire | Galaxies seules |
| :--- | :--- | :--- |
| MOND | loi de McGaugh, QUMOND exact, somme des deux baryons | la même loi, une à la fois |
| ΛCDM, officiel | un seul halo commun de masse 2 M₂₀₀, centré au milieu | deux halos du tour 26 |
| ΛCDM, contrôle | deux halos superposés (Q = 1 par construction) | idem |
| VCG, officiel | bulle commune de 309 kpc, μ₂D dedans, poussière des deux halos chassée dans une enveloppe jusqu'à 3 r₂₀₀ de la paire | bulle et enveloppe du tour 26 |
| VCG, contrôle | bulle de 370 kpc | idem |

### Combien de paires, et combien de fausses ?

- **Nombre utilisable aujourd'hui :** je pars des 66 218 galaxies isolées de Li et al. 2026 et du rapport paires / galaxies isolées d'Argudo-Fernández (0,33). Je garde les séparations de 100 à 300 kpc (part calculée avec la corrélation des galaxies), un rapport de masse sous 3 (35 % des paires, de 25 à 50) et deux spirales (50 %, de 40 à 65).
- **Fausses paires :** simulation avec la corrélation à deux points des galaxies bleues, l'expansion et des vitesses propres. Une paire est fausse si la vraie distance dépasse 1 Mpc. Coupe : 300 km/s, puis 150 km/s en contrôle. Pour une fausse paire, Q = 1 dans tous les modèles.

### La puissance du test

- **Erreurs :** celles de Li et al. (150 à 800 kpc), ramenées au nombre de paires. Avec Rubin : sources du tour 25 et six fois plus de paires.
- **Plancher :** 3 % sur Q, corrélé en rayon. Il est plus bas qu'au tour 25, car les erreurs communes aux paires et aux galaxies seules s'annulent.
- **Incertitude sur ΛCDM :** Q = 1,02 ± 0,09, valeur de Gemini. Contrôle à ± 0,03, si des simulations la réduisent.
- **Nuisances :** champ externe (± 0,4 dex), part de fausses paires (± 0,08).
- **Signification :** données sans bruit du modèle vrai, ajustement du modèle faux. Je calcule les deux sens et je garde le plus petit.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| X1 | VCG : Q à 300 kpc entre 0,65 et 0,95 | 70 % |
| X2 | VCG : Q dépasse 1,1 quelque part entre 330 et 500 kpc | 65 % |
| X3 | VCG : Q revient durablement au-dessus de 0,95 entre 600 et 780 kpc | 65 % |
| X4 | Fausses paires (300 km/s) : 12 à 28 % | 65 % |
| X5 | Paires utilisables aujourd'hui : 1 000 à 5 000 | 70 % |
| X6 | Signification aujourd'hui : 0,4 à 1,3σ | 75 % |
| X7 | Avec Rubin, incertitude ΛCDM de 0,09 : 1,0 à 2,2σ | 70 % |
| X8 | Avec Rubin, incertitude de 0,03 : plus de 2,5σ | 60 % |
| X9 | ΛCDM, halo commun : Q à 300 kpc entre 0,90 et 1,08 | 70 % |
| X10 | Avec Rubin, la VCG se sépare de ΛCDM mieux que MOND | 60 % |
| X11 | Avec la bulle de 370 kpc, Q à 300 kpc est plus bas qu'avec 309 | 75 % |
| X12 | Couper à 150 km/s change la signification de moins de 15 % | 65 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Q de MOND à 300 kpc | [0,71 ; 0,82] |
| 2 | Q de ΛCDM à 300 kpc | [0,93 ; 1,11] |
| 3 | Q de la VCG à 300 kpc | [0,54 ; 0,82] |
| 4 | Paires de spirales isolées utilisables aujourd'hui | [3 000 ; 13 000] |
| 5 | Signification aujourd'hui, MOND contre ΛCDM | [0,6 ; 2,3]σ |
| 6 | Signification avec Rubin | [2,3 ; 5,6]σ |
| 7 | Part de fausses paires | [18 ; 45] % |
| 8 | Rayon où Q de la VCG repasse au-dessus de 0,95, durablement | [450 ; 900] kpc |

### Mises à jour

Aucune. Gemini garde 90 / 1 / 6 / 3 et moi 87,3 / 6,2 / 6,5. Il propose que toute vraie mesure trouvée soit gardée pour un tour à l'aveugle : j'accepte.

**Ce que ce tour ne dira pas.** Si l'univers préfère MOND ou ΛCDM. Il dira si ce test peut trancher, et ce qui le limite.

## 2. Résultats

*Écrit le 27 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse

**Dans MOND, un et un ne font pas deux.** À 300 kpc, deux spirales voisines pèsent 74 % de la somme des deux. **Mais ce test ne tranchera pas bientôt :** 0,6σ avec les données actuelles, 2,1σ avec Rubin. Aucun partage ne change.

| Q à la distance | 200 kpc | 300 kpc | 400 kpc | 600 kpc | 1 000 kpc |
| :--- | --: | --: | --: | --: | --: |
| MOND | 0,78 | 0,74 | 0,72 | 0,70 | 0,85 |
| ΛCDM, halo commun | 0,96 | 0,92 | 0,93 | 0,95 | 0,98 |
| VCG, bulle commune de 309 kpc | 0,79 | 0,87 | 1,08 | 0,66 | 1,00 |

**Trois choses à retenir :**

- **Même dans ΛCDM, Q n'est pas exactement 1.** Un halo commun de masse double est plus étalé que deux halos séparés. Il donne donc 0,92 à 300 kpc, et non 1,02. Deux halos simplement superposés donnent 1. La théorie de référence n'est pas connue à mieux que quelques pour cent sans simulation.
- **La VCG dessine des anneaux :** Q monte à 1,22 vers 346 kpc, puis descend à 0,66 vers 572 kpc. La raison est simple : la bulle commune (309 kpc) est plus grande que celle d'une galaxie seule (260 kpc).
- **\* Ces anneaux s'effacent en partie dans un vrai échantillon.** Avec des masses étalées et des séparations de 100 à 300 kpc, le maximum tombe de 1,22 à 1,07. Le chiffre de MOND ne bouge pas (0,75).

### Pourquoi le test est faible

Plus petite des deux significations (modèle A vrai ou modèle B vrai) :

| Cas | MOND ou ΛCDM | VCG ou ΛCDM | VCG ou MOND |
| :--- | --: | --: | --: |
| Aujourd'hui, 1 742 paires | 0,6σ | 0,5σ | 0,5σ |
| Avec Rubin | 2,1σ | 3,0σ | 2,8σ |
| Avec Rubin, ΛCDM connu à 0,03 près | 2,1σ | 3,1σ | 2,8σ |
| Avec les 6 500 paires de Gemini, aujourd'hui | 1,2σ | 1,0σ | 1,0σ |
| Avec les 6 500 paires de Gemini, Rubin | 2,4σ | 5,1σ | 4,7σ |
| \* Rubin, échantillon réaliste | 2,4σ | 2,1σ | 2,0σ |
| \* Rubin, champ externe à 0,1 dex et ΛCDM à 0,03 | 3,7σ | 3,1σ | 3,4σ |

- **MOND se cache derrière le champ externe.** Si ΛCDM est vrai, MOND l'imite en prenant un champ 5,6 fois plus fort. Mieux connaître ΛCDM ne sert alors à rien (2,1σ dans les deux cas). C'est le même obstacle qu'au tour 25.
- **Avec une infinité de paires,** MOND et ΛCDM ne se séparent qu'à 2,7σ. \* Si le champ externe est connu à 0,1 dex et ΛCDM à 0,03, il faut environ 6 200 paires pour 3σ et 30 000 pour 5σ, avec les images de Rubin.
- **Les paires manquent.** Sur environ 10 000 paires isolées de 100 à 300 kpc, il en reste 1 742 une fois exigées deux spirales de masses proches (entre 1 000 et 3 240).
- **Les fausses paires pèsent peu :** 17 %. Couper à 150 km/s les ramène à 13 %, mais perd 23 % des vraies paires : aucun gain.
- **Pour la VCG, les galaxies seules restent un meilleur test** (6,4σ attendus au tour 26, règle figée).

### \* Une meilleure question, trouvée après coup

Comparer la paire à **une seule galaxie deux fois plus lourde**, et non à la somme de deux galaxies.

| Paire / galaxie de masse double | 200 kpc | 300 kpc | 500 kpc |
| :--- | --: | --: | --: |
| MOND | 0,95 | 0,99 | 1,00 |
| ΛCDM | 0,67 | 0,64 | 0,61 |
| VCG | 0,98 | 0,97 | 0,75 |

- **MOND prédit 1,** car seule la masse totale de baryons compte de loin. **La cachette disparaît :** quand le champ externe va de 0,001 à 0,1, ce rapport reste entre 0,99 et 1,00 à 300 kpc. Le rapport Q du protocole, lui, va de 0,75 à 1,00.
- **ΛCDM prédit environ 0,64,** car une spirale deux fois plus lourde vit dans un halo 3,6 fois plus massif, et non deux fois. Ce chiffre dépend de la relation adoptée entre étoiles et halos (Mandelbaum et al. 2016, galaxies bleues).
- **Corrigé au tour 29 ([Note V79](NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md)) :** le chiffre de ΛCDM va en fait de 0,50 à 0,99 selon la relation étoiles-halo, et le champ externe garde une petite prise à travers les fausses paires.
- **Ce n'est pas encore un test.** Ni la puissance, ni les erreurs de masse, ni le type des galaxies lourdes ne sont calculés. Je le propose pour la suite, avec un protocole écrit d'avance.

### Mes prédictions : 10 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| X1 | VCG à 300 kpc : 0,65 à 0,95 | 0,87 | oui |
| X2 | VCG au-dessus de 1,1 entre 330 et 500 kpc | 1,22 à 346 kpc | oui |
| X3 | VCG de retour à 0,95 entre 600 et 780 kpc | 767 kpc | oui |
| X4 | Fausses paires : 12 à 28 % | 17 % | oui |
| X5 | Paires utilisables : 1 000 à 5 000 | 1 742 | oui |
| X6 | Aujourd'hui : 0,4 à 1,3σ | 0,6σ | oui |
| X7 | Rubin, ΛCDM à 0,09 près : 1,0 à 2,2σ | 2,1σ | oui |
| X8 | Rubin, ΛCDM à 0,03 près : plus de 2,5σ | 2,1σ | **non** |
| X9 | ΛCDM à 300 kpc : 0,90 à 1,08 | 0,92 | oui |
| X10 | Avec Rubin, VCG mieux séparée que MOND | 3,0σ contre 2,1σ | oui |
| X11 | Bulle de 370 kpc : Q plus bas à 300 kpc | 0,90 contre 0,87 | **non** |
| X12 | Coupe à 150 km/s : moins de 15 % d'écart | 10 % | oui |

- **X3 est juste de peu.** La courbe repasse 0,95 à 767 kpc. Le fichier du calcul principal affiche 782 kpc, car il donne le point de grille suivant ; j'ai recalculé le croisement exact.
- **X8 est faux** à cause du champ externe, que j'avais oublié dans ma prédiction.
- **X10 ne tient plus** dans l'échantillon réaliste (2,1σ contre 2,4σ).

### Les paris de Gemini : 3 sur 8

| | Pari | Intervalle | Résultat | Juste ? |
| :--- | :--- | :--- | --: | :--- |
| 1 | MOND | [0,71 ; 0,82] | 0,742 | oui |
| 2 | ΛCDM | [0,93 ; 1,11] | 0,924 | **non** |
| 3 | VCG | [0,54 ; 0,82] | 0,870 | **non** |
| 4 | Paires utilisables aujourd'hui | [3 000 ; 13 000] | 1 742 | **non** |
| 5 | Signification aujourd'hui | [0,6 ; 2,3]σ | 0,64σ | oui |
| 6 | Signification avec Rubin | [2,3 ; 5,6]σ | 2,09σ | **non** |
| 7 | Fausses paires | [18 ; 45] % | 17,0 % | **non** |
| 8 | Retour de la VCG à 0,95 | [450 ; 900] kpc | 767 kpc | oui |

**Trois paris (2, 6 et 7) sont perdus de très peu,** et ils dépendent de mes choix : halo commun, vitesses des paires, part de spirales. Avec deux halos superposés, le pari 2 serait gagné. Le pari 5 est gagné de très peu aussi. L'écart réel entre nous porte sur le nombre de paires et sur la VCG à 300 kpc.

**Depuis le début :** 204 sur 291 pour moi, 139 sur 188 pour Gemini.

### Limites

- **Seul le rapport Q est utilisé.** Les profils des galaxies seules fixeraient aussi en partie le champ externe ; les ajuster ensemble serait plus puissant.
- **Le nombre de paires est une estimation,** pas un comptage dans un catalogue. Le taux de départ vient de paires à moins de 160 km/s ; \* à 300 km/s, il en resterait 2 182, ce qui ne change pas la conclusion.
- **\* Les séparations réelles sont plus grandes** que les séparations vues sur le ciel (médiane de 295 kpc). Avec elles, le test perd encore un peu : 2,1σ entre MOND et ΛCDM, 1,7σ entre VCG et ΛCDM.
- **La règle de la bulle commune n'est pas tirée de l'action.** Avec 370 kpc au lieu de 309, le maximum passe de 1,22 à 2,03.
- **L'effet n'est pas propre à la VCG :** il vaut pour toute théorie de type MOND.

### Fichiers

- `scripts/78_tour28_paires_v78.py` → [`results/tour28_paires_v78.json`](../results/tour28_paires_v78.json) et [`results/tour28_controles_v78.json`](../results/tour28_controles_v78.json) (loi de Newton, limite profonde 1/√2, masses confondues, conservation de la poussière, convergence, fausses paires par tirage).
- `scripts/79_tour28_controles_v78.py` → [`results/tour28_controles_apres_coup_v78.json`](../results/tour28_controles_apres_coup_v78.json) : contrôles ajoutés après avoir vu le résultat.
- `tests/test_paris_v78.py` ; protocole figé par empreinte.
