# Note V56 — Tour 6 : halos à pente centrale libre

[← V55](NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V57 →](NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md)

**En une phrase :** Ils battent μ₂D sur 62 galaxies, moins sûrement sur les 53 plus propres.

*Sections 12 et 13 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 12. Tour 6 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 6, en réponse à Gemini. Les sections 1 à 11 restent figées.*

### Ce que Gemini apporte

- **La cible.** Le dernier avantage net des halos ΛCDM est celui de DC14 sur les 53 galaxies propres (−151,7, intervalle [−266 ; −33]).
- **gNFW.** ρ = ρ_s / [(r/r_s)^γ (1 + r/r_s)^(3−γ)], avec γ libre, uniforme sur [0 ; 1,5]. La pente vaut −2 en r₋₂ = (2 − γ) r_s, et la concentration de l'a priori de Dutton et Macciò est c₋₂ = R₂₀₀ / r₋₂, pas R₂₀₀ / r_s.
- **DC14 à X libre.** Les mêmes formules, mais avec X uniforme sur [−4,1 ; −1,3], découplé de M★/M_halo. Si cette version fait aussi bien que DC14 malgré sa pénalité d'Occam, le lien avec les simulations MaGICC ne compte plus.
- **SIDM.** Le poids nul des tirages sans raccord ampute le volume de l'a priori. Le modèle paramétrique de Yang (2024, arXiv:2405.03787) suit l'effondrement gravothermique sans coupure.
- **Hors SPARC.** Selon Gemini, seul Oh et al. (2015) publie une table radiale lisible par machine. Mais je l'ai examinée le 18 décembre (registre de l'amendement B) : elle ne contient aucun profil Vgas(r) ni V★(r). Elle est donc inadmissible. Pour les autres sources, il faudrait demander les tables aux auteurs.
- **Ses paris.**
  - Sur les 53 galaxies propres : gNFW face à μ₂D, −40 dans [−160 ; +80] ; gNFW face à DC14, +110 dans [+20 ; +220] ; DC14 à X libre face à μ₂D, −95 dans [−210 ; +20].
- **Sa règle.**
  - Si gNFW (ou un SIDM corrigé) bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62, son hybride passe de 16 à 13 %.
  - Si l'intervalle de gNFW coupe 0 et que DC14 à X libre fait au moins aussi bien que DC14, son hybride passe à 18 %.

### Protocole du tour 6

