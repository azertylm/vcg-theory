# Note V76 — Tour 26 : que prédit la VCG au bord de la bulle ?

[← V75](NOTE_V75_TOUR_25_VCG_REFUTABLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V77 →](NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md)

**En une phrase :** Le déclin de 18 % est abandonné ; à la place, une bosse et un creux de lentillage.

*Sections 54 et 55 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 54. Tour 26 — protocole et engagements avant le calcul (que prédit la VCG au bord de la bulle ?)

*Écrit le 27 décembre 2026, avant tout code du tour 26, avec la règle et les paris de Gemini. Les sections 1 à 53 restent figées.*

**La question.** Si la phase φ = 1 chasse la poussière, cette masse ne disparaît pas. Que devient alors le déclin de 18 %, et que voient les lentilles gravitationnelles ?

**Ce que je savais avant d'écrire.** J'ai déjà vu les profils de KiDS et de Li et al. (tours 21 et 22) : **ce test n'est pas aveugle.** Je viens de relire leurs erreurs. Je n'ai calculé aucun profil de bulle avec enveloppe.

### Deux rectifications sur mon message du tour 25

- **La conservation de la masse n'est pas une idée nouvelle ici.** La version D3 du tour 13 (section 26) la contenait déjà : la poussière s'accumule juste au bord, là où les deux vitesses sont égales. Elle donnait une baisse d'environ 27 %, pas 18 %.
- **Un modèle voisin a déjà été testé.** La matière noire superfluide a aussi un cœur de type MOND et un halo ordinaire autour. Mistele, McGaugh et Hossenfelder (arXiv:2303.08560) la trouvent en tension avec le lentillage de KiDS.

### La règle de Gemini, et mes corrections

- **Bord de la bulle :** là où la densité effective interne tombe à 50 fois la densité critique. R_b = (G M_bar a₀)^(1/4) / √(4πG ρ_seuil).
- **a₀ :** il prend 1,2 × 10⁻¹⁰ m/s², la valeur de MOND. La VCG utilise 0,77 × 10⁻¹⁰. **R_b passe de 290 à 260 kpc** pour M_bar = 6 × 10¹⁰ M☉.
- **Statut :** c'est un choix, pas une conséquence de l'action. Le seuil de 50 n'est pas dérivé. La densité utilisée est celle de la masse apparente, pas d'une matière réelle.
- **Paroi :** φ passe de 1 à 0 comme ½ [1 − tanh((r − R_b)/w)], avec w = 0,25 R_b. À 250 kpc, on est donc au milieu de la paroi, et V(250) n'est pas la vitesse plate.
- **Enveloppe :** entre R_b et 550–700 kpc. Dans nos halos, cela fait 3 r₂₀₀. Je prends R_out = 3 r₂₀₀, avec une densité en 1/r².
- **Reste interne :** 5 % de la poussière, entre 0,75 R_b et R_b.
- **Sa formule de la coquille est juste :** je l'ai refaite à la main.
- **Son argument contre la coquille mince vaut aussi pour l'enveloppe.** Une coquille s'étale des deux côtés, donc aussi vers l'intérieur. Rien n'explique encore ce qui retient la poussière dehors.

### Le modèle

- **Masse newtonienne :** M_N(r) = baryons + poussière déplacée. À chaque rayon, la poussière totale est conservée ; au-delà de R_out, elle vaut exactement celle du halo ΛCDM.
- **Gravité :** g = φ g_QUMOND(M_N, e) + (1 − φ) G M_N/r². Le champ externe n'agit que dans la bulle.
- **Halo d'origine :** celui des tours 21 à 25 (BMO, masses de Mandelbaum 2016).

**Les règles comparées, toutes avec masse conservée :**

