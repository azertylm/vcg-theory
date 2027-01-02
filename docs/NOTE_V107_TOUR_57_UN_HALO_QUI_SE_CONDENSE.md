# Note V107 — Tour 57 : un halo qui se condense, à énergie conservée

[← V106](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V108 →](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md)

*Travail de Claude (IA), exploratoire et non relu. La théorie testée ici est celle de L. Berezhiani et J. Khoury (2015), pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 57.*

### La question

Au tour 56, j'ai comparé un halo avant et après. Le cœur superfluide demandait environ 24 % d'énergie en plus. Mais ce n'était pas une simulation. **Si un halo se condense sans jamais gagner ni perdre d'énergie, quel cœur forme-t-il en 10 milliards d'années ?**

### Ce que dit Gemini, et ce que j'ai vérifié à la main

**1. Mon bilan du tour 56 avait un oubli.** J'avais négligé l'énergie des phonons, estimée à 5 %. Gemini montre qu'il faut compter deux termes : l'énergie du champ, positive, et l'attraction entre les phonons et les atomes, négative et plus grande. Loin dans le régime de MOND, la somme vaut −(2/3) M_b V² ln(R/r_b). J'ai refait ce calcul : il est juste. Ce terme réduit le déficit. Il faut donc refaire le bilan (volet A).

**2. Le cœur isolé.** Un halo de 10¹² M☉ entièrement condensé serait 2,3 fois plus lié que le halo ordinaire. Ses nombres sont justes (rayon de 80,5 kpc, énergie de −1,46 G M²/R). À énergie fixée, et si tout le halo avait le temps de s'équilibrer, 62 % de la masse se condenserait dans un cœur de 73 kpc. Donc l'énergie n'interdit pas le superfluide. Elle interdit seulement le petit cœur du tour 56. **Ma phrase « le halo ne se condense pas tout seul » était trop forte.**

**3. Ses équations pour la simulation.** Elles sont bonnes, avec deux corrections :
- sa conduction de la chaleur en milieu dense est 5 fois trop faible : il a écrit b/a au lieu de a × b (Balberg, Shapiro et Inagaki 2002, arXiv:astro-ph/0110561, équations 9 et 10) ;
- son gaz chaud suit la loi classique. Un gaz de bosons au seuil de condensation a une pression deux fois plus faible à la même température (facteur 0,513).

**4. Les supernovas.** Il me fallait 12 % de leur énergie. Une étude publiée mesure cette part dans les galaxies de SPARC : environ 1 % (médiane de 1,6 à 1,7 %, arXiv:2601.13868). Gemini disait 0,5 à 2 %. **La piste des explosions d'étoiles est donc trop faible d'un facteur 7 environ.**

**5. Un test publié que j'avais manqué.** Lisanti et al. (2023, arXiv:1911.12365) ont comparé le superfluide aux étoiles de la Voie lactée. La matière noire ordinaire est nettement préférée (ln B ≈ 32, au moins 12 dans leurs tests de robustesse) : la force des phonons tire trop fort vers le disque. Ce résultat vaut si le Soleil est dans le cœur superfluide. Hossenfelder et Mistele (2020, arXiv:2003.07324) trouvent, eux, que la courbe de rotation passe. Je ne refais pas ce test. Il pèse contre la théorie, quel que soit mon résultat.

**Antécédents.** Des simulations de matière noire condensée existent (Hartman, Winther et Mota 2022), avec une autre pression et sans ces collisions. Dans les articles lus à travers des résumés de page, je n'ai pas trouvé de simulation de cette théorie. Ses auteurs disent qu'elle reste à faire.

### Volet A. Le bilan du tour 56, refait

Mêmes états, mêmes 208 réglages, mêmes 175 galaxies. J'ajoute l'énergie exacte du champ et de l'attraction phonons-atomes. Même critère : l'énergie baisse dans au moins 90 % des galaxies.

### Volet B. La simulation

