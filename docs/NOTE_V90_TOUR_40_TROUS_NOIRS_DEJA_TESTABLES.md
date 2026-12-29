# Note V90 — Tour 40 : peut-on déjà exclure les trous noirs nés du Big Bang ?

[← V89](NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V91 →](NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md)

*Idée de Valentin Richaud, réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

**Mise à jour du 29 décembre 2026 ([tour 42](NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md)) :** l'exclusion de Loeb avait déjà été réfutée par Cline en 2024 ([arXiv:2409.01993](https://arxiv.org/abs/2409.01993)) ; je l'avais manqué, le résultat du volet D n'est donc pas nouveau. Le calcul des bulles du volet E est confirmé par un second calcul, à 5 % près.

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 40.*

**D'où vient ce tour.** Au tour 39, des trous noirs de 10¹⁷ à 10²² g, nés dans la première seconde, restaient permis comme matière noire. LISA ne volera pas avant une dizaine d'années. Question : que disent les données **déjà publiques** ? Gemini a dressé une liste de tests, donné ses prédictions, et proposé une idée neuve, les reliques de Planck.

**Ce que Gemini n'a pas cité, trouvé avant tout calcul :**

- INTEGRAL/SPI, 16 ans (Berteaud et al. 2022) : limite publiée jusqu'à 4 × 10¹⁷ g, et non 1 à 2 × 10¹⁷ ;
- le télescope Hubble (arXiv:2503.03352) : dans la galaxie naine Triangulum II, des trous noirs de 10¹⁹ g ne pourraient pas être toute la matière noire (3,7σ), car ils auraient détruit des étoiles ;
- A. Loeb (arXiv:2408.10799) : les éphémérides du Système solaire excluraient 6 × 10¹⁸ à 10²² g ;
- Subaru 2026 (arXiv:2602.05840) : douze candidats trous noirs, que Mróz et Udalski identifient à des étoiles variables (arXiv:2604.00111) ;
- les bulles du Big Bang : un article de 2026 (Phys. Rev. Lett. 136, 171404) trouve que les anciens calculs surestimaient beaucoup le nombre de trous noirs ; un autre défend le mécanisme (« Reviving primordial black hole formation », Phys. Rev. D).

### Volet A — Le bas de la fenêtre : la lueur de Hawking

Rayonnement calculé de bout en bout, facteurs de corps gris compris, pour un trou noir immobile et pour une rotation de 0,9. Contrôles : puissance connue en photons sans rotation (3,36 × 10⁻⁵ en unités naturelles, Page 1976), et amplification maximale connue par la rotation (environ 4,4 % pour la lumière). Données : spectre de SPI en forme de halo de matière noire (Zenodo 6505275, CC BY 4.0), dont seuls les noms de fichiers ont été vus. Limite à 95 % sur la part de matière noire ; M_min est la masse où cette part vaut 1.

### Volet B — Le haut : Subaru vers Andromède

Nombre d'éclairs attendus en 39,3 heures : étoiles par tranche d'éclat (Niikura, reprises en 2026), taille des étoiles de 4 à 15 rayons solaires, halos des deux galaxies, seuil d'amplification 1,34, efficacité 0,5. Zéro éclair retenu, selon Mróz et Udalski. M_max : la masse où l'on attend 3 éclairs. Variantes : étoiles de 1 et de 2 à 5 rayons, efficacité de 0,3 et 0,7, diffraction.

### Volet C — La distance Terre–Mars (question 1 de Gemini)

Simulation : trous noirs lancés au hasard (densité locale 0,4 GeV/cm³, vitesses du halo), effet sur la Terre, Mars et le Soleil, pendant 10 et 20 ans, puis **réajustement** des orbites et de la masse du Soleil. Puis une ceinture de 300 astéroïdes de masses mal connues (30 %) réajustée aussi. Précision réelle : environ 1 m par point, 21 000 points (INPOP21a).

Détectable : signal sur bruit d'au moins 5, une fois tout réajusté, dans la moitié des tirages.

### Volet D — L'exclusion de Loeb tient-elle ?

Loeb compte la masse contenue dans 50 fois la distance Terre–Soleil. Mais une masse située **hors** d'une orbite n'agit presque pas sur elle. Dans la même simulation, j'ajuste une perte de masse du Soleil, comme le font les éphémérides, avec Mars puis Saturne (Cassini, 21 m). **Critère :** l'exclusion est confirmée si la dispersion de cette fausse perte dépasse la limite utilisée par Loeb, 5 × 10⁻¹⁴ M☉ par an.

