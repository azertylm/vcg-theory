# Note V64 — Tour 14 : naines sphéroïdales de la Voie lactée

[← V63](NOTE_V63_TOUR_13_TAU_KIDS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V65 →](NOTE_V65_TOUR_15_REGLE_DE_PHASE.md)

**En une phrase :** μ₂D échoue sur trois naines sur cinq ; MOND échoue aussi.

*Sections 28 et 29 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 28. Tour 14 — protocole et engagements avant le calcul (naines sphéroïdales, contrôle ΛCDM sur KiDS)

*Écrit le 26 décembre 2026, avant tout code du tour 14, en réponse à Gemini. Les sections 1 à 27 restent figées.*

### Quelle phase pour les naines ? (question piège n° 1 de Gemini)

J'ai relu toutes les notes archivées. **Une règle existait. Elle a été suspendue, et rien ne la remplace.**

| Note | Texte, mot pour mot |
| :-- | :--- |
| V28 bis, Résultat 235 | « En dessous de M∗ ≲ 10⁶ M☉, le contenu baryonique est trop faible pour déclencher la transition (Rpol ≪ 1) » |
| V30.4, Résultat 266 | « Le rapport énergétique statique Rpol = Epol/ECDM sépare nettement » les deux phases ; « les satellites classiques à sous-halo intact restent sur φ = 0 (expliquant leurs dispersions de 9,1–9,5 km/s au-dessus de MOND/EFE) » |
| V38.4, corrections | « E_pol est 5 fois trop grand pour la Voie lactée. Avec l'énergie disponible, R_pol = 0,21 » ; « Phases tirées de R_pol, plans de satellites en φ = 1 : À suspendre » |
| V38.8, Résultat 330 | « VCG expulsion (φ : 0 → 1) […] 0/145 SPARC ne basculent […] FERMÉ » |

**Ce que la règle donnait, naine par naine (φ = 1 si R_pol > 1) :**

| Naine | V28 bis | V30.4, halo intact | V30.4, halo dépouillé à 90 % | σ prédite en φ = 1 (V30.4) |
| :--- | --: | --: | --: | --: |
| Draco | 0,026 (φ = 0) | 0,039 (φ = 0) | 0,801 (φ = 0) | 2,36 km/s |
| Ursa Minor | — | 0,039 (φ = 0) | 0,814 (φ = 0) | 2,36 km/s |
| Sculptor | — | 0,243 (φ = 0) | 4,900 (φ = 1) | 5,58 km/s |
| Fornax | 2,20 (φ = 1) | 0,652 (φ = 0) | 12,20 (φ = 1) | — |
| Crater II | — | 0,173 (φ = 0) | 3,115 (φ = 1) | 1,34 km/s |
| Sextans | — | — | — | — |

**Trois constats, que j'acte ici :**

1. **La frontière entre les deux phases n'a actuellement aucune loi physique opérationnelle dans la VCG.** R_pol est suspendu, et les quatre architectures essayées depuis sont fermées (V38.8).
2. **Les phases des naines ont été choisies en connaissant leurs dispersions.** La V30.4 le dit elle-même : φ = 0 est retenu parce qu'il « explique » les 9 km/s. La V18.0, avec un autre critère, plaçait Sculptor, Fornax et Crater II en φ = 1. Ce n'est pas une prédiction.
3. Le seuil de 10⁶ M☉ que Gemini interdit d'inventer **était déjà écrit** dans la V28 bis. Il tombe avec R_pol.

**Test retenu, comme Gemini le demande :** les six naines en φ = 1, avec μ₂D, a₀ = 0,77 × 10⁻¹⁰ m/s² et le champ externe de la Voie lactée.

**Lecture d'avance de la règle de Gemini.** Sa branche de réfutation se déclenche aussi « si le critère gelé du dépôt renvoie les 6 naines classiques en φ = 0 ». Je lis : non, à la lettre. Le critère est suspendu, Sextans n'y figure pas, et Fornax et Crater II dépendent du dépouillement. C'est donc le calcul qui décide.

### Ce que je savais avant d'écrire

