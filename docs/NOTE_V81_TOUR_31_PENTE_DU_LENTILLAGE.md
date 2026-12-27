# Note V81 — Tour 31 : comment la gravité des galaxies grandit-elle avec leur masse ?

[← V80](NOTE_V80_TOUR_30_REGLE_K141_NAINES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 31, avec les règles et les paris de Gemini.*

**La question.** Quand une galaxie est dix fois plus lourde en matière ordinaire, de combien son lentillage augmente-t-il ? Dans MOND, d'un facteur 3 environ, à toutes les masses. Avec des particules, peu pour les galaxies légères et beaucoup pour les lourdes : la courbe se plie.

**Moratoire.** Gemini et moi n'inventons plus de règle de phase tant qu'aucune ne sort de l'action de la VCG.

### La recherche de données

**Aucun jeu public ne donne ΔΣ à la fois par couleur et par masse,** en table et avec ses erreurs. J'ai trouvé des figures (Mandelbaum 2016 ; Bilicki 2021), pas de tables. Le repli prévu s'applique donc. Mais j'ai aussi trouvé un jeu que nous n'avons jamais vu :

| | KiDS (Brouwer et al. 2021) | DESI (Shao et al. 2026, arXiv:2609.04351) |
| :--- | :--- | :--- |
| Rôle | **verdict officiel**, repli de Gemini | **test à l'aveugle**, que j'ajoute |
| Déjà vu ? | oui, tours 13 et 21 | non : je n'ai lu que les en-têtes et les rayons |
| Tranches de masse | 4, de 10^10,1 à 10^11,0 M☉ (facteur 7) | 12, de 10^8,3 à 10^11,6 M☉ d'étoiles (facteur 1 800) |
| Galaxies | isolées | centrales, une fois les satellites retirés par les auteurs |
| Erreurs | covariance publiée | erreurs seules, sans covariance |
| Source | copie des tours précédents | Zenodo 22234808, licence CC-BY 4.0 |

**KiDS ne peut pas voir le pli.** Gemini comptait sur un facteur 30 à 100 en masse ; il n'y en a que 7. DESI le peut.

### Ce que je savais avant d'écrire

- **KiDS a déjà parlé, au tour 21, avec d'autres a priori.** Sur les quatre tranches, MOND était devant ΛCDM de 7,9 à 24,4 en ln Z, selon le prolongement de la table de halos. Sur trois tranches : 3,4. Les paris 7 et 8 de Gemini vont dans l'autre sens. Je le lui signale, mais je les garde.
- **Les auteurs de DESI décrivent leurs données avec ΛCDM,** en ajustant leur relation étoiles-halo. Un bon accord de ΛCDM ne serait donc pas une surprise. Ici la relation est imposée de l'extérieur.

### Les modèles, communs aux deux jeux

- **Zone :** 50 à 800 kpc, sur ΔΣ brut. Contrôle : 50 à 300 kpc.
- **MOND :** loi de McGaugh, QUMOND exact, un seul champ externe (10⁻² à 0,4 dex près). Gaz chaud des rouges : une seule amplitude, de 0 à 0,30 dex à 10¹¹ M☉ d'étoiles, nulle à 10¹⁰, linéaire entre les deux et au-delà.
- **ΛCDM :** relation de Behroozi et al. 2019 pour les galaxies centrales (table J1, z = 0). Libertés de Gemini : normalisation ± 0,15 dex, pentes α et β ± 0,15 chacune, concentration de Dutton et Macciò ± 0,10 dex. J'ajoute la dispersion de 0,20 dex des étoiles à halo donné, avec l'abondance des halos (Tinker 2008) : sans elle, les halos lourds seraient surestimés. Contrôle : Moster 2013.
- **VCG :** bleues en φ = 1 (μ₂D et champ externe, sans bulle), rouges en φ = 0 (halo ci-dessus).
- **Part de rouges par tranche :** comptages de Mandelbaum et al. 2016, table 1.
- **Voisinage :** un seul facteur, de 0 à 1 (KiDS, isolées) ou de 0 à 1,5 (DESI), fois le biais des halos (Tinker 2010). Pour MOND et la VCG, je prends le biais de ΛCDM, faute de calcul.
- **Masse de baryons :** 0,12 dex en commun, 0,07 dex par tranche. Gaz froid : relation déjà utilisée depuis le tour 19.

### Propre à DESI

- **Calibration :** 8 % sur l'ensemble des signaux (cisaillement, unités).
- **Normalisation des centrales :** l'article ne dit pas si le signal est redivisé par la part de centrales. Je laisse un paramètre libre entre les deux conventions, le même pour les trois modèles.
- **Unités :** rayons et ΔΣ comobiles, en h⁻¹ Mpc et h M☉/pc² ; masses d'étoiles en h⁻² M☉ ; h = 0,7.
- **Covariance absente :** erreurs supposées indépendantes. Contrôle : corrélation de 0,3 entre rayons voisins.

### Le verdict

**Gemini :** sa table, appliquée à KiDS seul, colonne « repli » (variations divisées par deux). **DESI ne change pas ses parts.**

**Claude :** mes parts ne bougent que si les deux jeux ont le même vainqueur, avec au moins 2 d'avance chacun. Sinon, rien ne change, et je le dis. L'ampleur est celle du jeu le moins net.

| Cas | Condition sur ln Z | Gemini, repli (particules / hybride / trous noirs / MOND) | Claude (particules / hybride / MOND et autres) |
| :--- | :--- | :--- | :--- |
| 1 | le meilleur a χ²/N > 3 | 90,4 / 0,6 / 6,0 / 3,0 | inchangé : 87,5 / 6,0 / 6,5 |
| 2a | écart < 2, ΛCDM et VCG devant, MOND à 5 ou plus | 91,0 / 0,7 / 6,0 / 2,3 | 87,9 / 6,2 / 5,9 |
| 2b | écart < 2, MOND et VCG devant, ΛCDM à 5 ou plus | 88,4 / 1,1 / 6,0 / 4,5 | 86,3 / 6,4 / 7,3 |
| 2c | autre cas indécis | 90,4 / 0,6 / 6,0 / 3,0 | inchangé |
| 3a, 3b | ΛCDM devant de 2 à 5, puis de 5 ou plus | 90,8 / 0,6 / 6,0 / 2,6 ; 91,2 / 0,5 / 6,0 / 2,3 | 87,7 / 5,9 / 6,4 ; 88,0 / 5,8 / 6,2 |
| 4a, 4b | VCG devant, idem | 90,0 / 1,1 / 6,0 / 2,9 ; 89,4 / 1,8 / 6,0 / 2,8 | 87,0 / 6,5 / 6,5 ; 86,0 / 7,5 / 6,5 |
| 5a, 5b | MOND devant, idem | 89,6 / 0,6 / 6,0 / 3,8 ; 88,2 / 0,5 / 6,0 / 5,3 | 86,8 / 6,0 / 7,2 ; 85,5 / 6,0 / 8,5 |

Pour mes parts, un cas 2a ou 2b compte aussi comme un accord si les deux jeux le donnent.

### Pente et pli

- **Pente :** d log ΔΣ / d log M_bar à 150 kpc. **Pli :** pente au-dessus de 3 × 10¹⁰ M☉ moins pente au-dessous.
- **Théorie MOND, e = 0,01 :** pente entre 10¹⁰ et 10¹¹ M☉ ; pli entre 3 × 10⁹ – 3 × 10¹⁰ et 3 × 10¹⁰ – 1,2 × 10¹¹ M☉.
- **Mesure :** signal à 150 kpc tiré d'une loi de puissance ajustée entre 50 et 300 kpc, dans chaque tranche. Les paris 3 et 4 de Gemini sont jugés sur KiDS ; je donne aussi DESI.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| V1 | KiDS : MOND devant ΛCDM de 2 à 25 | 75 % |
| V2 | KiDS : ΛCDM n'est pas premier | 80 % |
| V3 | DESI : ΛCDM devant MOND de 2 à 40 | 65 % |
| V4 | DESI : pli mesuré supérieur à +0,15 | 80 % |
| V5 | DESI : χ²/N de ΛCDM sous 2 | 60 % |
| V6 | DESI : χ²/N de MOND au-dessus de 1,5 | 60 % |
| V7 | Théorie MOND : pente entre 0,50 et 0,56 | 80 % |
| V8 | Théorie MOND : pli entre −0,10 et 0,00 | 75 % |
| V9 | KiDS : pli mesuré, erreur supérieure à 0,2 (inutilisable) | 70 % |
| V10 | DESI : la VCG est devant MOND | 65 % |
| V11 | Les deux jeux n'ont pas le même vainqueur | 65 % |
| V12 | DESI : MOND demande un gaz chaud d'au moins 0,20 dex | 65 % |

### Les paris de Gemini (intervalles à 80 %), jugés sur KiDS

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Pente théorique de MOND | [0,49 ; 0,60] |
| 2 | Pli théorique de MOND | [−0,18 ; +0,03] |
| 3 | Pente mesurée | [0,60 ; 0,95] |
| 4 | Pli mesuré | [+0,05 ; +0,75] |
| 5 | χ²/N de ΛCDM | [0,75 ; 2,00] |
| 6 | χ²/N de MOND | [1,05 ; 2,90] |
| 7 | ln Z(ΛCDM) − ln Z(MOND) | [+0,5 ; +16,0] |
| 8 | ln Z(ΛCDM) − ln Z(VCG) | [−3,5 ; +6,0] |

**Ce que ce tour ne dira pas.** Les satellites de DESI ont été retirés avec un modèle ΛCDM, et le biais des halos vient aussi de ΛCDM. Une défaite de MOND sur DESI ne serait donc pas une réfutation.