### Volet E — Les bulles du Big Bang (question 2 de Gemini)

Calcul du retard de transition selon l'ancienne méthode (Gouttenoire et Volansky 2023) : quelle durée β/H donne toute la matière noire à 10²⁰ g ? Puis les ondes des bulles et du plasma, et le signal de LISA en 4 ans, comparés à ceux des simples rides (tour 39). Toujours cité avec la critique de 2026.

### Volet F — Les reliques de Planck (question 3 de Gemini)

Intégration de l'Univers rempli de micro-trous noirs qui s'évaporent, avec le nombre d'espèces qui varie. Masse maximale de départ pour que les restes fassent toute la matière noire, et fenêtre ouverte avec la limite sur les ondes. **Déjà vu :** le coefficient de Gemini pour cette limite est environ 7 fois plus bas que celui des articles (1,1 × 10⁻⁶ à 10⁴ g).

### Le décompte et mes parts

La fenêtre du tour 39 compte 5 facteurs dix (10¹⁷ à 10²² g). Une plage est fermée si mon propre calcul l'exclut à 95 %, ou si deux analyses publiées indépendantes l'excluent. Hubble (une seule galaxie, une seule équipe) est cité à part.

| Plage encore ouverte | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- |
| Au moins 4 facteurs dix | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |
| De 2 à 4 | 88,5 / 6,0 / 3,0 / 2,0 / 0,5 |
| Moins de 2 | 89,5 / 6,0 / 3,0 / 1,0 / 0,5 |

**Celle de Gemini** (départ 90,0 / 0,7 / 6,0 / 3,3 pour particules, hybride, trous noirs, MOND) : fenêtre ouverte, Mars bruité et réglage fin confirmés, 91,0 / 0,7 / 5,0 / 3,3 ; fenêtre entièrement fermée, 95,0 / 0,7 / 1,0 / 3,3 ; excès de Gaia DR4 et champ externe à plus de 4σ, ou détection d'ondes : hors de ce tour. Entre les deux premiers cas, la première ligne s'applique.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Q1 | M_min sans rotation : de 3 à 6 × 10¹⁷ g | 80 % |
| Q2 | Rotation 0,9 : M_min monte d'au moins 1,5 fois | 75 % |
| Q3 | M_max : de 2 à 20 × 10²² g | 70 % |
| Q4 | Mars, 10²⁰ g, 10 ans, orbites réajustées : écart médian de 0,1 à 2 cm | 70 % |
| Q5 | Aucune masse de 10¹⁷ à 10²² g n'est détectable aujourd'hui avec Mars | 75 % |
| Q6 | L'exclusion de Loeb n'est pas confirmée | 85 % |
| Q7 | Ancienne méthode des bulles, transition forte : β/H de 5 à 8 | 80 % |
| Q8 | LISA voit la queue des bulles à plus de 10 | 65 % |
| Q9 | Reliques : masse de départ maximale de 0,5 à 1,5 × 10⁶ g | 80 % |
| Q10 | Au moins 4 facteurs dix restent ouverts | 70 % |

**Prédictions de Gemini, notées ici :** M_min = 1,5 × 10¹⁷ g, de 0,8 à 2,5 (80 %) ; M_max = 4 × 10²² g, de 2 à 8 (75 %) ; Mars, écart médian de 1 à 15 cm (75 %) ; β/H de 5 à 10, pic entre 0,1 et 1 Hz, amplitude de 10⁻⁹ à 10⁻⁷ (70 %) ; LISA au-dessus de 10 pour les bulles, entre 1 et 30 pour le plasma (65 %) ; plafond des reliques à 1,0 × 10⁶ g (question, sans confiance). Sa prédiction sur le champ externe de SPARC n'est pas testée : la table de Chae et al. 2021 n'est pas accessible.

**Déjà connu, donc pas à l'aveugle :** les limites publiées citées plus haut ; Q1, Q3, Q7 et Q9 s'appuient dessus.

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Non, on ne peut pas encore les exclure.** Des trous noirs nés du Big Bang, de 2,7 × 10¹⁷ à 3,5 × 10²³ g, peuvent toujours faire toute la matière noire. La fenêtre est même **plus large** que les 5 facteurs dix habituels : elle en compte 6.
- **La distance Terre–Mars ne les verra pas.** Une fois les orbites réajustées, l'effet typique est de 0,35 mm en dix ans, quand la mesure est précise à un mètre.
- **Une exclusion publiée ne tient pas dans mon calcul :** celle d'A. Loeb surestime l'effet d'environ 110 fois.
- **Le seul vrai danger pour l'idée vient d'un article de 2025 avec le télescope Hubble,** sur une seule petite galaxie. S'il est confirmé, il ferme deux facteurs dix, en plein milieu.
- **Survivre n'est pas être prouvé.** Aucun signe positif n'existe : les douze candidats annoncés en 2026 sont très probablement des étoiles variables.

