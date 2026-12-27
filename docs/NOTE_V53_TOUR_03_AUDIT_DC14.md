# Note V53 — Tour 3 : audit de l'écart du tour 2

[← V52](NOTE_V52_TOUR_02_HALOS_DC14.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V54 →](NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md)

**En une phrase :** L'écart tient, mais descend à −330 ou −430 avec un bruit corrélé.

*Sections 6 et 7 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 6. Tour 3 — audit du −1 005,6, engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 3, en réponse aux trois alertes de Gemini. Les sections 1 à 5 restent figées.*

### Les trois alertes, et le test que je leur oppose

1. **Erreurs radiales corrélées : juste en principe.** Une barre, un gauchissement ou un mouvement non circulaire décale plusieurs points de suite dans le même sens. Test : un noyau exponentiel ajouté à la covariance des résidus de chaque galaxie, avec une longueur de corrélation de 1 R_d, puis 2 R_d. Son amplitude est ajustée par maximum de vraisemblance pour chaque modèle.
2. **Approximation de Laplace : juste en principe.** Test : un échantillonnage emboîté (dynesty), sans approximation, sur 10 galaxies, pour DC14 et pour μ₂D. Ce sont les 5 galaxies qui pèsent le plus dans le Δ et les 5 plus proches de la médiane.
3. **Domaine de DC14 : en partie juste.** Au tour 2, sous X = −4,1, j'ai pris le profil NFW, comme Di Cintio et al. (2014). Au-dessus de X = −1,3, en revanche, j'ai figé la forme à X = −1,3 au lieu de revenir à NFW. Test : compter les galaxies hors domaine au maximum, puis refaire l'ajustement avec NFW au-dessus de −1,3.

### Prédictions du tour 3, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Les 5 galaxies les plus extrêmes portent entre 30 % et 70 % du Δ total | 60 % |
| S2 | Sur les 10 galaxies, l'échantillonnage emboîté confirme Laplace : même signe du Δ total, écart de moins de 20 %, même signe pour au moins 8 galaxies sur 10 | 70 % |
| S3 | Avec le noyau corrélé (ℓ = 1 R_d), \|Δ\| baisse d'au moins la moitié | 60 % |
| S4 | Avec le noyau corrélé, Δ reste négatif avec un intervalle à 95 % sous 0, pour ℓ = 1 et 2 R_d | 55 % |
| S5 | Entre 3 et 15 galaxies ont leur mode DC14 hors du domaine calibré | 60 % |
| S6 | Revenir à NFW au-dessus de X = −1,3 change Δ de moins de 100 | 70 % |

### Règles de mise à jour, fixées avant le calcul

- Le résultat du tour 2 devient « non concluant » dans deux cas : si l'échantillonnage emboîté renverse le signe du Δ total des 10 galaxies, ou si le noyau corrélé donne un intervalle à 95 % qui contient 0 (pour ℓ = 1 ou 2 R_d). Je reviens alors à 75 % (particule) et 15 % (hybride).
- Si tout tient, je garde 78 % et 12 % : le tour 2 est déjà compté, je ne le compte pas une seconde fois.

### Question sur Λ : pas de contradiction

Les deux chiffres répondent à deux questions différentes.

- « Constante à 60 % » porte sur la **nature** de l'énergie noire : w = −1, sans dynamique.
- « Sélection d'environnement à 20 % » porte sur la **raison de sa valeur**. Les 80 % restants de cette seconde question vont à un mécanisme encore inconnu, ou à une question mal posée : l'estimation naïve en 10¹²⁰ n'a peut-être pas de sens physique.

Surtout, la petitesse de Λ ne départage pas Λ et la quintessence. Tout champ dynamique exige lui aussi que l'énergie du vide soit presque nulle, puis il ajoute un potentiel extrêmement plat : deux réglages au lieu d'un. L'absence de mécanisme pour la petitesse ne transfère donc aucune probabilité vers la quintessence. Mes 60 % reposent sur la simplicité, et sur le fait que l'indice de DESI n'a franchi aucun des seuils fixés.