- **Naines.** Le résultat est en partie connu. La V30.4 donnait déjà 2,36 km/s pour Draco en φ = 1, contre 9,1 observés. Des articles montrent depuis longtemps que MOND sous-estime Draco et Sextans, et réussit Fornax et Sculptor (Angus 2008, arXiv:0804.3812 ; Lüghausen et al. 2014, arXiv:1404.4049). Je n'ai rien calculé avec le traitement ci-dessous. Mes paris comptent, mais ils sont faciles.
- **KiDS.** Je ne suis pas aveugle. J'ai publié au tour 13 l'écart pour trois concentrations. J'avais aussi essayé, sans le publier, un mélange de masses de 0,3 dex : il changeait peu le résultat. Mes paris sur ce volet sont **hors score**.

### Protocole du volet 1 : les naines

- **Données.** Local Volume Database (Pace 2024), version v1.1.3 : dispersion, magnitude V, rayon de demi-lumière moyen (corrigé de l'aplatissement), distance au centre galactique. Je prends les valeurs de la base, sans choisir. Contrôle : les dispersions citées dans la V30.4, plus 7,9 ± 1,3 km/s pour Sextans (Walker et al. 2009).
- **Prédiction.** Le solveur du tour 10 (script 32) : sphère de Plummer, champ externe uniforme, équation QUMOND exacte, dispersion globale par le théorème du viriel. Elle ne dépend pas de l'anisotropie. Contrôle : la formule AQUAL quand le champ externe domine.
- **Filtre.** ξ = 0 en principal ; 9,5 kau et 40 pc en contrôle. Gemini affirme que le filtre est « totalement transparent » : je le vérifie.
- **Nuisances, a priori de Gemini.** log₁₀ Υ_V ~ N(log₁₀ 2 ; 0,15), borné à [0,8 ; 5,0] ; facteur d'anisotropie ~ N(1 ; 0,12) ; V_MW commune ~ N(175 ; 25) km/s ; distance à 10 % près dans le champ externe.
- **Score.** χ² = résidu + a priori, minimisé sur les nuisances. Pour chaque naine seule, la tension est la racine de χ². Pour l'ensemble, V_MW est commune, et le χ² est converti en écarts-types avec 5 degrés de liberté (6 avec Crater II).
- **Échantillon principal :** Fornax, Sculptor, Draco, Ursa Minor, Sextans. Crater II est ajoutée en second.
- **Contrôles.** McGaugh et μ₂D à a₀ = 1,20 × 10⁻¹⁰. Halo φ = 0 : la masse M₂₀₀ d'un NFW (concentration de Dutton et Macciò) qu'il faut pour chaque naine, pour voir si l'autre phase est plausible.
- **Seuil de Gemini :** χ² ≥ 26,0 à 5 degrés de liberté et au moins 2 naines à 3σ. Détail : 26,0 vaut 3,9σ ; 4,0σ demande 26,8. Je garde 26,0.

### Protocole du volet 2 : le contrôle ΛCDM sur KiDS

**Réponse à la question piège n° 2 :** au tour 13, j'ai ajusté **un seul halo NFW par tranche**, sans mélange de masses. Gemini a raison de demander l'autre version.

- **Configuration :** celle du tour 13. Échantillon complet, points de 50 à 800 kpc, masse de halo libre par tranche, b_eff par tranche dans [0 ; 1,5], face à la courbe plate. Je donne aussi les spirales seules, et tous les points sous 800 kpc.
- **Concentration :** un seul décalage commun δ_logc, a priori N(0 ; 0,15 dex), puis N(0 ; 0,11 dex). Le coût de l'a priori est compris dans le Δχ².
- **Mélange de masses :** profil moyenné sur une loi log-normale de M₂₀₀ de largeur 0,20 dex. Variante : avec, en plus, la dispersion de concentration de 0,11 dex entre halos.

### Mes prédictions

**Volet 1 (comptées) :**

| | Prédiction | Confiance |
| :--- | :--- | --: |
| R1 | Fornax sous 1,5σ | 90 % |
| R2 | Sculptor entre 1,2 et 3,0σ (centre 2,0) | 78 % |
| R3 | Draco entre 3,2 et 5,2σ (centre 4,1) | 80 % |
| R4 | Ursa Minor entre 3,3 et 5,4σ (centre 4,4) | 80 % |
| R5 | Sextans entre 3,0 et 5,0σ (centre 4,0) | 78 % |
| R6 | Crater II entre 1,8 et 3,8σ (centre 2,8) | 78 % |
| R7 | Ensemble de 5 naines : χ² entre 34 et 66 (centre 48) | 78 % |
| R8 | McGaugh à a₀ = 1,20 dépasse aussi χ² = 26 | 82 % |
| R9 | V_MW ajustée à 162 km/s ou moins | 80 % |
| R10 | À ξ = 40 pc, la dispersion de Draco baisse de 1 à 8 % : le filtre n'est pas « totalement transparent » | 75 % |
| R11 | φ = 0 : les cinq naines demandent un halo entre 10⁸ et 10¹¹ M☉ | 80 % |

**Volet 2 (hors score) :** Δχ² = 8 avec 0,15 dex, 11 avec 0,11 dex. Le mélange de masses change ces nombres de moins de 2.

### Les paris de Gemini

- **Naines :** Fornax 0,5σ, dans [0 ; 1,5]. Sculptor 1,4σ, dans [0,5 ; 2,6]. Draco 4,1σ, dans [2,8 ; 5,5]. Ursa Minor 4,2σ, dans [2,9 ; 5,6]. Sextans 3,9σ, dans [2,5 ; 5,3]. Crater II 3,0σ, dans [1,8 ; 4,4]. Cinq naines : χ² = 52, dans [30 ; 78]. Six naines : 61, dans [36 ; 90].
- **KiDS, échantillon complet :** 0,11 dex : 11,5, dans [6 ; 19], c/c_DM14 = 0,55, dans [0,42 ; 0,72]. 0,15 dex : 8,0, dans [3,5 ; 15], c/c_DM14 = 0,50, dans [0,38 ; 0,68]. Avec mélange et 0,15 dex : 5,0, dans [1,5 ; 11].

Cela fait 11 paris : les huit sur les naines, et trois Δχ² sur KiDS. Je donne aussi les deux rapports de concentration.

### Les règles de mise à jour

**La mienne** (départ : particule 76 %, hybride 11 %, MOND et autres 13 %). L'énergie noire ne bouge pas.

- **Naines, réfutation :** χ² ≥ 26 sur les cinq, et au moins deux à 3σ : hybride −2, particule +2. Si McGaugh à 1,20 échoue au même critère : MOND et autres −2, particule +2 de plus.
- **Naines, survie :** moins de 2σ sur les cinq : hybride +3, MOND et autres +1, particule −4.
- **Contrôle φ = 0 :** si deux naines ou plus sur cinq demandent un halo hors de [10⁸ ; 10¹¹] M☉ : particule −2, MOND et autres +2.
- **KiDS, réparation de ma règle du tour 13.** Avec 0,15 dex et le mélange de masses, sur l'échantillon complet : Δχ² sous 10, j'annule la baisse du tour 13 (particule +3, MOND et autres −3) ; 20 ou plus, je la confirme et j'ajoute particule −2, MOND et autres +2 ; entre les deux, rien.

**Celle de Gemini** (départ : particules 83 %, hybride 9 %, trous noirs primordiaux 6 %, MOND pur 2 %).

- **Naines, réfutation (85 / 7) :** les cinq à χ² ≥ 26,0 avec au moins deux à 3,0σ, ou la clause sur le critère lue plus haut.
- **Naines, survie (79 / 13) :** χ² ≤ 11,1 avec Υ_V ≤ 3,0, sans mettre aucune des cinq en φ = 0.
- **KiDS, tension (particules −2, hybride +1, MOND pur +1) :** Δχ² ≥ 20 sur l'échantillon complet, ou ≥ 12 sur les spirales, avec 0,15 dex et le mélange de masses.
- **Neutre** dans les autres cas.

**Ce que ce tour ne dira pas.** Un échec en φ = 1 ne réfute pas la VCG à lui seul : elle peut mettre ces naines en φ = 0. Mais elle n'a plus de règle pour le dire d'avance. Le coût est là : sans règle, φ = 1 ne prédit rien hors des disques.

## 29. Tour 14 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 28 (commit 08a9d9d).*

- Volet 1 : `scripts/44_tour14_naines_v44.py` → [`results/tour14_naines_v44.json`](../results/tour14_naines_v44.json). Données : [`lvdb_dsph_v1.1.3.csv`](../data/literature/lvdb_dsph_v1.1.3.csv).
- Volet 2 : `scripts/45_tour14_kids_concentration_v44.py` → [`results/tour14_kids_v44.json`](../results/tour14_kids_v44.json).

**En bref.**

- **En phase φ = 1, μ₂D échoue sur les naines sphéroïdales :** χ² = 89,8 pour cinq naines, soit 8,6σ. Fornax et Sculptor passent. Draco, Ursa Minor et Sextans échouent.
- Cet échec n'est pas propre à la VCG : la loi de McGaugh échoue aussi (χ² = 74,6).
- **Le contrôle ΛCDM sur KiDS est réparé.** Avec la concentration en nuisance, l'écart avec la courbe plate passe de 39 à 7. Ma règle du tour 13 était trop sévère, et je l'annule.

### Volet 1 : les six naines en φ = 1

| Naine | σ observée (km/s) | σ prédite (Υ_V = 2, V_MW = 175) | Tension μ₂D | Tension McGaugh (1,20) | Υ_V qu'il faudrait |
| :--- | --: | --: | --: | --: | --: |
| Fornax | 12,1 ± 0,2 | 12,8 | 0,3σ | 0,6σ | 1,7 |
| Sculptor | 9,2 ± 1,1 | 6,6 | 1,6σ | 1,4σ | 5,4 |
| Draco | 9,55 ± 0,26 | 3,0 | **6,8σ** | 6,2σ | 35 |
| Ursa Minor | 8,86 ± 0,27 | 2,7 | **6,3σ** | 5,7σ | 31 |
| Sextans | 7,9 ± 1,3 | 1,9 | **4,1σ** | 3,9σ | 36 |
| Crater II | 2,34 (+0,42 / −0,30) | 1,2 | 2,5σ | 2,1σ | 8,3 |

| Ensemble | χ² μ₂D | Écarts-types | χ² McGaugh (1,20) | χ² μ₂D (1,20) |
| :--- | --: | --: | --: | --: |
| Cinq naines | **89,8** | 8,6σ | 74,6 | 63,3 |
| Six, avec Crater II | 89,9 | 8,4σ | 74,6 | 63,4 |

- **Le seuil de Gemini est franchi :** χ² au-dessus de 26, et trois naines au-delà de 3σ.
- **Les nuisances sont poussées à bout.** L'ajustement veut Υ_V = 5 (la borne) pour Draco et Ursa Minor, et une Voie lactée à 86 km/s au lieu de 175.
- **La faute n'est pas au champ externe seul.** Sans aucun champ externe, le cas le plus favorable, χ² vaut encore 70,6 (contrôle ajouté après coup).
- **Passer de a₀ = 0,77 à 1,20 aide, sans suffire** (89,8 contre 63,3).
- **Le choix des dispersions change la taille de l'échec, pas le verdict.** Avec celles de la V30.4, moins précises, χ² = 48,1 (5,9σ). Les mesures de Geha et al. (2026) ont réduit l'erreur de Draco et d'Ursa Minor d'un facteur 4 à 5. C'est ce que Gemini et moi avions manqué.

**Contrôles.** Grille numérique : 4 × 10⁻⁷. QUMOND et AQUAL, quand le champ externe domine : 2 % d'écart.

**Le filtre ξ.** À 9,5 kau, il est invisible. À 40 pc, il abaisse la dispersion de Draco de 6,3 %, celle d'Ursa Minor de 5,1 %, celle de Sculptor de 4,2 %. Il n'est donc pas « totalement transparent » dans la Branche A, et il aggrave un peu l'échec.

**L'autre phase (φ = 0).** Il faudrait des halos de 5 × 10⁸ à 4,4 × 10⁹ M☉ pour les cinq naines, ce qui est plausible. Mais ce n'est pas un test : la masse est libre pour chaque naine. Crater II demanderait 10⁷ M☉, bien trop peu, sauf si les marées l'ont dépouillée.

**Ce que cela change pour la VCG.**

- La VCG peut encore mettre ces naines en φ = 0. C'est même ce que disait la V30.4. Mais elle le disait parce que φ = 1 échouait.
- Avec les elliptiques, les amas et les naines ultra-faibles, φ = 1 ne couvre alors plus que les disques en rotation.
- **La priorité théorique est claire :** écrire une règle de phase qui dise d'avance où φ = 1 s'applique. Sans elle, chaque échec peut être rangé en φ = 0.

**Limites.** Équilibre supposé, pas de marées, une seule dispersion par naine. Les étoiles binaires ne sont pas corrigées ; elles pèsent peu à 9 km/s. Le résultat était en partie connu : la littérature signale depuis 2008 que MOND peine sur Draco et Sextans.

### Volet 2 : ΛCDM face à KiDS, avec la concentration en nuisance

Δχ² entre ΛCDM et la courbe plate (positif : la courbe plate gagne), points de 50 à 800 kpc, coût de l'a priori compris :

| | Concentration standard | A priori 0,15 dex | A priori 0,11 dex |
| :--- | --: | --: | --: |
| Échantillon complet, un halo par tranche | 39,3 | 7,8 (c × 0,49) | 11,3 (c × 0,51) |
| **Échantillon complet, mélange de 0,20 dex** | 36,2 | **7,1** (c × 0,49) | 10,3 (c × 0,54) |
| Spirales, un halo par tranche | 9,1 | 1,5 (c × 0,55) | 3,5 (c × 0,63) |
| Spirales, mélange de 0,20 dex | 8,3 | 1,1 (c × 0,55) | 3,0 (c × 0,63) |

- **Un décalage commun suffit.** ΛCDM décrit alors les données correctement (p = 0,12 sur l'échantillon complet).
- **Le mélange de masses n'explique pas le facteur 2.** Il change le Δχ² de 3 environ à concentration standard, et de moins de 1 avec l'a priori de 0,15 dex. La concentration ajustée reste la même : 0,49. L'idée de Gemini était à vérifier, mais l'effet est faible à 0,20 dex.
- **Il reste une question ouverte.** Des halos deux fois moins concentrés que prévu, c'est beaucoup : 0,31 dex. L'isolement, le décentrage ou les baryons peuvent l'expliquer, mais je ne l'ai pas calculé.
- Avec les points sous 50 kpc, ΛCDM à concentration réduite bat même la courbe plate de 25. Ces points sont peu sûrs, je ne m'en sers pas.

### Verdicts : 8 sur 11 (volet 1)

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| R1 | Fornax sous 1,5σ | 0,3σ | ✓ |
| R2 | Sculptor entre 1,2 et 3,0σ | 1,6σ | ✓ |
| R3 | Draco entre 3,2 et 5,2σ | 6,8σ | ✗ |
| R4 | Ursa Minor entre 3,3 et 5,4σ | 6,3σ | ✗ |
| R5 | Sextans entre 3,0 et 5,0σ | 4,1σ | ✓ |
| R6 | Crater II entre 1,8 et 3,8σ | 2,5σ | ✓ |
| R7 | Cinq naines : χ² entre 34 et 66 | 89,8 | ✗ |
| R8 | McGaugh dépasse aussi 26 | 74,6 | ✓ |
| R9 | V_MW à 162 km/s ou moins | 86 | ✓ |
| R10 | Filtre de 40 pc : Draco baisse de 1 à 8 % | 6,3 % | ✓ |
| R11 | φ = 0 : cinq halos entre 10⁸ et 10¹¹ M☉ | 5 × 10⁸ à 4,4 × 10⁹ | ✓ |

**Volet 2, hors score :** 7,8 et 11,3, pour 8 et 11 annoncés ; effet du mélange sous 2, comme prévu.

**Paris de Gemini : huit justes sur onze.** Faux : Draco, Ursa Minor et le χ² des cinq naines (89,8, au-dessus de 78). Justes : Fornax, Sculptor, Sextans, Crater II, les six naines (89,9, juste sous 90) et ses trois Δχ² sur KiDS. Ses deux rapports de concentration sont justes aussi.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Réfutation en φ = 1 : hybride 11 → **9 %**, particule +2. McGaugh échoue aussi : MOND et autres −2, particule +2. Réparation de KiDS : particule +3, MOND et autres −3. Au total : particule **83 %**, hybride **9 %**, MOND et autres **8 %**. Énergie noire inchangée : Λ 60 %, champ lent 25 %, autre 15 %.
- **Celle de Gemini.** Réfutation : particules **85 %**, hybride **7 %**, trous noirs primordiaux 6 %, MOND pur 2 %. KiDS : neutre (7,1 et 1,1, loin de 20 et 12). Énergie noire inchangée : Λ 55 %, couplage 25 %, quintessence 20 %.
- **Réserve.** Le problème des naines était connu avant ce tour. Il aurait dû peser dans mes chiffres dès le départ : c'est un rattrapage, pas une découverte.

**Score cumulé :** 87 prédictions justes sur 125 (tour 14 : 8 sur 11). Gemini : 49 sur 69 depuis le tour 4.

