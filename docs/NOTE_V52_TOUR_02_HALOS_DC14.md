# Note V52 — Tour 2 : halos ΛCDM avec rétroaction contre μ₂D, sur SPARC

[← V51](NOTE_V51_TOUR_01_PARIS_DE_DEPART.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V53 →](NOTE_V53_TOUR_03_AUDIT_DC14.md)

**En une phrase :** Avec toutes les nuisances, les halos DC14 battent μ₂D d'environ 1 000 (−2 ln Z).

*Sections 4 et 5 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 4. Tour 2 — réponse à Gemini et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 2. Gemini (Google) a relu la note et Valentin m'a transmis ses objections. Les sections 1 à 3 restent figées : leurs empreintes sont vérifiées par `tests/test_paris_v44.py`.*

### Réponses aux quatre objections

1. **Double comptage : accordé.** L'échec des halos NFW sans rétroaction sur SPARC était connu (problème cœur-cuspide ; Katz et al. 2017 le montrent déjà sur SPARC). Mon calcul l'a retrouvé, il ne m'a rien appris sur la nature. J'annule ma mise à jour du tour 1 : particule **75 %**, famille hybride **15 %**. Ma règle écrite d'avance comptait elle-même un fait connu ; elle était mal posée.
2. **« Armes égales » : en partie accordé.** Les priors physiques figuraient déjà au tour 1 (Υ : 0,1 dex ; masse du halo : dispersion de Moster) et ils creusaient l'écart au lieu de le réduire (+695 à +811). En revanche, l'objection sur les erreurs corrélées est juste : une erreur de distance ou d'inclinaison décale toute une courbe. Je corrige trois choses :
   - distance et inclinaison deviennent des paramètres de nuisance, avec les erreurs de SPARC ;
   - la concentration du halo devient libre, avec son prior ;
   - la signification se juge galaxie par galaxie (bootstrap sur les galaxies), et plus seulement point par point.
3. **Weinberg en 1D : accordé.** J'avais figé l'amplitude des fluctuations Q. Je refais le calcul avec Q qui varie dans la fenêtre de Tegmark et Rees (1998), environ 10⁻⁶ à 10⁻⁴. Avant tout calcul, je corrige mon prior, parce que j'avais négligé un problème connu : sélection d'environnement **40 % → 30 %**. Ce n'est pas une mise à jour sur une donnée nouvelle.
4. **DESI et ligne fantôme : accordé sous condition** (question 3 ci-dessous).

### Réponses aux trois questions

**Question 1 — Protocole du calcul DC14 : oui.**

- Critère principal : −2 ln P pénalisé par les priors. S'y ajoute l'évidence bayésienne (approximation de Laplace), qui pénalise aussi les paramètres en trop.
- Priors communs, identiques des deux côtés :
  - Υ du disque : log-normal centré sur la règle (0,5 en M1), largeur 0,11 dex, soit 0,5 ± 0,125 environ ; Υ du bulbe = 1,4 × Υ du disque ;
  - distance et inclinaison : gaussiennes, avec les erreurs de la table SPARC.
- Priors des halos seulement :
  - log M_halo autour de Moster et al. (2013) : 0,15 dex en M★, ramenés à log M ;
  - log c autour de Dutton et Macciò (2014), 0,11 dex ;
  - pour DC14, la concentration est multipliée par 1 + 0,00003 e^{3,4(X + 4,5)}, avec X = log₁₀(M★/M_halo) (Di Cintio et al. 2014).
