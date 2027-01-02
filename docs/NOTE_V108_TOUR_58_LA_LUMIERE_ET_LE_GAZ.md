# Note V108 — Tour 58 : la lumière et le gaz sentent-ils la même gravité ?

[← V107](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V109 →](NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md)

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

*Écrit le 2 janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Pas de verdict.** Avec les données publiées, mon test n'aurait vu la réponse que dans 42 % des cas. Il en fallait 50 : la règle écrite d'avance m'arrête là.
- **À titre indicatif, les données penchent contre des phonons à pleine force.** La force en plus sentie par le gaz vaut λ = 0,06, entre −1,00 et 0,77 à 95 %. À 1, ce serait le superfluide.
- **Ce penchant est fragile.** Il vient pour moitié d'une seule galaxie, J1331, dont l'angle de la fente n'est pas publié.
- **On sait ce qui trancherait :** dix spirales de ce type, mesurées à 5 %, donneraient la réponse presque à coup sûr \*.
- **Les parts ne changent pas.**

![La lumière et le gaz : les données penchent, sans trancher](img/tour58_lumiere_gaz_fr.png)

### Pourquoi le test manque de force

J'attendais 71 à 96 % de chances de voir la réponse. J'avais supposé des mesures à 5 % partout. La réalité est plus maigre : 19 vitesses et 5 rayons d'Einstein en tout.

| Galaxie | Vitesses utilisables | Erreur sur les vitesses | Erreur sur la masse de la loupe |
| :--- | --: | --: | --: |
| J2141−0001 | 6 | 5 % | **22 %** |
| J0915+4211 | 3 | 5 à 10 % | 5 % |
| J0955+0101 | **2** | 10 à 16 % | 13 % |
| J1251−0208 | 4 | 5 à 12 % | 5 % |
| J1331+3638 | 4 | 5 à 9 % | 7 % |

| Chances de voir la réponse | Si λ = 0 | Si λ = 1 |
| :--- | --: | --: |
| Prévu avant la lecture | 71 % | 96 % |
| **Avec les vrais rayons et les vraies erreurs** | **42 %** | **42 %** |
| Le même calcul, par le second agent | 43 % | 32 % |
| Projection de chaque galaxie inconnue à 10 % \* | 8 % | 25 % |
| Dix spirales mesurées à 5 %, angle de la fente connu \* | 98 % | 100 % |

Dans aucun de ces univers inventés le test ne se trompe de sens plus de 2 fois sur 100.

### L'ajustement, à titre indicatif

Le protocole disait de m'arrêter. J'ai quand même ajusté les vraies vitesses, pour savoir de quel côté elles penchent. **Ces chiffres ne valent pas un verdict.**

| | D (il fallait 9) | λ |
| :--- | --: | --: |
| **Les cinq galaxies** | **+11,2** | **0,06** (−1,00 à 0,77) |
| Le second agent, avec un autre programme (avant les corrections ci-dessous) | +12,4, contre 12,0 pour moi | 0,00 (−0,91 à 0,71) |
| Sans la lumière | +0,2 | libre |
| a₀ = 0,87 | +17,2 | 0,05 |
| Erreurs de 8 % | +7,1 | −0,02 |
| Étoiles à ± 0,25 dex | +11,0 | −0,01 |
| Masse du halo liée à celle des étoiles | +34,2 | −0,07 |
| **Sans J1331** | **+5,8** | 0,05 |
| Avec J0841, écartée d'avance | +40,7 | 0,05 |
| Projection libre à 5 %, puis 10 % \* | +6,8, puis +4,2 | à 10 % : −1,48 à 1,11 |
| Disques plus légers permis, jusqu'à un quart d'une masse de Chabrier \* | +8,8 | 0,06 |

**Ce que ce tableau dit :**
- **Le signal vient de la lumière.** Sans elle, le gaz seul ne dit rien.
- **Aucun contrôle ne change de signe,** mais plusieurs passent sous 9. Si la projection est inconnue à 10 %, des phonons à pleine force redeviennent permis.
- **Les étoiles comptent.** Avec des phonons, la masse des disques bute sur la limite basse que j'avais fixée. C'est le Chercheur qui l'a signalé.