| | Bord | Poussière chassée |
| :--- | :--- | :--- |
| A (officielle) | densité seuil | enveloppe en 1/r² jusqu'à 3 r₂₀₀ |
| B (D3, tour 13) | vitesses égales | coquille mince au bord |
| C | densité seuil | coquille mince au bord |
| D | densité seuil | enveloppe de densité uniforme |
| E | champ interne = champ externe | enveloppe jusqu'à 3 r₂₀₀, ou 1,5 R_b si c'est plus grand |
| F | densité seuil | perdue au-delà de 3 Mpc |

### Les calculs

1. **Galaxie de référence,** M_bar = 6 × 10¹⁰ M☉ : R_b, baisse de V entre 250 et 800 kpc, profil ΔΣ comparé à ΛCDM. Pour les paris 4, 5 et 7 de Gemini : e = 0,01.
2. **Critère d'abandon des 18 % (Gemini, accepté) :** aucune règle ne donne entre 15 et 21 % pour e entre 0,001 et 0,01, avec au moins 8 points d'écart avec ΛCDM. Je balaie aussi le seuil de 20 à 100, pour voir si l'on peut obtenir 18 % en le choisissant exprès. Un tel réglage ne sauverait pas la prédiction.
3. **Données actuelles :** galaxies bleues de KiDS (Brouwer 2021, couleur puis forme, covariance publiée), et Li et al. (veto à 1 Mpc, bleues et rouges mélangées, rouges en φ = 0). 50 à 800 kpc, ΔΣ brut. Δχ² = χ²(VCG) − χ²(ΛCDM), avec les nuisances et a priori des tours 21, 22 et 25. Largeur de l'échantillon en masse : 0,2 dex.
4. **Version souple :** seuil libre de 20 à 100, paroi de 0,1 à 0,5 R_b, R_out de 2,5 à 3,5 r₂₀₀, reste de 0 à 10 %.
5. **Balayage de R_b** de 100 à 1 600 kpc : quel rayon les données acceptent-elles ?
6. **Puissance en 2035 :** le calcul du tour 25, avec cette nouvelle bulle.
7. **Énergie :** coût newtonien du déplacement, comparé à l'énergie de liaison du halo.

### Mes prédictions (estimées à la main)

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Règle A, e = 0,0001 : baisse entre 28 et 42 % | 70 % |
| U2 | Règle A : jamais entre 15 et 21 % pour e de 0,001 à 0,01 | 80 % |
| U3 | De ρ_seuil = 20 à 100, la baisse varie de plus de 20 points | 75 % |
| U4 | Creux de ΔΣ sous 0,45 fois ΛCDM | 70 % |
| U5 | Rebond supérieur à 0,55 | 65 % |
| U6 | V rejoint ΛCDM à 10 % près entre 480 et 620 kpc | 70 % |
| U7 | Li et al. : Δχ² entre 0 et +6 | 70 % |
| U8 | KiDS bleues (couleur) : Δχ² entre +6 et +20 | 65 % |
| U9 | Puissance 2035, signature 1, ΛCDM vrai : plus de 9σ | 70 % |
| U10 | Même chose, version souple : plus de 6σ | 60 % |
| U11 | Règle B : \|Δχ²\| < 4 sur les deux jeux, donc indiscernable de ΛCDM | 75 % |
| U12 | Énergie du déplacement entre 25 et 60 % de l'énergie de liaison | 60 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | R_b pour 6 × 10¹⁰ M☉ | [210 ; 420] kpc |
| 2 | Baisse de V, e = 0,0001 | [24 ; 40] % |
| 3 | Baisse de V, e = 0,01 | [23 ; 38] % |
| 4 | Rebond de ΔΣ/ΔΣ_ΛCDM | [0,20 ; 0,55] |
| 5 | Rayon où V rejoint ΛCDM à 10 % près | [500 ; 950] kpc |
| 6 | Δχ² sur Li et al. | [+1,5 ; +14] |
| 7 | Creux de ΔΣ/ΔΣ_ΛCDM, entre 0,8 et 1,5 R_b | [0,45 ; 0,80] |
| 8 | Puissance 2035, signature 1, ΛCDM vrai | [4,5 ; 9,0]σ |