### A. Le bas de la fenêtre : la lueur de Hawking

Mon calcul retrouve deux valeurs connues : la puissance lumineuse d'un trou noir immobile (3,37 × 10⁻⁵ pour 3,36 × 10⁻⁵ attendu) et l'amplification maximale de la lumière par la rotation (4,4 % pour 4,4 % attendu).

| | Masse la plus basse permise |
| :--- | --: |
| **Trou noir immobile, spectre de SPI (officiel)** | **2,7 × 10¹⁷ g** |
| Rotation de 0,9 | 9,9 × 10¹⁷ g |
| Publié avec les mêmes données, immobile (Berteaud et al. 2022) | 4 × 10¹⁷ g |
| Gemini | 1,5 × 10¹⁷ g |

L'article publié fait mieux que moi car il ajuste en même temps les étoiles, le gaz et l'antimatière de la Galaxie. Je n'utilise que la part en forme de halo ; avec elle seule, les auteurs trouvent environ 2 × 10¹⁷ g.

### B. Le haut : Subaru

| Hypothèse | Masse la plus haute permise |
| :--- | --: |
| **Étoiles de 4 à 15 rayons solaires (officiel)** | **3,5 × 10²³ g** |
| Étoiles de 2 à 5 rayons | 1,7 × 10²³ g |
| Étoiles d'un rayon | 8,7 × 10²² g |
| Efficacité de 0,3 à 0,7 | inchangé |
| Gemini | 4 × 10²² g |

Aucun éclair n'est retenu, selon la relecture de Mróz et Udalski. La taille des étoiles décide de tout : un petit trou noir devant une grosse étoile ne l'éclaire presque pas. Mon chiffre rejoint la mise à jour de 2026, qui contraint au-dessus de 10⁻¹⁰ M☉, soit 2 × 10²³ g. **Entre 10²² et 10²³ g, la fenêtre est donc ouverte,** alors que le tour 39 la fermait.

### C. La distance Terre–Mars

40 à 120 décennies simulées par masse, 368 trous noirs suivis à chaque fois pour 10²⁰ g. La méthode est vérifiée contre une intégration directe, à 0,02 % près.

| Masse | Écart avant réajustement, 10 ans | Écart après | 20 ans, après | Cas sur 20 le plus fort, 20 ans |
| :--- | --: | --: | --: | --: |
| 10¹⁷ g | 0,70 mm | 0,15 mm | 0,31 mm | 0,77 mm |
| 10¹⁸ g | 1,5 mm | 0,27 mm | 0,70 mm | 2,5 mm |
| 10¹⁹ g | 1,7 mm | 0,33 mm | 1,3 mm | 7,6 mm |
| 10²⁰ g | 1,8 mm | 0,35 mm | 1,3 mm | 2,1 cm |
| 10²¹ g | 1,2 mm | 0,29 mm | 0,78 mm | 1,2 cm |
| 10²² g | 0,37 mm | 0,10 mm | 0,60 mm | 1,1 cm |

- **Rien n'est détectable,** à aucune masse. Même si toutes les masses d'astéroïdes étaient connues, il faudrait mesurer 24 fois mieux pendant 20 ans \*. Avec les astéroïdes tels qu'ils sont, 6 000 fois mieux.
- **Gemini avait prévu 1 à 15 cm.** Son calcul compte une impulsion pleine et ne réajuste pas les orbites. Il l'avait d'ailleurs signalé lui-même.
- L'article de Tran et al. (2024) ne réajuste pas non plus les orbites. Il annonce une détection possible par décennie, avec un seuil bien plus optimiste que le mien ; je ne la retrouve pas.

### D. L'exclusion de Loeb

Loeb compte les trous noirs qui entrent et sortent d'une sphère de 50 fois la distance Terre–Soleil, et traite cette masse comme si elle s'ajoutait au Soleil. Je retrouve bien son chiffre : 1,9 × 10⁻¹³ M☉ par an pour 10²⁰ g \*.

