# Note V70 — Tour 20 : des trous noirs qui grossissent comme énergie noire (idée de Valentin)

[← V69](NOTE_V69_TOUR_19_ROUGES_BLEUES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V71 →](NOTE_V71_TOUR_21_PROFILS_BRUTS.md)

**En une phrase :** Jeu égal avec Λ sur l'expansion ; idée publiée par Farrah en 2023.

*Sections 39 et 41 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 39. Tour 20 — protocole et engagements avant le calcul (des trous noirs dont la masse grandit comme source de l'énergie noire)

*Écrit le 26 décembre 2026, avant le script du tour 20, à la demande de Valentin et avec les paris de Gemini. Les sections 1 à 38 restent figées.*

**La question.** La masse des trous noirs grandit-elle avec l'Univers, M ∝ a^k ? Avec k = 3, leur densité reste constante et ils se comportent comme une énergie noire (Farrah et al. 2023).

**Numérotation.** Gemini appelle ce test « tour 19 ». Le lentillage était déjà enregistré sous ce numéro (section 38, commit db795ad). Les trous noirs sont donc le tour 20.

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.**

- J'ai déjà fait un calcul rapide du budget pour répondre à Valentin : avec Madau et Dickinson, il faut 5,6 M☉ de trous noirs par M☉ d'étoiles formées, et Gaia BH3 serait né à 0,9 M☉ s'il a 11 milliards d'années.
- L'équipe de DESI a publié ce modèle (Ahlen et al. 2025, PRL 135, 081003), avec Planck PR4 et DESI DR2. Avec une formation d'étoiles forte à grand z (Trinca), il fait jeu égal avec Λ et garde 74 % des baryons. Avec Madau, il est défavorisé à environ 2σ et en garde 50 %. Avec des supernovas, Δχ² va de +5 à +10 (Trinca) et de +14 à +22 (Madau), en faveur de Λ.
- Le volet B est donc une reproduction, pas une découverte.

### Trois précisions sur les chiffres de Gemini, vérifiées à la source

1. **Âge de Gaia BH2.** Gemini donne 9 à 11 milliards d'années. L'astérosismologie donne 5,0 (+2,6/−3,1) (Hey et al. 2025), et une autre étude 4,8 ± 0,9 (A&A 2025). BH2 contraint donc moins que Gemini ne l'écrit.
2. **Le Δχ² = 48 de arXiv:2507.03408** ne vient pas des seules supernovas : 26 viennent d'Union3, 20 des BAO et 2 du CMB.
3. **Son point de départ sur l'énergie noire a changé** sans donnée nouvelle : Λ 55, couplage 25 et quintessence 20 au tour 18, contre 62 / 23 / 13 / 2 ici. J'enregistre le nouveau, et je lui demanderai pourquoi.

### Volet A : le budget

- Densité d'énergie noire : ρ(a) = η ∫ ψ(t) (1+z)³ dt, depuis z = 20. Les baryons perdent η ∫ ψ dt. η est fixé par la densité totale aujourd'hui.
- **La fraction de baryons convertis ne dépend que de la forme de ψ(z)**, pas de son niveau ni de la masse des étoiles.
- **Histoires testées :** S1, Madau et Dickinson (2014), ramenée à une population de Chabrier (× 0,63). S2, Madau et Fragos (2017). S3, « haute à grand z ».
- **S3 est reconstruite.** La courbe de Trinca n'est publiée qu'en figure. Je prends deux fois S1 jusqu'à z = 4, puis une loi de puissance en (1+z) réglée pour retrouver les 26 % de baryons convertis publiés par DESI. Je la compare ensuite au dernier comptage du JWST jusqu'à M_UV = −16 (arXiv:2509.24881).

### Volet B : l'expansion

- DESI DR2 (13 distances) et le CMB compressé de DESI (θ★, ω_b, ω_bc ; appendice A de arXiv:2503.14738). Neutrinos à 0,06 eV. Même nombre de paramètres que Λ.
- **Contrôle :** retrouver Δχ² = −8,0 pour w₀wₐ, valeur publiée avec les mêmes données.
- **Limite annoncée :** le CMB compressé ignore l'effet sur le lentillage et sur les grandes échelles. Le calcul complet est celui de DESI.
- Pour les règles, je prends l'histoire publiée la plus favorable au modèle.
- Contrôle supplémentaire : masse des neutrinos libre et positive.

### Volet C : les vieux trous noirs

- **Cinq trous noirs :** Gaia BH1 (9,62 ± 0,18 M☉), Gaia BH2 (8,94 ± 0,34), Gaia BH3 (32,70 ± 0,82), et deux dans NGC 3201 (M sin i = 4,53 ± 0,21 et 7,68 ± 0,50, orientation au hasard).
- **Âges :** BH1 par Andrae et El-Badry (2023), BH2 par Hey et al. (2025), BH3 entre 11 et 13,5 milliards d'années (étoile très pauvre en métaux, courant ED-2), NGC 3201 à 11,5 ± 0,5.
- **Borne :** probabilité que tous soient nés au-dessus de M_min, a priori plat sur k entre 0 et 4. Officiel : M_min = 2,2 M☉. Variantes : 1,2, 0,5 et 0,1 M☉.
- **Sans masse minimale, ces objets ne donnent aucune borne.** Je citerai alors le pulsar J0514−4002E (k = 0,82 ± 1,67, publié, non recalculé), avec k ≥ 0.

### Mes prédictions

Hors score, car déjà calculés ou publiés : η avec S1 (5,6) et sa fraction de baryons (50 %).

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | w₀wₐ : Δχ² à 1 près de la valeur publiée (−8,0) | 90 % |
| Z2 | Trous noirs avec S1 : Δχ² entre +2 et +9 face à Λ (centre +5) | 75 % |
| Z3 | Trous noirs avec S3 : Δχ² entre −2,5 et +2,5 | 75 % |
| Z4 | S2 : entre 50 et 65 % des baryons convertis | 70 % |
| Z5 | S3 dépasse le comptage du JWST à z = 12 d'un facteur 3 à 15 | 65 % |
| Z6 | k à 95 % avec M_min = 2,2 : entre 0,6 et 1,4 (centre 1,0) | 75 % |
| Z7 | Le trou noir le plus contraignant est celui de 4,53 M☉ dans NGC 3201 | 85 % |
| Z8 | k à 95 % avec M_min = 0,1 : entre 2,3 et 3,3 | 65 % |
| Z9 | Probabilité que les cinq soient nés au-dessus de 2,2 M☉ si k = 3 : sous 10⁻³ | 85 % |
| Z10 | Les volets A et C échouent tous les deux | 95 % |
| Z11 | Cas 4b de la règle de Gemini | 80 % |
| Z12 | H₀ avec S3 : entre 69,0 et 70,2 km/s/Mpc | 80 % |

### Les paris de Gemini (intervalles à 80 %)

- η : 5,5 [3,5 ; 8,5] avec Madau, 1,5 [0,7 ; 3,2] avec une histoire haute à grand z.
- Baryons convertis : 48 % [32 ; 68] avec Madau, 25 % [12 ; 42] avec l'histoire haute.
- Δχ² sur CMB + DESI DR2 : −3 [−10 ; +8] face à Λ, +7 [+1 ; +16] face à w₀wₐ.
- k à 95 % : 1,0 [0,4 ; 1,7] avec M_min = 2,2 M☉, 3,8 [2,2 ; 6,5] sans masse minimale.

Cela fait huit paris.

### Les règles de mise à jour (énergie noire)

Critères de Gemini, que j'adopte aussi :

- **A passe** si une histoire publiée atteint l'énergie noire actuelle avec au plus 25 % des baryons et η ≤ 0,5.
- **C passe** si k à 95 % vaut au moins 3 avec M_min = 2,2 M☉.
- **B** est classé en trois zones : Δχ² ≤ −6, entre −6 et +6, ≥ +6.

Parts dans l'ordre Λ / énergie noire variable / autre / trous noirs couplés. Gemini part de 62 / 23 / 13 / 2, moi de 60 / 25 / 12 / 3 (mes 15 % « autre » séparés en deux). J'ai vérifié que les neuf lignes couvrent tous les cas et que chacune somme à 100.

| Cas | A et C | B | Gemini | Moi |
| :--- | :--- | :-: | :--- | :--- |
| 1 | les deux passent | ≤ −6 | 52 / 21 / 12 / 15 | 50 / 21 / 12 / 17 |
| 2a | les deux passent | neutre | 58 / 22 / 13 / 7 | 56 / 24 / 12 / 8 |
| 2b | les deux passent | ≥ +6 | 64 / 22 / 13 / 1 | 62 / 25 / 12 / 1 |
| 3a | un seul passe | ≤ −6 | 60 / 23 / 13 / 4 | 59 / 25 / 12 / 4 |
| 3b | aucun ne passe | ≤ −6 | 61,5 / 24,5 / 12,5 / 1,5 | 60 / 26 / 12 / 2 |
| 4a | un seul passe | neutre | 62,5 / 23 / 13,5 / 1 | 61 / 25 / 12 / 2 |
| 4b | aucun ne passe | neutre | 63 / 23,5 / 13 / 0,5 | 61 / 26 / 12 / 1 |
| 5a | un seul passe | ≥ +6 | 64 / 22,5 / 13 / 0,5 | 61,5 / 25,5 / 12 / 1 |
| 5b | aucun ne passe | ≥ +6 | 64,5 / 22,3 / 13 / 0,2 | 62 / 25,5 / 12 / 0,5 |

**Ce que ce tour ne dira pas.** Il ne teste pas la VCG, qui ajoute Λ à la main. Une croissance avec k = 3 donnerait de l'énergie noire, pas de la matière noire. Et une masse minimale à la naissance reste une hypothèse : les défenseurs du modèle la contestent pour des trous noirs sans singularité.

## 41. Tour 20 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 39 (commit 3a2c8ba).*

- `scripts/61_tour20_trous_noirs_couples_v44.py` → [`results/tour20_trous_noirs_v44.json`](../results/tour20_trous_noirs_v44.json).

**En bref.**

- **L'expansion ne rejette pas l'idée.** Dans le meilleur cas, elle fait aussi bien que Λ (−2,1 en χ²).
- **Le budget est trop lourd.** Il faut convertir 26 à 56 % de la matière ordinaire en trous noirs.
- **Les vieux trous noirs sont le mur principal.** Si k = 3, Gaia BH3 serait né à 0,3 M☉, et k ne peut pas dépasser 0,85 (à 95 %) si un trou noir naît toujours au-dessus de 2,2 M☉.
- L'idée de Valentin a donc une version cohérente, mais elle demande des trous noirs nés bien plus légers que ce que l'on sait produire.

### Volet B : l'expansion

**Contrôle réussi.** Je trouve Δχ² = −8,1 pour w₀wₐ, contre −8,0 publié, avec w₀ = −0,44, w_a = −1,65 et H₀ = 63,7 (publié : −0,43, −1,72 et 63,7).

**Une erreur corrigée en route, et je la signale.** Ma première version échouait à ce contrôle (−13,9). Le code CLASS compte la réionisation dans la définition de θ★, pas DESI. J'ai corrigé l'échelle sonore, sans toucher aux modèles. Avant correction, les trois histoires battaient Λ de 3,4 à 4,9 : c'était un artefact.

| Histoire des étoiles | η | Baryons convertis | H₀ | Δχ² face à Λ | Δχ² face à w₀wₐ | Face à Λ, neutrinos libres |
| :--- | --: | --: | --: | --: | --: | --: |
| S1, Madau et Dickinson | 6,44 | 53 % | 70,1 | +1,4 | +9,5 | +3,8 |
| S2, Madau et Fragos | 5,97 | 56 % | 70,2 | +2,4 | +10,5 | +4,6 |
| S3, haute à grand z | 1,54 | 26 % | 69,2 | −2,1 | +6,0 | −0,3 |

- **Accord avec le calcul complet de DESI :** H₀ = 69,4 ± 0,4 (Trinca) et 70,0 ± 0,4 (Madau), et la moitié des baryons convertis avec Madau. Mon calcul simplifié donne la même chose.
- **Mais je suis plus indulgent que DESI pour Madau :** +1,4 ici, contre environ 2σ chez eux. Le CMB compressé ne voit ni le lentillage ni les grandes échelles.
- **Pourquoi cela marche :** convertir des baryons fait baisser la densité de matière aujourd'hui, comme DESI le préfère. L'explication de Gemini est juste.
- **La densité monte puis se fige :** 76 % de sa valeur actuelle à z = 2 avec S1, 95 % à z = 1. Elle ne peut pas baisser, alors que w₀wₐ préfère une énergie noire qui s'affaiblit.
- **Avec des supernovas**, DESI trouve +5 à +22 en faveur de Λ (publié, non recalculé).

### Volet A : le budget

- Sans croissance, il manquerait un facteur de plusieurs milliers. Avec k = 3, il faut encore **6,4 M☉ de trous noirs par M☉ d'étoiles** avec S1, et 1,54 avec S3. Les étoiles massives en donnent 0,03 à 0,06, et 0,21 si toute étoile de plus de 8 M☉ s'effondrait en entier.
- Mon premier chiffre, 5,6, ignorait la perte de matière et prenait une énergie noire un peu plus faible. Le bon est 6,4.
- **S3 demande beaucoup d'étoiles très tôt :** 22 fois le dernier comptage du JWST à z = 12 (jusqu'à M_UV = −16). Les galaxies plus faibles doublent à peu près ce comptage, selon les mêmes auteurs. S1 n'est qu'à 1,7 fois.
- Réserve : S3 est ma reconstruction, pas la courbe de Trinca.