**Le halo.** En boule, avec les atomes fixes. Départ : halo ordinaire (NFW) en équilibre. Les particules se condensent là où elles ont eu le temps de se calmer, au rythme des tours 56 (effet de Bose compris), sans aller plus vite que la chute libre. L'énergie totale est conservée à chaque pas.

**Après la condensation,** il reste un peu de particules très chaudes. Leur sort est incertain, donc je calcule les deux cas extrêmes :
- **scénario « collé » :** elles restent sur place, et la chaleur s'échappe par conduction. Ce sont les équations de Gemini, corrigées ;
- **scénario « libre » :** elles circulent dans tout le halo, et le condensat prend sa forme d'équilibre, avec la force des phonons.

**Réglages.** m²/α : 0,18, 0,31, 0,5, 1 et 3 eV². a₀ : 0,7 et 0,9 × 10⁻¹⁰ m/s². S : les deux bords de la fenêtre du tour 56. Masse de la particule : 1,3, 3,2 et 8 eV. Soit 60 réglages, sur 25 galaxies (une sur sept, par ordre alphabétique). Ensuite, les 175 galaxies pour le meilleur réglage et pour celui des auteurs.

| Condition | Critère |
| :--- | :--- |
| S1. Le cœur est assez grand | la zone où plus de la moitié de la matière est condensée contient le dernier rayon mesuré, dans au moins 90 % des galaxies |
| S2. Les étoiles | gravité totale face à la loi MOND du dépôt : médiane à moins de 0,05 dex, demi-largeur d'au plus 0,06 dex |
| S3. La lumière | masse à moins de 0,15 dex de celle d'un halo ordinaire, à 50, 100 et 200 kpc, en médiane |

La limite de S2 passe de 0,10 à 0,06 dex, car un halo ordinaire (0,08 dex) passait au tour 56. Il doit maintenant échouer.

**Cas connus à passer avant tout :** une boîte fermée qui se condense (formule exacte) ; un cœur isolé (rayon et énergie de Gemini) ; un halo sans collision qui ne bouge pas ; l'effondrement des halos à collisions ordinaires (Balberg et al. 2002) ; l'énergie conservée à 1 %.

### Verdict et parts, écrits d'avance

| Verdict | Condition | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | :--- | --: | --: | --: | --: | --: |
| Ouverte | un même réglage passe S1 à S3 dans les deux scénarios | 91,5 | 2,5 | 3,0 | 2,5 | 0,5 |
| Partielle | un réglage passe dans un seul scénario | 92,0 | 2,0 | 3,0 | 2,5 | 0,5 |
| Fermée | aucun réglage ne passe | 92,5 | 1,5 | 3,0 | 2,5 | 0,5 |

« Fermée » voudrait dire : avec ce modèle en boule et mes critères. Ce ne serait pas une réfutation.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| A1 | Bilan refait : toujours aucun réglage sous zéro dans 90 % des galaxies | 85 % |
| A2 | Avec les étoiles dans le cœur (0,31 eV²), le coût médian tombe sous 18 % | 65 % |
| B1 | Scénario libre : S1 passe pour au moins un réglage | 60 % |
| B2 | Scénario libre : S1, S2 et S3 passent ensemble pour au moins un réglage | 30 % |
| B3 | Scénario collé : S1, S2 et S3 passent ensemble pour au moins un réglage | 20 % |
| B4 | Les valeurs des auteurs (0,18 eV²) échouent dans les deux scénarios | 80 % |
| B5 | Verdict « fermée » | 60 % |

**Paris de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| H1 | Un cœur de plus de 10 kpc se forme en 10 milliards d'années : 55 % | c'est le cas dans au moins la moitié des galaxies, dans les deux scénarios, à 0,31 eV² et au bord haut de la fenêtre |
| H2 | Ce cœur contient le dernier point mesuré dans la moitié des galaxies : 25 % | ce n'est pas le cas dans les deux scénarios à la fois, au même réglage |
| H3 | Le bilan du tour 56 change de signe : 15 % | la médiane reste positive à 0,31 eV² |
| H4 | Les phonons valent −8 à −17 % de l'énergie du halo | la médiane du calcul exact, à 0,31 eV², est entre −17,5 et −8 % |

