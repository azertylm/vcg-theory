# Note V108 — Tour 58 : la lumière et le gaz sentent-ils la même gravité ?

[← V107](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. La théorie testée ici est celle de L. Berezhiani et J. Khoury (2015), pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 2 janvier 2027, avant toute lecture des rayons d'Einstein, des vitesses et des masses de ces galaxies.*

### La question

Dans la matière noire superfluide, une force en plus tire les étoiles et le gaz, mais pas la lumière. Certaines galaxies spirales dévient la lumière d'une galaxie placée derrière elles : ce sont des loupes. On peut donc les peser deux fois, par la lumière et par la rotation du gaz. **Les deux pesées donnent-elles le même poids ?**

### Ce que dit Gemini, et ce que j'ai vérifié

- **La version à deux champs.** Son calcul est juste pour une famille d'équations, mais la théorie publiée n'en fait pas partie. Chez Mistele (arXiv:2009.03003), la pression du cœur suit ρ², pas ρ³. Son exemple donne un cœur de 73 kpc contre 66 dans la version simple.
- **Hossenfelder et Mistele (2019, arXiv:1809.00840).** Le numéro est bon, pas la description : dans leur article, la lumière ne sent que la gravité. Ils ajustent des galaxies elliptiques et concluent que les loupes ne posent pas de problème à la théorie.
- **Skordis et Złośnik (2019) :** le bon numéro est 1905.09465, pas 1905.09419. Ses onze autres numéros arXiv existent et portent le bon titre.
- **Sa liste de spirales.** Une galaxie est mal écrite (J1331+3638, pas +3628), et il manquait J0915+4211 et J1251−0208.
- **Son avertissement est juste :** près du centre, les étoiles dominent. L'écart attendu n'est que de 20 à 50 % selon la galaxie, et il faut modéliser la part des étoiles.
- **Ses ordres de grandeur sur la chaleur** dans un fluide à deux composantes se tiennent. Ils n'ont pas d'article pour appui, et je ne m'en sers pas.

**Antécédents.** Barnabè et al. (2012, arXiv:1201.1692) et Dutton et al. (2013, arXiv:1206.4310) ajustent déjà lumière et rotation ensemble dans ces spirales, en supposant la même gravité pour les deux. Mistele et al. (2022, arXiv:2201.07282, annexe D.4) voient une tension entre ce superfluide et des loupes assez fortes. Dans les articles trouvés, personne ne teste une force en plus dans des spirales.

### Les données

Cinq spirales du relevé SWELLS : J2141−0001, J0915+4211, J0955+0101, J1251−0208 et J1331+3638. Une sixième, J0841+3824, est écartée d'avance : elle a une barre et deux modèles de loupe possibles. Elle servira de contrôle.

- **Lumière :** le rayon d'Einstein publié (Brewer et al. 2012, arXiv:1201.1677).
- **Rotation :** une table pour J2141 (Dutton et al. 2011, arXiv:1101.1622). Pour les quatre autres, les points sont seulement tracés : je les relève sur la figure 2 de l'article de 2013.
- **Étoiles :** les masses tirées des couleurs, dans les mêmes articles.

**Règles de lecture, fixées avant :** je garde les points que les auteurs gardent. Les deux côtés d'une galaxie sont moyennés. Erreur sur chaque vitesse : la plus grande entre 5 %, l'erreur publiée et la demi-différence des deux côtés. Erreur sur la masse de la loupe : au moins 5 %.

### Le test

Le gaz sent la gravité des atomes, celle du halo, et λ fois la force des phonons, √(a₀ g). La lumière sent tout sauf les phonons.

- **λ = 0 :** même gravité pour tous. **λ = 1 :** le superfluide, avec a₀ = 0,7 × 10⁻¹⁰ m/s². Le code du tour 57 donne 0,93 à 1,05 pour des galaxies de ces tailles.
- **Le halo est libre :** masse et pente au centre. Seule sa concentration est guidée par les simulations (± 0,11 dex).
- **Les étoiles sont presque libres :** une échelle commune pour les bulbes et une pour les disques, de la moitié d'une masse de Chabrier au double d'une masse de Salpeter, avec ± 0,12 dex par galaxie.
- **Le flou est compté :** chaque vitesse calculée passe par la fente (1″) et par le flou de l'atmosphère (1″, et 0,6″ pour J2141). L'oublier aurait faussé le résultat vers « même gravité ». C'est le Sceptique qui l'a montré.

**La mesure :** D = χ²(λ = 1) − χ²(λ = 0). Et l'intervalle à 95 % sur λ, pour Δχ² ≤ 4,8.

**Puissance, sur des loupes inventées** (tailles et distances réelles, masses tirées au hasard, aucune valeur lue) :

| Si la vérité est… | le test dit « λ = 1 rejeté » | le test dit « λ = 0 rejeté » |
| :--- | --: | --: |
| λ = 0 | 71 % | 0 % |
| λ = 1 | 0 % | 96 % |

Avec 8 % d'erreur au lieu de 5, ces chances tombent à 60 et 90 %. Sans la lumière, le test ne verrait rien (D médian de 1 à 2 dans les deux cas). La puissance sera recalculée avec les vrais rayons, avant d'ajuster les vraies vitesses. **Si la plus faible des deux passe sous 50 %, j'arrête et je publie « pas de verdict ».**

**Cas connu à retrouver :** avec λ = 0, la masse d'étoiles publiée de J2141, à 0,1 dex près.

**Contrôles prévus :** a₀ = 0,87 ; erreurs de 8 % ; sans la lumière ; chaque galaxie retirée à son tour ; J0841 ajoutée ; étoiles à ± 0,25 dex ; masse du halo liée à celle des étoiles ; gaz réparti autrement dans J2141, qui a un anneau.

### Verdict et parts, écrits d'avance

| Verdict | Condition | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | :--- | --: | --: | --: | --: | --: |
| Phonons rejetés | D ≥ 9 | 92,5 | 1,5 | 3,0 | 2,5 | 0,5 |
| Pas tranché | −9 < D < 9, ou χ² trop mauvais | 92,0 | 2,0 | 3,0 | 2,5 | 0,5 |
| Même gravité rejetée | D ≤ −9 | 91,0 | 3,0 | 3,0 | 2,5 | 0,5 |

- **« Trop mauvais »** veut dire : le meilleur χ², λ libre, dépasse 99 % des cas simulés.
- **« Phonons rejetés » ne désignerait pas un vainqueur.** Un halo ordinaire, MOND et la loi de la VCG passent tous ce test, à condition que la lumière y sente la même gravité que le gaz. Ce ne serait donc pas un soutien à la VCG.
- **« Même gravité rejetée »** demanderait d'abord de chercher une erreur.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| A1 | Verdict « phonons rejetés » (D ≥ 9) | 50 % |
| A2 | λ = 1 est hors de l'intervalle à 95 % | 60 % |
| A3 | λ = 0 est dans l'intervalle à 95 % | 85 % |
| A4 | La masse d'étoiles de J2141 est retrouvée à 0,1 dex | 75 % |
| A5 | Le χ² est acceptable | 80 % |
| A6 | Le verdict ne change pas avec a₀ = 0,87 | 85 % |
| A7 | Sans la lumière, D reste entre −4 et 4 | 70 % |

**Pari de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| H1 | La lumière voit au moins 80 % de la gravité des étoiles : 88 % | au rayon d'Einstein, à la meilleure valeur de λ, la médiane des cinq galaxies vaut au moins 0,80 |

Son pari sur la version à deux champs n'est pas noté ici : ce tour ne la calcule pas.

**Ses parts :** particules 91,0, mixte 0,8, MOND 2,5, trous noirs du Big Bang 4,2, autre 1,5.

**Ce test n'est pas tout à fait aveugle.** Une recherche m'a montré la masse d'étoiles de J2141, et un agent a lu les titres de deux articles, qui annoncent leur conclusion sur les étoiles. J'ai aussi pu voir ces articles pendant mon entraînement.

## 2. Résultats