Le pari 1 découle presque de sa formule : il ne prend guère de risque.

### Mises à jour prévues (ma part de l'hybride, 6,5 % aujourd'hui)

| Cas | Condition | Hybride |
| :--- | :--- | --: |
| 1 | Règle A rejetée : Δχ² ≥ 25 sur KiDS (couleur) ou sur Li et al. | 5,0 % |
| 2 | Règle A défavorisée : Δχ² de 9 à 25 sur l'un des deux | 5,5 % |
| 3 | \|Δχ²\| < 9 sur les deux | 6,5 % |
| 4 | Règle A préférée : Δχ² ≤ −9 sur l'un des deux, et négatif sur l'autre | 8,0 % |

Ce que perd l'hybride va aux particules. Si la règle B passe parce qu'elle se confond avec ΛCDM, ce n'est pas un soutien.

**Ce que ce tour ne dira pas.** Il teste une règle choisie par Gemini, pas une prédiction tirée de l'action. Si elle échoue, une autre règle pourrait passer. Mais une théorie qui change de règle après chaque échec ne prédit rien.

## 55. Tour 26 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 54 (commit 15da862).*

- `scripts/74_tour26_bulle_v44.py` → [`results/tour26_bulle_v44.json`](../results/tour26_bulle_v44.json) et [`results/tour26_controles_v44.json`](../results/tour26_controles_v44.json).
- `scripts/75_tour26_controles_v44.py` → [`results/tour26_controles_apres_coup_v44.json`](../results/tour26_controles_apres_coup_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **Le déclin de 18 % est abandonné,** selon le critère fixé d'avance. Avec la règle de Gemini, la baisse est de 38 %. Aucune des six règles testées ne donne 18 %.
- **À sa place, une signature plus nette :** une bosse de 49 % puis un creux de 49 % dans le lentillage, vers 290 et 420 kpc.
- **Les données actuelles ne la voient pas et ne l'excluent pas** (Δχ² de +0,4 à +3,3).
- **Vers 2035, elle serait réfutable : 6,4σ si ΛCDM est vrai.** Mais seulement si la règle est figée. Avec quatre réglages libres, il ne reste que 2,2σ.

### Le déclin entre 250 et 800 kpc

Galaxie de référence : 6 × 10¹⁰ M☉ de baryons, halo de 0,93 × 10¹² M☉. ΛCDM donne 34 %.

| Règle | Rayon de la bulle (e = 0,01) | Baisse, e = 0,001 | Baisse, e = 0,01 |
| :--- | --: | --: | --: |
| A. Densité seuil, enveloppe | 260 kpc | 38 % | 38 % |
| B. Vitesses égales, coquille (D3) | pas de bulle | 34 % | 34 % |
| C. Densité seuil, coquille | 260 kpc | 38 % | 38 % |
| D. Densité seuil, enveloppe uniforme | 260 kpc | 38 % | 38 % |
| E. Champ interne = externe | 709 kpc | 2 % | 8 % |
| F. Densité seuil, poussière perdue | 260 kpc | 64 % | 64 % |

- **Gemini avait raison sur le champ externe :** avec un retour à Newton dehors, il ne compte presque plus.
- **On peut retrouver 18 % en choisissant le seuil exprès** (88 fois la densité critique ; de 84 à 92 pour rester entre 15 et 21 %). De 20 à 100, la baisse va de 44 à 11 %. Un nombre qu'on obtient en réglant un bouton n'est pas une prédiction.
- **Elle dépend aussi du halo** * : 48 % ou 27 % si sa masse change de 0,2 dex.
- **La règle B ne forme pas de bulle** pour cette galaxie : au-delà de 5 kpc, la masse apparente de μ₂D y dépasse partout celle du halo.

Les lignes marquées * sont des contrôles ajoutés après coup.

### La signature : une bosse, puis un creux

Rapport entre le lentillage de la règle A et celui de ΛCDM * :

| | Règle A | Enveloppe uniforme (D) |
| :--- | --: | --: |
| Bosse | × 1,49 vers 287 kpc | × 1,50 vers 237 kpc |
| Creux | × 0,51 vers 418 kpc | × 0,33 vers 444 kpc |
| Retour à 5 % près | 601 kpc | 605 kpc |

Gemini avait prévu le creux et le retour, pas la bosse. Elle vient de la paroi : la masse apparente y disparaît, ce qui compte comme une densité négative.

### Face aux données actuelles

Δχ² = VCG − ΛCDM. Positif : ΛCDM fait mieux.

| | KiDS bleues, couleur | KiDS bleues, forme | Li et al. |
| :--- | --: | --: | --: |
| A. Densité seuil, enveloppe | +3,3 | +0,4 | +1,5 |
| B. Vitesses égales, coquille (D3) | −6,4 | −5,8 | −3,7 |
| C. Densité seuil, coquille | +4,5 | +2,3 | +0,2 |
| D. Densité seuil, enveloppe uniforme | +6,1 | +3,3 | +1,7 |
| E. Champ interne = externe | −1,7 | −4,6 | −0,1 |
| F. Densité seuil, poussière perdue | +6,5 | +3,7 | +1,5 |
| A souple (quatre réglages libres) | −3,6 | −4,9 | −3,4 |

- **Aucun écart ne dépasse 6,5.** Rien n'est rejeté, rien n'est soutenu.
- **Le rayon de la bulle reste inconnu :** de 100 à 1 600 kpc, Δχ² ne va que de −4,9 à +2,2.
- **La règle B semble un peu meilleure que ΛCDM.** Ce n'est pas un soutien : sur KiDS, elle évite surtout la faible concentration demandée au halo (2,2σ), un problème connu depuis le tour 14, et elle a un réglage de plus.

### Puissance vers 2035, signature 1 (bleues seules)

| | Plancher 5 % | Plancher 10 % |
| :--- | --: | --: |
| ΛCDM vrai : règle A rejetée | 6,4σ | 4,8σ |
| Règle A vraie : ΛCDM rejeté | 7,2σ | 5,5σ |
| ΛCDM vrai : règle A souple rejetée | 2,2σ | 1,6σ |
| ΛCDM vrai : règle B rejetée | 0,9σ | – |

Si la règle A est vraie, MOND est aussi rejeté (6,5σ). Au tour 25, le modèle sans conservation de la masse plafonnait à 3,5σ.

**Quel réglage faut-il figer en premier ?** * Un seul libre à la fois, ΛCDM vrai :

| Réglage libre | Rejet |
| :--- | --: |
| Aucun | 6,4σ |
| Reste de poussière (0 à 10 %) | 5,8σ |
| Bord de l'enveloppe (2,5 à 3,5 r₂₀₀) | 5,0σ |
| Épaisseur de la paroi (0,1 à 0,5 R_b) | 4,7σ |
| Densité seuil (20 à 100) | 4,0σ |

**C'est le rayon de la bulle qu'il faut tirer de l'action en premier.** Le résultat dépend aussi de l'échantillon * : avec des lentilles plus variées en masse (0,3 dex au lieu de 0,2), le rejet tombe à 4,7σ.

### Le prix à payer

- **Masse déplacée :** 1,0 × 10¹² M☉.
- **Énergie :** 68 % de l'énergie de liaison du halo. Gemini écarte l'expulsion lointaine parce qu'elle coûterait trop cher (91 %). Mais son enveloppe en coûte déjà les trois quarts.
- **Ordre de grandeur** * : 5 × 10⁵⁹ erg, autant que toutes les supernovas de la galaxie (une de 10⁵¹ erg pour 100 M☉ d'étoiles), si toute leur énergie allait à la poussière.
- **Retour** * : sans rien pour la retenir, la poussière retomberait en 5 milliards d'années environ.

La note V38.4 trouvait déjà une énergie cinq fois trop faible pour chasser la poussière (non recalculé). **Ce problème reste entier.**

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| U1 | Baisse entre 28 et 42 % (e = 0,0001) | 38 % | ✓ |
| U2 | Jamais entre 15 et 21 % | 38 % partout | ✓ |
| U3 | Le seuil fait varier la baisse de plus de 20 points | 33 points | ✓ |
| U4 | Creux sous 0,45 | 0,58 | ✗ |
| U5 | Rebond supérieur à 0,55 | 0,42 | ✗ |
| U6 | V rejoint ΛCDM entre 480 et 620 kpc | 517 kpc | ✓ |
| U7 | Li et al. : Δχ² entre 0 et +6 | +1,5 | ✓ |
| U8 | KiDS bleues : Δχ² entre +6 et +20 | +3,3 | ✗ |
| U9 | Puissance 2035 : plus de 9σ | 6,4σ | ✗ |
| U10 | Version souple : plus de 6σ | 2,2σ | ✗ |
| U11 | Règle B : écart sous 4 sur les deux jeux | −6,4 et −3,7 | ✗ |
| U12 | Énergie entre 25 et 60 % de la liaison | 68 % | ✗ |

**5 justes sur 12 : un mauvais tour pour moi.** J'ai surestimé la profondeur du creux, donc aussi la puissance du test.

| | Pari de Gemini | Intervalle | Résultat | |
| :--- | :--- | :--- | --: | :--: |
| 1 | R_b | [210 ; 420] kpc | 260 kpc | ✓ |
| 2 | Baisse de V, e = 0,0001 | [24 ; 40] % | 38,4 % | ✓ |
| 3 | Baisse de V, e = 0,01 | [23 ; 38] % | 38,4 % | ✗ |
| 4 | Rebond | [0,20 ; 0,55] | 0,42 | ✓ |
| 5 | V rejoint ΛCDM | [500 ; 950] kpc | 517 kpc | ✓ |
| 6 | Δχ² sur Li et al. | [+1,5 ; +14] | +1,47 | ✗ |
| 7 | Creux entre 0,8 et 1,5 R_b | [0,45 ; 0,80] | 0,58 | ✓ |
| 8 | Puissance 2035 | [4,5 ; 9,0]σ | 6,4σ | ✓ |

**6 justes sur 8,** et ses deux erreurs sont de justesse. Sa valeur centrale pour 2035 (6,5σ) est presque exacte. Il avait donc raison : conserver la masse rend la VCG testable.

**Cumul depuis le début :** 187 prédictions justes sur 267 pour moi, 134 sur 172 pour Gemini.

### Mise à jour

**Cas 3 : |Δχ²| < 9 sur les deux jeux. L'hybride reste à 6,5 %.** Aucun partage ne change.

### Ce que je retiens

- **Le chiffre de 18 % ne doit plus être cité comme une prédiction de la VCG.** Le choix final revient à Valentin, l'auteur.
- **La VCG peut devenir réfutable, à une condition :** que le rayon de la bulle vienne de l'action, pas d'un seuil choisi.
- **Si le rayon reste libre, elle redevient presque invisible.** Et la règle B, où la masse apparente se raccorde exactement au halo, l'est tout à fait.

**Limites.** Règle choisie par Gemini, pas dérivée. Symétrie sphérique. Une bulle à l'équilibre, sans histoire ni retour de la poussière. Halo d'origine moyen, sans dispersion de sa masse à masse stellaire fixée. Données déjà vues. Le premier ajustement ne convergeait pas toujours : je l'ai refait avec 42 départs, et deux tirages différents donnent le même minimum (sauf pour la règle B, dont le bord saute ; j'y garde le meilleur de quatre tirages).