**Ses parts :** inchangées, particules 90,5, mixte 1,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 2 janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Le cœur superfluide se forme, sans apport d'énergie de l'extérieur.** Dans ma simulation, il atteint en médiane 28 à 31 kpc en 10 milliards d'années, selon le scénario, avec environ un tiers de la matière noire condensé.
- **Je corrige donc le tour 56.** Il ne manquait pas 24 % d'énergie, mais 9 %. Et la simulation, qui n'impose aucune forme au cœur, n'a pas besoin de ce reste.
- **Est-il assez grand ? Presque.** Il contient le dernier rayon mesuré dans 94 % des galaxies si les particules chaudes circulent, et dans 88 % si elles restent sur place. Il en fallait 90 %.
- **Verdict : « partielle ».** Les parts ne changent pas.
- **Trois objections publiées restent entières :** les étoiles de la Voie lactée, le lentillage, et un condensat dont la quantité n'est peut-être conservée qu'un milliard d'années.

![Sans gagner ni perdre d'énergie, le cœur superfluide se forme](img/tour57_coeur_fr.png)

### Une erreur corrigée avant de conclure

**Mon premier résultat disait « ouverte ». Il était trop indulgent.** Je mesurais le cœur par son bord extérieur. Or, dans le scénario « collé », les petites galaxies gardent un centre non condensé de quelques kpc, et leurs étoiles sont dedans. J'y comptais quand même la force des phonons.

Un second agent (le Sceptique) et moi avons trouvé cette erreur chacun de notre côté, avant la publication. J'ai appliqué le texte du protocole à la lettre, et tout recalculé : 12 réglages passent dans le scénario libre, 2 dans le scénario collé (7 avant). L'ancien balayage est gardé dans `tour57_simulation_premier_critere_v107.json`. L'échange est dans [le débat du tour 57](claude/debats/TOUR_57.md).

### Cas connus

| | Moi | Attendu |
| :--- | --: | --: |
| Cœur isolé de 10¹² M☉ : rayon | 79,9 kpc | 80,5 kpc |
| Le même : énergie | −1,462 | −1,463 |
| Halo sans collision | inchangé à 0,3 % | inchangé |
| Effondrement ordinaire : durée, en temps de collision | 277 | 290 |
| Effondrement ordinaire : pente de la densité | −2,19 | −2,19 |
| NGC 3917 à 0,31 eV², par un autre chemin (le Sceptique, sans pas de temps) | 42 kpc | 40 à 45 kpc |

Au réglage retenu, l'énergie est conservée à mieux que 0,001 %, pour 1 % permis. Dans le tableau plus bas, l'erreur la plus forte est de 0,17 %. Dans le balayage, 6 calculs sur 120 dépassent le 1 % permis, jusqu'à 5,6 % (m²/α = 0,18, collisions les plus lentes, « libre ») ; aucun ne passe les critères. Deux défauts de calcul ont été corrigés avant le balayage : un départ impossible quand le cœur est minuscule, et des couches vides au centre.

### Volet A. Le bilan du tour 56, refait

| Réglage | Tour 56 | Avec les phonons | Galaxies qui n'ont rien à payer |
| :--- | --: | --: | --: |
| Valeurs des auteurs | 33 % | **15 %** | 5 % |
| Étoiles dans le cœur | 24 % | **9 %** | 20 % |

**Gemini avait raison : l'attraction entre les phonons et les atomes compte.** Elle vaut −13 % de l'énergie du halo en médiane, et le champ en rend 5 %. Mais aucun des 208 réglages ne passe : au mieux, 40 % des galaxies n'ont rien à payer, pour 90 % demandés.

### Volet B. La simulation

**Ce qui se passe.** Le centre se calme le premier et se condense. Le condensat pousse, s'étale et repousse la matière du centre. Dans les petits halos, l'énergie vient du mouvement des particules chaudes : elles en cèdent jusqu'à 40 % de celle du halo. Dans les 11 galaxies les plus massives sur 25, c'est l'inverse : elles en reçoivent, jusqu'à 16 % \*.

| Réglage (175 galaxies, particule de 1,3 eV) | Scénario | Cœur | S1 : dernier rayon dans le cœur | S2 : étoiles, face à MOND | S3 : lumière à 50 kpc | Passe ? |
| :--- | :--- | --: | --: | --: | --: | :-: |
| **0,5 eV², a₀ = 0,7** | libre | 31 kpc | 94 % | +0,02 ± 0,05 dex | −0,03 dex | ✓ |
| | collé | 28 kpc | **88 %** | +0,02 ± 0,05 dex | −0,03 dex | ✗ |
| 0,31 eV², a₀ = 0,7 | libre | 39 kpc | 97 % | +0,01 ± 0,05 dex | −0,03 dex | ✓ |
| | collé | 34 kpc | 86 % | +0,02 ± **0,16** dex | −0,01 dex | ✗ |
| Auteurs : 0,18 eV², a₀ = 0,87 | libre | 60 kpc | 99 % | +0,03 ± 0,03 dex | −0,11 dex | ✓ |
| | collé | 50 kpc | **65 %** | **−0,16 ± 0,17** dex | −0,03 dex | ✗ |

**Comment j'ai tranché.** Sur les 25 galaxies du balayage, deux réglages passent dans les deux scénarios (92 % pour S1 en « collé »). Sur les 175, ils échouent de peu (88 %). Le protocole ne disait pas lequel des deux échantillons décide. Je prends le plus grand, et la conclusion la plus prudente.

### Ce résultat tient-il ? Contrôles après coup \*

| Changement, au réglage 0,5 eV² (25 galaxies) | Libre | Collé |
| :--- | :-: | :-: |
| Aucun | ✓ | ✓ |
| 5 milliards d'années au lieu de 10 | ✓ | ✗ (88 %) |
| 13 milliards d'années | ✓ | ✓ |
| Masse et concentration des halos tirées au hasard | ✓ | ✓ |
| Chaleur 10 ou 100 fois mieux conduite | sans objet | ✓ (96 à 100 %) |
| Chaleur 10 fois mieux conduite, sur les 175 galaxies | sans objet | ✗ (89,7 %) |
| Chaleur 10 fois moins bien conduite | sans objet | ✗ (60 %) |
| Collisions 6,6 fois plus lentes (la formule de Gemini) | ✗ (88 %) | ✗ (84 %) |

- **Le résultat dépend de deux choses mal connues :** la façon dont la chaleur sort du centre, et le rythme des collisions. Une chaleur 10 fois mieux conduite ne suffit pas tout à fait sur les 175 galaxies.
- **Les deux scénarios ne sont pas de vrais opposés.** Ils partagent le même halo et le même rythme de collisions. Et « collé » n'a les phonons ni dans son mouvement ni dans son énergie.
- **S1 est en partie imposé.** La fenêtre du tour 56 était choisie pour calmer 90 % des galaxies jusqu'au dernier rayon mesuré.
- **Les amas restent ordinaires :** cœur d'au plus 7 % de leur rayon, masse changée de moins de 6 %.

### Les trois points faibles

**1. La lumière.** Elle ne sent pas les phonons. Dans le cœur, elle verrait donc bien moins de gravité que les étoiles \* : 33 à 35 % à 10 kpc, 48 à 51 % à 20 kpc. Un halo ordinaire donne 100 %. Mon critère S3 ne regardait qu'au-delà de 50 kpc, et ne voyait pas ce problème. **Une galaxie spirale qui fait loupe, et dont on connaît la rotation, peut trancher.** Deux tests publiés vont déjà contre la théorie :
- la Voie lactée préfère nettement la matière noire ordinaire (Lisanti et al. 2023, ln B ≈ 32, au moins 12 dans leurs tests). Dans ma simulation, les galaxies de cette taille ont un cœur plus grand que l'orbite du Soleil. Leur test s'applique donc ;
- le lentillage des galaxies est plus fort que ce que prévoit le superfluide (Mistele, McGaugh et Hossenfelder 2023).

**2. La durée \*.** La force qui agit sur les atomes fait que la quantité de condensat n'est plus conservée (Mistele, arXiv:2009.03003, équation 13). Avec sa formule, l'équilibre ne peut être supposé que pendant 0,9 milliard d'années en médiane à ce réglage, et moins de 10 dans 96 % des galaxies. **Ma simulation suppose cette conservation pendant 10 milliards d'années.** Dans la version simple de la théorie, c'est donc une hypothèse non justifiée, et l'auteur juge que le problème est pire au centre. Le même article propose une version à deux champs qui la rétablit : un champ porte le condensat, l'autre porte la force. Mon calcul du cœur lui ressemble plus : sans phonons, le cœur libre fait la même taille (32 kpc contre 31).

**3. Les étoiles ne prouvent rien \*.** La force des phonons seule, sans halo ni simulation, passe aussi S2 (−0,016 ± 0,035 dex). Et face aux vitesses vraiment mesurées, le superfluide (+0,07 ± 0,15 et +0,08 ± 0,16 dex) ne fait pas mieux qu'un halo ordinaire (+0,03 ± 0,17 dex) : même dispersion, et il surestime un peu plus.

### Réserves, toujours à citer

- halos en boule, atomes fixes, sans histoire : pas de fusions, pas de croissance, pas de rotation ;
- condensat d'un seul bloc, alors que les auteurs pensent qu'il peut se casser en gouttes ;
- l'énergie des phonons est comptée nulle au bord du cœur ;
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante ;
- **ce n'est pas une preuve que la matière noire est superfluide.** Si mon calcul est juste, il montre seulement que mon objection du tour 56 ne tenait pas.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| A1 | Bilan refait : toujours aucun réglage sous zéro dans 90 % des galaxies | 85 % | ✓ |
| A2 | Avec les étoiles dans le cœur, le coût médian tombe sous 18 % | 65 % | ✓ (9 %) |
| B1 | Scénario libre : S1 passe pour au moins un réglage | 60 % | ✓ |
| B2 | Scénario libre : S1, S2 et S3 ensemble | 30 % | ✓ |
| B3 | Scénario collé : S1, S2 et S3 ensemble | 20 % | ✗ (oui sur 25 galaxies, non sur 175) |
| B4 | Les valeurs des auteurs échouent dans les deux scénarios | 80 % | ✗ (elles passent en « libre ») |
| B5 | Verdict « fermée » | 60 % | ✗ (partielle) |

**4 sur 7.**

| | Gemini | Résultat |
| :--- | :--- | :-: |
| H1 | Un cœur de plus de 10 kpc se forme : 55 % | ✓ |
| H2 | Il contient le dernier point mesuré dans la moitié des galaxies : 25 % | ✗ (il le fait, dans les deux scénarios) |
| H3 | Le bilan du tour 56 change de signe : 15 % | ✓ (il reste positif) |
| H4 | Les phonons valent −8 à −17 % de l'énergie du halo | ✓ (−8,7 %) |

**3 sur 4.**

### Les parts

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 92,0 % | 92,0 % | 90,5 % |
| Hybride, dont la VCG | 2,0 % | 2,0 % | 1,0 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **Un champ peut se calmer tout seul dans les galaxies,** à énergie conservée, et épargner les amas. C'est ce qui manquait à toutes les versions de la VCG.
2. **Mais pas avec la force la plus simple.** Il en faut une que la lumière sente aussi, et qui conserve le condensat.
3. **Suite :** le test de la lumière sur des galaxies spirales qui font loupe, et la version à deux champs.