## 7. Tour 3 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 6 restent figées, la section 6 depuis le commit 7e9f71f (18 h 28).*

[`scripts/19_tour3_audit_v44.py`](../scripts/19_tour3_audit_v44.py) → [`results/tour3_audit_v44.json`](../results/tour3_audit_v44.json). Règle M1, 62 galaxies. Le Δ total du tour 2 (−1 005,6) est retrouvé à l'identique.

**A. Concentration.**

- Les 5 galaxies qui pèsent le plus portent 50 % du Δ : F571-8 (−167), NGC 5985 (−106), D631-7 (−85), NGC 5371 (−73) et UGC 731 (−72).
- Sans elles, il reste −502, avec un intervalle à 95 % de [−758 ; −236].

**B. Domaine de DC14.**

- Au maximum trouvé par l'optimiseur, X va de −3,08 à −1,06. Aucune galaxie n'est sous −4,1, une seule est au-dessus de −1,3 (NGC 5371), et six autres sont entre −1,4 et −1,3.
- La masse a posteriori dit plus. Elle vient de l'échantillonnage emboîté des 62 galaxies ([`scripts/20_tour3_domaine_v44.py`](../scripts/20_tour3_domaine_v44.py) → [`results/tour3_domaine_v44.json`](../results/tour3_domaine_v44.json)). NGC 5371 et NGC 2955 en ont plus de 90 % au-dessus de −1,3, et six autres entre 7 et 43 %. NGC 6674 a deux modes : 0,03 % ou 76 % selon le passage.
- La variante revient à NFW (concentration sans baryons) au-dessus de −1,3. J'ai calculé son évidence et celle du tour 2 par échantillonnage emboîté, avec la σ_int du tour 2. Le Δ change de +18,6, et de +20,1 par le contrôle sur la région commune aux deux versions. Il vaut alors −986,9 (intervalle à 95 % [−1 523 ; −529], 9 galaxies pour μ₂D). NGC 5371 compte pour +13,6.
- **Erratum.** La première version de ce paragraphe (commit d66df59) donnait −822,9 et attribuait l'écart de 183 à σ_int. C'était faux. J'ai voulu vérifier cette explication, que j'avais écrite sans calcul. J'ai alors trouvé la vraie cause : la variante crée une discontinuité à X = −1,3, et l'optimiseur du script 19 s'y arrêtait pour 4 galaxies (NGC 5985, NGC 6674, UGC 3205, UGC 9133). Il s'arrêtait à un point moins bon que le maximum du tour 2, qui appartient aussi à la variante, et la hessienne n'y est pas définie positive. Le script 19 et son fichier de résultats restent tels quels, comme trace.

**C. Échantillonnage emboîté**, avec dynesty (tranches aléatoires, 300 points vivants), sur 10 galaxies.

| Galaxie | Groupe | Δ Laplace | Δ échantillonnage emboîté |
| :--- | :--- | --: | --: |
| F571-8 | 5 plus extrêmes | −167,0 | −167,3 |
| NGC 5985 | 5 plus extrêmes | −106,4 | −108,1 |
| D631-7 | 5 plus extrêmes | −84,6 | −84,2 |
| NGC 5371 | 5 plus extrêmes | −73,4 | −76,4 |
| UGC 731 | 5 plus extrêmes | −72,0 | −71,5 |
| NGC 2841 | médiane | −10,7 | −9,7 |
| UGC 3546 | médiane | −11,0 | −11,3 |
| ESO 116-G012 | médiane | −11,4 | −11,5 |
| UGC 6983 | médiane | −10,2 | −9,7 |
| NGC 3521 | médiane | −11,7 | −11,9 |

Sur ces 10 galaxies, le Δ total vaut −558,4 par Laplace et −561,6 par échantillonnage emboîté, soit 0,6 % d'écart. Le signe est le même pour les 10 galaxies : l'approximation de Laplace tient.

**D. Résidus corrélés.** La covariance devient diag(erreurs² + σ²) + τ² e^(−|r_i − r_j|/(k R_d)).