**Mais une masse située hors de l'orbite de Mars ne tire presque pas Mars vers le Soleil.** Dans la simulation, la fausse perte de masse que verraient les éphémérides est de 1,7 × 10⁻¹⁵ M☉ par an. C'est 110 fois moins, et 29 fois sous la limite mesurée. Avec Saturne, le résultat est le même. À toutes les masses, la marge est d'au moins 7.

**Critère non atteint : l'exclusion n'est pas confirmée.** Réserve : mon modèle n'a que le Soleil, la Terre et une planète à la fois, et une ceinture d'astéroïdes fictive. Loeb écrit lui-même qu'il faut des simulations détaillées.

### E. Les bulles du Big Bang

Pour 10²⁰ g, à 4,3 × 10⁵ GeV, avec l'ancienne méthode :

| Force de la transition α | Durée β/H qu'il faut | Signal de LISA, bulles | Signal de LISA, plasma |
| :--- | --: | --: | --: |
| 0,5 | 3,8 | 3 326 | 46 |
| 1 | 5,3 | 1 571 | 56 |
| 3 | 6,9 | 970 | 54 |
| 10 | 7,8 | 813 | 51 |
| 100 | 8,2 | 764 | 51 |

- **LISA verrait ces ondes,** bulles comme plasma. Le pic tombe entre 0,09 et 0,7 Hz, comme Gemini l'annonçait. Les simples rides, elles, culminent près de 0,01 Hz : on saurait les distinguer. (Il donnait 3 mHz pour les rides ; la bonne fréquence d'horizon est 11,5 mHz.)
- **Le réglage est extrême :** une transition 10 % plus lente donne 3 × 10⁴ fois trop de matière noire ; 10 % plus rapide, un million de fois trop peu.
- **Mon calcul ne retrouve pas exactement la formule publiée :** à transition forte, j'obtiens 8,2 et la formule donne 6,7 \*. Je n'ai pas trouvé l'origine de l'écart. Les conclusions sur LISA ne changent pas.
- **La méthode elle-même est contestée.** Franciolini, Gouttenoire et Jinno (Phys. Rev. Lett., avril 2026), dont l'un des auteurs de l'ancienne méthode, concluent que ces transitions lentes ne semblent pas donner de trous noirs en nombre observable. Un autre article défend le mécanisme. Mon calcul montre une partie du problème \* : selon que l'on compare les densités au même instant ou à la même taille, la durée passe de 7,8 à 9,2.

### F. Les reliques de Planck, l'idée de Gemini

De micro-trous noirs, d'un gramme à une tonne, s'évaporent en un éclair. S'il en reste un grain de la masse de Planck, ces grains pourraient être la matière noire.

- **Plafond confirmé :** masse de départ d'au plus 1,11 × 10⁶ g (Gemini : 1,0 à 1,05 × 10⁶).
- **La limite des ondes gravitationnelles ne ferme rien.** Le coefficient de Gemini est 7,5 fois trop sévère ; même avec le sien, toute la fenêtre reste ouverte, de 0,6 g à une tonne, soit 6 facteurs dix.
- **Presque impossible à tester :** il passerait un grain à travers chacun de nous tous les 3 ans environ, sans aucun effet s'il est neutre.
- **Le point faible :** rien ne prouve que l'évaporation s'arrête. C'est une hypothèse sur la gravité quantique, pas un calcul.

### Hubble, le test à surveiller

Dans une galaxie naine très dense, un trou noir de 10¹⁹ g finit par tomber dans une étoile et la détruit, surtout si elle est lourde. L'article (arXiv:2503.03352) compare le nombre d'étoiles légères et lourdes de Triangulum II. Il exclut que ces trous noirs soient toute la matière noire à 3,7σ, et plus de 55 % à 2σ. Les auteurs disent que l'extension de 10¹⁸ à 10²⁰ g est marginale, et avec des hypothèses plus larges la limite à 2σ disparaît (1,2). Une seule galaxie, une seule équipe : selon ma règle, cela ne compte pas encore.

### Le décompte et les parts

| Ce que l'on compte \* | Facteurs dix ouverts, de 10¹⁷ à 10²² g |
| :--- | --: |
| **Mon calcul (officiel)** | **4,6** |
| Avec la limite publiée de SPI | 4,4 |
| Trous noirs tournant à 0,9 | 4,0 |
| Si Hubble est confirmé | 2,6 |

