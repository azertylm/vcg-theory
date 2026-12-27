# Note V78 — Tour 28 : un et un font-ils deux ? (idée de Valentin)

[← V77](NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