**A échoue** : aucune histoire n'atteint à la fois 25 % des baryons et η ≤ 0,5.

### Volet C : les vieux trous noirs

| Trou noir | Masse à la naissance si k = 3 (M☉, médiane) | Intervalle à 95 % | k à 95 %, seul |
| :--- | --: | :-: | --: |
| Gaia BH1 | 1,59 | 0,19 à 4,03 | 3,2 |
| Gaia BH2 | 2,82 | 0,43 à 7,83 | 3,7 |
| Gaia BH3 | 0,26 | 0,01 à 0,82 | 1,8 |
| NGC 3201, 4,53 M☉ | 0,10 | 0,03 à 0,40 | 1,1 |
| NGC 3201, 7,68 M☉ | 0,17 | 0,05 à 0,70 | 1,4 |

Les bornes proches de 4 viennent surtout de l'a priori (k entre 0 et 4) : BH1 et BH2 seuls ne disent presque rien.

| Masse minimale à la naissance | k à 95 %, les cinq | Probabilité si k = 3 |
| :--- | --: | --: |
| **2,2 M☉ (officiel)** | **0,85** | < 10⁻⁵ |
| 1,2 M☉ | 1,21 | < 10⁻⁵ |
| 0,5 M☉ | 1,77 | 0,0002 |
| 0,1 M☉ | 2,82 | 0,30 |