- **Les miennes : inchangées,** 88,0 particules / 6,0 hybride / 3,0 MOND / 2,5 trous noirs du Big Bang / 0,5 autre.
- **Celles de Gemini :** sa première ligne s'applique, **91,0 / 0,7 / 5,0 / 3,3** (trous noirs de 6 à 5).

### Les prédictions

**Les miennes : 6 sur 10**

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| Q1 | M_min sans rotation : de 3 à 6 × 10¹⁷ g | 2,7 × 10¹⁷ g | **non** |
| Q2 | Rotation : M_min monte d’au moins 1,5 fois | × 3,7 | oui |
| Q3 | M_max : de 2 à 20 × 10²² g | 3,5 × 10²³ g | **non** |
| Q4 | Mars : écart médian de 0,1 à 2 cm | 0,35 mm | **non** |
| Q5 | Aucune masse détectable avec Mars | aucune | oui |
| Q6 | L’exclusion de Loeb n’est pas confirmée | non confirmée | oui |
| Q7 | Bulles, transition forte : β/H de 5 à 8 | 8,2 | **non** |
| Q8 | LISA voit la queue des bulles à plus de 10 | au moins 764 | oui |
| Q9 | Reliques : plafond de 0,5 à 1,5 × 10⁶ g | 1,1 × 10⁶ g | oui |
| Q10 | Au moins 4 facteurs dix ouverts | 4,6 | oui |

**Celles de Gemini : 1 sur 5.** Juste : la durée, la fréquence et la force des ondes des bulles (β/H de 5,3 à 7,8, à 10 % près sur l'amplitude haute et la fréquence basse). Fausses : le bas de la fenêtre (1,5 pour 2,7 × 10¹⁷), le haut (4 pour 35 × 10²²), Mars, et LISA pour le plasma (au plus 30 annoncé, 56 trouvé).

**Depuis le début :** 291 sur 412 pour moi, 178 sur 249 pour Gemini.

### Limites

- **Volet A :** une seule composante du ciel, halo de forme fixée, photons directs seulement.
- **Volet B :** efficacité constante, tailles d'étoiles reprises d'une fourchette publiée, halos classiques.
- **Volets C et D :** trajectoires en ligne droite, astéroïdes fictifs, une planète à la fois. Un vrai ajustement d'éphémérides en compte des centaines.
- **Volet E :** méthode contestée, et mon exposant vaut environ la moitié de celui de la formule publiée.
- Trous noirs tous de même masse, répartis comme la matière noire. Aucune dérivation vérifiée par un tiers.

### Fichiers

- `scripts/105_tour40_hawking_subaru_v90.py` → [`results/tour40_bords_v90.json`](../results/tour40_bords_v90.json) et [`results/tour40_bords_checks_v90.json`](../results/tour40_bords_checks_v90.json) : volets A et B.
- `scripts/106_tour40_mars_v90.py` → [`results/tour40_mars_v90.json`](../results/tour40_mars_v90.json) et [`results/tour40_mars_checks_v90.json`](../results/tour40_mars_checks_v90.json) : volets C et D.
- `scripts/107_tour40_bulles_reliques_v90.py` → [`results/tour40_bulles_v90.json`](../results/tour40_bulles_v90.json) et [`results/tour40_bulles_checks_v90.json`](../results/tour40_bulles_checks_v90.json) : volets E et F.
- `scripts/108_tour40_controles_v90.py` → [`results/tour40_controles_v90.json`](../results/tour40_controles_v90.json) : contrôles après coup.
- `data/literature/spi_nfw_2022.npz` : composante de halo du spectre de SPI (Zenodo 6505275, CC BY 4.0).
- `tests/test_paris_v90.py` ; protocole figé par empreinte.

### Références

Page 1976 ; Press et Teukolsky 1974 ; Berteaud et al. 2022 (arXiv:2202.07483) ; Niikura et al. 2019 ; Sugiyama et al. 2026 (arXiv:2602.05840) ; Mróz et Udalski 2026 (arXiv:2604.00111) ; arXiv:2605.19332 ; arXiv:2503.03352 ; Loeb 2024 (arXiv:2408.10799) ; Tran et al. 2024 (arXiv:2312.17217) ; INPOP21a ; Gouttenoire et Volansky 2023 (arXiv:2305.04942) ; Franciolini, Gouttenoire et Jinno 2026 (Phys. Rev. Lett. 136, 171404) ; Ai et Xie (doi 10.1103/djx9-rph9) ; Caprini et al. 2016 ; Huber et Konstandin 2008 ; limite des ondes d'après arXiv:2503.14332.