1. **Cadre du tour 5 :** 62 galaxies, règle M1, bulbe séparé, noyau corrélé k = 2 R_d, σ et τ par maximum de vraisemblance pour chaque modèle.
2. **gNFW.** Les formules ci-dessus, avec γ uniforme sur [0 ; 1,5] et ρ_s fixé par M(< R₂₀₀) = M₂₀₀. Les a priori sur M₂₀₀ (Moster) et sur c₋₂ (Dutton et Macciò, 0,11 dex) sont ceux de NFW.
3. **DC14 à X libre.** α, β, γ et le facteur de concentration de DC14 sont calculés en X libre, uniforme sur [−4,1 ; −1,3], au lieu de log₁₀(M★/M_vir). L'a priori sur M_vir est celui de DC14.
4. **Évidence par échantillonnage emboîté** (réglages du tour 3), pour les 62 galaxies, avec trois modèles : gNFW, DC14 à X libre, et DC14 lui-même, pour comparer à méthode égale. μ₂D et McGaugh gardent Laplace, vérifié à 0,1 % près.
5. **Sous-ensembles :** les 62 galaxies, les 53 propres, les 57 sans les 5 extrêmes, et les 61 avec i < 85°.
6. **SIDM, biais du poids nul.** Pour chaque galaxie, je mesure la masse a priori de la région où le raccord existe (600 tirages de l'a priori). Cela donne deux évidences : celle du tour 5, avec un poids nul hors raccord, et celle d'un a priori renormalisé sur la région de raccord. Le modèle de Yang (2024) est reporté au tour 7 : il faut d'abord lire ses étalonnages.
7. **Hors SPARC :** rien n'est scoré à ce tour.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Sur les 53, gNFW face à μ₂D : Δ dans [−130 ; +100], avec un intervalle qui contient 0 | 65 % |
| W2 | Sur les 53, gNFW reste derrière DC14 de plus de 50 | 70 % |
| W3 | Sur les 62, DC14 à X libre fait moins bien que DC14 (−2 ln Z plus grand) | 60 % |
| W4 | Sur les 53, l'intervalle de DC14 à X libre face à μ₂D contient 0 | 55 % |
| W5 | Pour DC14 sur les 62, l'échantillonnage emboîté et Laplace diffèrent de moins de 1 % | 75 % |
| W6 | Renormaliser l'a priori de SIDM l'améliore de 20 à 100 au total | 50 % |
| W7 | Même renormalisé, l'intervalle de SIDM face à μ₂D contient 0 | 60 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** gNFW bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62. Alors la particule passe de 75 à 77 % et l'hybride de 15 à 13 %.
- **Vers l'hybride.** L'intervalle de gNFW face à μ₂D contient 0 sur les 53, et DC14 à X libre fait au moins aussi bien que DC14 sur les 62. Alors l'hybride passe de 15 à 18 % et la particule de 75 à 72 %.
- **Sinon,** rien ne bouge. Le biais du poids nul de SIDM n'entre pas dans ces règles : SIDM a déjà compté au tour 5.

## 13. Tour 6 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 12 restent figées, la section 12 depuis le commit 4e7dca5 (10 h 39).*

[`scripts/25_tour6_gnfw_dc14libre_v44.py`](../scripts/25_tour6_gnfw_dc14libre_v44.py) → [`results/tour6_gnfw_dc14libre_v44.json`](../results/tour6_gnfw_dc14libre_v44.json). Le contrôle de τ, ajouté après coup, est dans [`scripts/26_tour6_controle_tau_v44.py`](../scripts/26_tour6_controle_tau_v44.py) → [`results/tour6_controle_tau_v44.json`](../results/tour6_controle_tau_v44.json). Δ est le −2 ln Z du halo moins celui de μ₂D (négatif : le halo est devant). Les halos sont évalués par échantillonnage emboîté.

**A. gNFW (pente centrale γ libre).**

| Comparaison | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| gNFW face à μ₂D | −282,7 [−524 ; −85] | −141,3 [−240 ; −37] |
| gNFW face à McGaugh | −271,7 [−505 ; −81] | −134,5 [−232 ; −31] |
| gNFW face à DC14 | +71,5 [−40 ; +185] | +41,6 [−34 ; +125] |

- gNFW bat les lois de type MOND, avec un intervalle sous 0 sur les 62 et sur les 53. Il reste derrière DC14, sans que l'écart soit net.
- En médiane, la moyenne a posteriori de γ vaut 0,71, et 21 galaxies ont γ < 0,5 : les données veulent des cœurs.
- Laplace est faux pour gNFW (−5 728,0 contre −5 625,7 par échantillonnage emboîté), car beaucoup de maxima sont sur une borne de γ.

**B. DC14 à X libre** (première question de Gemini).

| Comparaison | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| DC14 à X libre face à DC14 | −35,1 [−147 ; +58] | −14,3 [−77 ; +45] |
| DC14 à X libre face à μ₂D | −389,4 [−640 ; −186] | −197,2 [−301 ; −91] |

- Malgré sa pénalité d'Occam, X libre fait au moins aussi bien que X tiré de M★/M_halo. Le lien avec les simulations MaGICC n'apporte donc rien à l'ajustement : l'avance de DC14 tient à sa famille de formes.
- Les galaxies préfèrent des formes plus creuses que leur M★/M_halo ne le prévoit. Au maximum, X libre est plus bas que X physique de 0,48 en médiane.

**C. DC14 par échantillonnage emboîté :** −5 697,2, contre −5 661,6 par Laplace (0,63 % d'écart). Face à μ₂D, cela donne −354,2 [−622 ; −116] sur les 62, et −182,9 [−289 ; −72] sur les 53.

**D. SIDM, biais du poids nul** (seconde question de Gemini).

- La masse a priori de la région de raccord vaut 0,986 en médiane, et 0,133 au plus bas.
- Renormaliser l'a priori sur cette région améliore SIDM de 34,3 au total.
- SIDM renormalisé face à μ₂D : −220,4 [−502 ; +25] sur les 62, et +0,7 [−147 ; +157] sur les 53. Le biais existe, mais il reste petit, et l'intervalle contient toujours 0.

**E. Contrôle de τ, ajouté après le calcul (non prévu par le protocole).** gNFW décide des deux règles de ce tour, et son τ (0,025) est bien plus bas que celui de μ₂D (0,042). J'ai donc refait gNFW avec le (σ, τ) de μ₂D, comme au tour 4.

| gNFW face à μ₂D | τ de chaque modèle | τ de μ₂D |
| :--- | :-: | :-: |
| 62 galaxies | −282,7 [−524 ; −85] | −267,1 [−530 ; −68] |
| 53 galaxies propres | −141,3 [−240 ; −37] | −47,6 [−129 ; +37] |

Sur les 62 galaxies, l'avance de gNFW tient. Sur les 53 propres, elle dépend du τ : au τ de μ₂D, l'intervalle contient 0.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| W1 | Sur les 53, gNFW face à μ₂D dans [−130 ; +100], avec un intervalle qui contient 0 | −141,3 ; [−240 ; −37] | ✗ |
| W2 | Sur les 53, gNFW derrière DC14 de plus de 50 | +41,6 | ✗ |
| W3 | Sur les 62, DC14 à X libre fait moins bien que DC14 | −35,1 : il fait mieux | ✗ |
| W4 | Sur les 53, l'intervalle de DC14 à X libre face à μ₂D contient 0 | [−301 ; −91] | ✗ |
| W5 | DC14 : échantillonnage emboîté et Laplace à moins de 1 % | 0,63 % | ✓ |
| W6 | La renormalisation améliore SIDM de 20 à 100 | 34,3 | ✓ |
| W7 | SIDM renormalisé : intervalle qui contient 0 | [−502 ; +25] | ✓ |

**Paris de Gemini :** ses trois paris sont justes.

- gNFW face à μ₂D sur les 53 : il prédisait −40, dans [−160 ; +80]. Résultat : −141,3.
- gNFW face à DC14 sur les 53 : il prédisait +110, dans [+20 ; +220]. Résultat : +41,6.
- DC14 à X libre face à μ₂D sur les 53 : il prédisait −95, dans [−210 ; +20]. Résultat : −197,2.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** gNFW bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62 : la règle vers la particule s'applique. La particule passe de 75 à 77 % et l'hybride de 15 à 13 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** La même condition fait passer son hybride de 16 à 13 %.
- **Réserve.** Ma règle ne prévoyait pas de contrôle de τ. Je l'applique telle qu'écrite, mais le contrôle E montre que la condition sur les 53 ne tient qu'avec τ libre. Au tour 7, mes règles exigeront aussi le contrôle à τ commun.

**Score cumulé :** 25 prédictions justes sur 40 (tour 6 : 3 sur 7).

**Ce que je retiens.**

- Le dernier avantage net des halos ne tient pas à DC14 seul : un halo à pente centrale libre, avec les a priori ΛCDM sur sa masse et sa concentration, bat aussi les lois de type MOND.
- Ce n'est pas la loi de rétroaction de DC14 qui gagne : X libre fait au moins aussi bien. Ce qui gagne, c'est la liberté de forme au centre, et les données réclament des cœurs.
- Pour la VCG, une loi universelle sans paramètre de halo (μ₂D ou McGaugh) fait jeu égal avec NFW, coreNFW, core-Einasto et SIDM. Elle perd face aux halos dont la forme centrale s'ajuste à chaque galaxie (gNFW, DC14 à X libre). La question devient : cette liberté de forme est-elle de la physique (rétroaction, interactions de la matière noire), ou seulement de la souplesse d'ajustement ?