- **C échoue**, même sans NGC 3201 (k ≤ 1,72).
- **Gaia BH2 est le moins contraignant des cinq**, et non l'un des plus forts : son étoile a environ 5 milliards d'années, pas 9 à 11.
- **Si l'on accepte des naissances à 0,1 M☉, k = 3 redevient possible.** Tout repose donc sur cette masse minimale. Gemini donne de bonnes raisons d'y croire : sous 2,2 M☉, une étoile s'arrête en naine blanche ou en étoile à neutrons.
- **Sans masse minimale**, seul le pulsar J0514−4002E borne k : moins de 3,9 à 95 %, avec k ≥ 0 (d'après la valeur publiée).

### Verdicts : 10 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Z1 | w₀wₐ à 1 près de −8,0 | −8,1 | ✓ |
| Z2 | S1 : Δχ² entre +2 et +9 | +1,4 | ✗ |
| Z3 | S3 : Δχ² entre −2,5 et +2,5 | −2,1 | ✓ |
| Z4 | S2 : 50 à 65 % des baryons | 56 % | ✓ |
| Z5 | S3 : 3 à 15 fois le JWST à z = 12 | 22 | ✗ |
| Z6 | k à 95 % entre 0,6 et 1,4 | 0,85 | ✓ |
| Z7 | Le plus contraignant : 4,53 M☉ dans NGC 3201 | oui | ✓ |
| Z8 | Avec 0,1 M☉ : k entre 2,3 et 3,3 | 2,82 | ✓ |
| Z9 | Probabilité sous 10⁻³ si k = 3 | < 10⁻⁵ | ✓ |
| Z10 | A et C échouent | oui | ✓ |
| Z11 | Cas 4b | oui | ✓ |
| Z12 | H₀ avec S3 entre 69,0 et 70,2 | 69,2 | ✓ |

**Paris de Gemini : huit justes sur huit.** η : 6,4 et 1,54. Baryons : 53 et 26 %. Δχ² : −2,1 à +2,4 face à Λ, +6,0 à +10,5 face à w₀wₐ. k : 0,85 et 3,9. Deux réserves : les 26 % de S3 sont imposés par ma reconstruction, et la dernière borne vient d'une valeur publiée.

### Mises à jour, selon les règles écrites d'avance

A et C échouent, B est neutre : **cas 4b** pour les deux.

- **Moi :** Λ **61 %**, énergie noire variable **26 %**, autre 12 %, trous noirs couplés 3 → **1 %**.
- **Gemini :** Λ **63 %**, énergie noire variable **23,5 %**, autre 13 %, trous noirs couplés 2 → **0,5 %**.

**Ce qui pourrait relancer l'idée :** la preuve qu'un trou noir peut naître sous 1 M☉, une mesure directe de k (les auteurs du test sur J0514−4002E l'annoncent vers 2031), ou un trou noir jeune et un vieux de même origine avec des masses très différentes.

**Limites.** CMB compressé. S3 reconstruite. Âge de Gaia BH3 posé entre 11 et 13,5 milliards d'années. Âge de l'étoile pris pour âge du trou noir. Orientations de NGC 3201 tirées au hasard. Test non aveugle.

**Score cumulé :** 132 prédictions justes sur 195 (tour 20 : 10 sur 12). Gemini : 92 sur 123 depuis le tour 4.