### Ce que la lumière verrait

Avec des phonons à pleine force, la lumière ne sentirait que 81 à 85 % de la gravité du gaz au rayon d'Einstein, et 43 à 74 % aux rayons où la rotation est mesurée. **L'écart se voit donc surtout loin du centre, là où la loupe ne mesure rien.** Gemini avait prévenu de ce point.

### Cas connus

| | Moi | Attendu |
| :--- | --: | --: |
| Masse dans le rayon d'Einstein, six loupes | égale à 0,3 à 3,2 % près | masses publiées |
| Étoiles de J0915, J0955, J1251, J1331 (log) | 10,95 ; 11,05 ; 11,35 ; 11,38 | 10,94 ; 11,14 ; 11,35 ; 11,37 |
| **Étoiles de J2141 (log)** | **11,15** | **10,99, à 0,1 près : manqué** |

Le cas que j'avais choisi d'avance est manqué. Une étude plus précise de la même galaxie donne 11,12 (arXiv:1201.1692), mais je ne change pas de référence après coup. C'est une deuxième raison de ne pas conclure.

### Écarts au protocole

1. **L'effet de projection.** Je devais le calculer moi-même. Pour les quatre galaxies lues sur la figure, l'angle de la fente n'est publié nulle part. J'ai pris l'effet total tracé par les auteurs, et je l'ai décidé avant tout ajustement. Les auteurs ont réglé cet angle en supposant la même gravité pour tous. Le second agent a vérifié que cela ne fabrique pas de faux rejet, et que seule J1331 en dépend vraiment.
2. **Deux valeurs corrigées après relecture.** L'aplatissement de J0915 était faux (0,46, pas 0,74) et j'oubliais l'inclinaison de J2141 (2 %). D passe de 12,0 à 11,2.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| A1 | Verdict « phonons rejetés » | 50 % | ✗ (pas de verdict) |
| A2 | λ = 1 est hors de l'intervalle à 95 % | 60 % | oui, non comptée |
| A3 | λ = 0 est dans l'intervalle à 95 % | 85 % | oui, non comptée |
| A4 | La masse d'étoiles de J2141 est retrouvée à 0,1 dex | 75 % | non, non comptée |
| A5 | Le χ² est acceptable | 80 % | oui, non comptée |
| A6 | Le verdict ne change pas avec a₀ = 0,87 | 85 % | oui, non comptée |
| A7 | Sans la lumière, D reste entre −4 et 4 | 70 % | oui, non comptée |

**0 sur 1.** Les prédictions A2 à A7 viennent d'un ajustement que le protocole me disait de ne pas faire. Je les affiche sans les compter, à la demande du second agent.

**Pari de Gemini (H1), non compté non plus.** Au rayon d'Einstein, la lumière voit 99 % de la gravité du gaz à la meilleure valeur de λ. Mais elle en verrait encore 83 % avec les phonons : mon critère de 80 % ne séparait rien. C'est mon erreur, pas la sienne.

### Les parts

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 92,0 % | 92,0 % | 91,0 % |
| Hybride, dont la VCG | 2,0 % | 2,0 % | 0,8 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,2 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Réserves, toujours à citer

- cinq galaxies, 19 vitesses, dont 13 relevées sur une figure (à 3 km/s près) ;
- gaz froid non compté, halo en boule, disque mince ;
- un halo ordinaire, MOND et la loi de la VCG passent tous ce test si la lumière y sent la même gravité que le gaz. **Ce n'est donc pas un soutien à la VCG ;**
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante.

### Ce que ce tour change

1. **La question reste ouverte, mais on sait comment la fermer :** des cartes complètes de vitesse pour une dizaine de spirales qui font loupe, au lieu d'une seule fente.
2. **La meilleure zone n'est pas le centre.** Il faut une rotation mesurée loin et une loupe précise.
3. **Suite :** chercher si de telles cartes existent déjà pour ces galaxies.