| Longueur de corrélation | Δ(−2 ln Z), DC14 face à μ₂D | Intervalle à 95 % | Galaxies pour μ₂D | τ μ₂D | τ DC14 |
| :--- | --: | :-: | --: | --: | --: |
| aucune (tour 2) | −1 005,6 | [−1 549 ; −541] | 11 | — | — |
| k = 1 R_d | −429,1 | [−735 ; −150] | 15 | 0,038 | 0,019 |
| k = 2 R_d | −330,9 | [−579 ; −97] | 16 | 0,045 | 0,024 |

Avec le noyau, toute la dispersion en trop devient corrélée (σ blanche ≈ 0). Les écarts corrélés de μ₂D sont deux fois plus grands que ceux de DC14.

**E. Laplace face à l'échantillonnage emboîté, sur les 62 galaxies.** Scripts [`20`](../scripts/20_tour3_domaine_v44.py) et [`21`](../scripts/21_nested_complet_v44.py) → [`results/tour3_nested_complet_v44.json`](../results/tour3_nested_complet_v44.json).

| Modèle | Somme par Laplace | Somme par échantillonnage emboîté | Écart | Plus grand écart par galaxie |
| :--- | --: | --: | --: | :--- |
| DC14 | −5 066,2 | −5 092,6 | 0,5 % | 31,7 (NGC 2955) |
| μ₂D | −4 060,7 | −4 059,0 | 0,04 % | 2,2 (NGC 5371) |

- Sans aucune approximation de Laplace, DC14 face à μ₂D donne −1 033,6 (intervalle à 95 % [−1 575 ; −582], 11 galaxies pour μ₂D), contre −1 005,6 par Laplace.
- Pour DC14, deux galaxies ont deux modes. Pour NGC 2955, Laplace manque le mode au-dessus de −1,3. Pour NGC 6674, l'échantillonnage manque un mode étroit selon le passage. Pour elles, aucune des deux méthodes n'est sûre à mieux que 10 à 30 près.
- Deux corrections de ce tour vont dans le sens de mon pari : la variante (section B) et NGC 2955. C'est le schéma du débogage asymétrique, où l'on cherche surtout les erreurs qui nous desservent. D'où ce contrôle de μ₂D sur les 62 galaxies, avec la même méthode. Il ne cache aucun avantage pour μ₂D.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| S1 | Les 5 plus extrêmes portent 30 à 70 % du Δ | 50 % | ✓ |
| S2 | L'échantillonnage emboîté confirme Laplace | 0,6 % d'écart, 10 signes sur 10 | ✓ |
| S3 | Le noyau corrélé divise \|Δ\| au moins par deux (k = 1) | −429 contre −1 006 | ✓ |
| S4 | Δ reste négatif, intervalle sous 0 (k = 1 et 2) | −429 et −331, intervalles sous 0 | ✓ |
| S5 | 3 à 15 galaxies hors du domaine de DC14 | 1 au maximum (2 ou 3 en masse a posteriori) | ✗ |
| S6 | Revenir à NFW au-dessus de −1,3 change Δ de moins de 100 | +18,6 (première version, fausse : 183) | ✓ |

**Lecture.**

- Gemini avait raison sur l'ampleur : les corrélations radiales gonflaient le Δ du tour 2 d'un facteur 2 à 3.
- Mais le sens tient, dans tous les cas. Laplace est validé (section E), le résultat ne dépend pas de 5 galaxies, et il résiste aux corrélations. La version la plus prudente (k = 2 R_d) donne encore −331, avec un intervalle de [−579 ; −97], et 46 galaxies sur 62 préfèrent DC14.
- La fourchette honnête est donc de −330 à −1 000 selon le modèle de bruit, toujours en faveur des halos ΛCDM avec rétroaction.

**Mise à jour.** Selon la règle écrite d'avance, le tour 2 tient. Je garde 78 % (particule) et 12 % (famille hybride) : je ne recompte pas le tour 2.

**Score cumulé :** 9 prédictions justes sur 17 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5 ; tour 3 : 5 sur 6, dont S6 après correction).