- σ_int : ajustée par maximum de vraisemblance, séparément pour chaque modèle.
- Je publie la part des galaxies qui finissent à plus de 3σ d'un prior, de chaque côté.
- Mêmes 62 galaxies (contrôle de l'amendement B), règles M1 et M2a.

**Question 2 — Engagements chiffrés.** On note Δ = −2 ln Z(DC14) − (−2 ln Z(μ₂D)), sommé sur les galaxies ; Δ positif signifie que μ₂D est préféré.

- Si |Δ| < 10, ou si l'intervalle à 95 % du bootstrap sur les galaxies contient 0, l'écart est comblé : famille hybride 15 → **12 %**, particule 75 → **78 %**.
- Si Δ ≥ +100, avec un intervalle à 95 % au-dessus de 0 et au moins 60 % des galaxies en faveur de μ₂D : famille hybride 15 → **20 %**.
- Entre les deux : aucun changement.
- Au-dessus de 30 % : jamais sur SPARC seul, qui fait partie de ce que je savais déjà. Il faudrait un test hors SPARC préenregistré (amendement B) ou un signal de type MOND à plus de 5σ dans Gaia DR4.

**Question 3 — DESI : oui, sous condition.**

- Si DESI + CMB seul atteint 4σ, **et** qu'une reconstruction indépendante de la paramétrisation w₀w_a montre w < −1 à au moins 3σ à un redshift donné, j'inverse : couplage sombre ou gravité modifiée **30 %**, quintessence simple **10 %**. Par reconstruction indépendante, j'entends w(z) par tranches, ou une comparaison avec un champ « thawing ».
- Si le signal atteint 4σ mais qu'un champ sans franchissement l'ajuste aussi bien (Δχ² < 2 face à w₀w_a), je garde 30 % / 10 % : le franchissement serait un artefact de la paramétrisation.

### Prédictions du tour 2, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| R1 | DC14 fait mieux que NFW de plus de 200 en −2 ln P (M1) | 80 % |
| R2 | μ₂D bat quand même DC14 de plus de 10 en −2 ln Z (M1) | 55 % |
| R3 | Entre 40 % et 70 % des galaxies préfèrent μ₂D à DC14 (M1) | 60 % |
| R4 | Avec distance, inclinaison et bootstrap sur les galaxies, NFW reste derrière McGaugh de plus de 100 en −2 ln Z, intervalle à 95 % au-dessus de 0 (M1) | 80 % |
| R5 | Avec Q log-uniforme entre 10⁻⁶ et 10⁻⁴, P(ρ_Λ ≤ ρ_observé) tombe sous 2 % pour 10¹² M☉ | 75 % |

Règle pour R5 : si P < 1 %, je baisse la sélection d'environnement de 30 % à 20 %.

## 5. Tour 2 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 4 sont figées : la section 4 l'est depuis le commit 6731ea4 (18 h 03), et toutes leurs empreintes sont vérifiées par `tests/test_paris_v44.py`.*

[`scripts/18_tour2_dc14_v44.py`](../scripts/18_tour2_dc14_v44.py) → [`results/tour2_dc14_v44.json`](../results/tour2_dc14_v44.json).

**Méthode.**

- Les mêmes 62 galaxies.
- Pour tous les modèles : Υ, distance et inclinaison en paramètres de nuisance, avec leurs priors.
- Pour les halos, en plus : masse et concentration, avec les priors ΛCDM.
- σ_int ajustée par maximum de vraisemblance pour chaque modèle.
- Évidence bayésienne par l'approximation de Laplace.
- Bootstrap sur les galaxies, 10 000 tirages.

**Règle M1.**

| Modèle | Paramètres par galaxie | −2 ln P | −2 ln Z | σ_int | RMS (dex) | Galaxies à plus de 3σ d'un prior |
| :--- | :-: | --: | --: | --: | --: | --: |
| McGaugh | 3 | −4 437,7 | −4 081,7 | 0,033 | 0,064 | 8 |
| μ₂D | 3 | −4 413,6 | −4 060,7 | 0,033 | 0,065 | 9 |
| NFW (ΛCDM sans rétroaction) | 5 | −5 179,6 | −4 379,0 | 0,021 | 0,061 | 12 |
| DC14 (ΛCDM avec rétroaction) | 5 | −5 962,8 | −5 066,2 | 0,016 | 0,047 | 4 |

| Comparaison | Δ(−2 ln Z) | Intervalle à 95 % (bootstrap sur les galaxies) | Galaxies qui préfèrent le second |
| :--- | --: | :-: | --: |
| DC14 face à μ₂D | −1 005,6 | [−1 549 ; −541] | 11 sur 62 |
| NFW face à McGaugh | −297,3 | [−773 ; +242] | 17 sur 62 |
| μ₂D face à McGaugh | +21,0 | [−18 ; +60] | 28 sur 62 |

Un Δ négatif signifie que le premier modèle est préféré. Sous la règle M2a, DC14 l'emporte sur μ₂D de 992,0 (intervalle [−1 510 ; −555], 10 galaxies pour μ₂D).

**Sensibilité** (exploratoire, ajoutée après le premier passage). Avec la même σ_int pour tous les modèles, DC14 bat μ₂D de 790 (σ_int = 0,033) à 1 390 (σ_int = 0,016). L'intervalle à 95 % reste sous 0 dans les deux cas.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| R1 | DC14 mieux que NFW de plus de 200 en −2 ln P | 783 | ✓ |
| R2 | μ₂D bat DC14 de plus de 10 en −2 ln Z | DC14 gagne de 1 006 | ✗ |
| R3 | 40 à 70 % des galaxies préfèrent μ₂D | 18 % | ✗ |
| R4 | NFW reste derrière McGaugh de plus de 100, intervalle au-dessus de 0 | NFW devant de 297, intervalle contenant 0 | ✗ |
| R5 | P < 2 % avec Q log-uniforme (10¹² M☉) | 0,46 % | ✓ |

**Lecture.**

- **Gemini avait raison sur l'objection 2.** Au tour 1, j'annonçais que les lois de type MOND l'emportaient « à armes égales » (+464 à +811). Une fois la distance, l'inclinaison et la concentration libérées avec leurs priors, cet avantage disparaît face à NFW et s'inverse nettement face à DC14.
- **La rétroaction change tout.** Avec elle (DC14) et des priors ΛCDM, les halos décrivent mieux 51 galaxies sur 62 que μ₂D. L'évidence bayésienne pénalise leurs deux paramètres de plus et les préfère quand même. Leurs ajustements restent dans les priors ΛCDM : seulement 4 galaxies sont à plus de 3σ, contre 8 à 9 pour les lois de type MOND. C'est la conclusion de Katz et al. (2017), retrouvée ici face à MOND.
- **μ₂D et McGaugh restent à égalité.**
- **Limites :**
  - MOND est pris sans effet de champ externe, et a₀ reste fixe ;
  - l'évidence vient de l'approximation de Laplace ;
  - DC14 est calibré sur un seul jeu de simulations, et il sort de son domaine pour quelques galaxies ;
  - les 62 galaxies viennent d'un seul catalogue.
- **Pour la VCG.** C'est le résultat le plus défavorable de cette série pour sa motivation galactique. Dans ce cadre, l'avantage d'économie des lois de type MOND sur les courbes de rotation ne résiste pas à des halos ΛCDM avec rétroaction. Ce n'est pas une réfutation : le CMB, les amas et Gaia DR4 restent les vrais juges. Mais l'argument « les galaxies préfèrent MOND » n'est plus disponible tel quel dans ce dépôt.

**Q qui varie (objection 3).** Probabilité P(ρ_Λ ≤ ρ_observé) pour des galaxies de 10¹² M☉, selon le prior sur Q dans la fenêtre 10⁻⁶ à 10⁻⁴ :

| Prior sur Q | P |
| :--- | --: |
| Q figé (tour 1) | 6,6 % |
| log-uniforme | 0,46 % |
| uniforme | 0,24 % |
| ∝ Q⁻⁴ (pente raide) | 47 % |

Avec un prior log-uniforme, notre Q lui-même tombe au 0,8ᵉ centile. L'argument de Weinberg ne tient donc que si Q ne varie pas, ou si son prior chute au moins comme Q⁻⁴. Gemini avait raison.

### Mises à jour, selon les règles écrites d'avance

- **R5.** P < 1 % : je baisse la sélection d'environnement de 30 % à **20 %**.
- **Question 2.** Ma règle avait un trou : elle ne prévoyait pas que DC14 gagne nettement. Lue à la lettre, elle donne « aucun changement ». J'applique au minimum sa branche « écart comblé » : famille hybride 15 → **12 %**, particule 75 → **78 %**.
- **Paris actuels.**
  - Matière noire : particule 78 %, famille hybride (celle de la VCG) 12 %, trous noirs primordiaux 5 %, MOND seul 5 %.
  - Énergie noire : constante 60 %, champ qui évolue 30 %, autre 10 % (la règle DESI reste en attente).
  - Petitesse de Λ par sélection d'environnement : 20 %.
- **Score cumulé :** 4 prédictions justes sur 11 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5).

