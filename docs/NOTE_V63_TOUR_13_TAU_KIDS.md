# Note V63 — Tour 13 : profondeur optique τ et lentillage KiDS

[← V62](NOTE_V62_TOUR_12_NEUTRINOS_AL_W0WA.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V64 →](NOTE_V64_TOUR_14_NAINES_SPHEROIDALES.md)

**En une phrase :** Le déclin de 18 % n'est ni réfuté ni soutenu (1,5σ).

*Sections 26 et 27 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 26. Tour 13 — protocole et engagements avant le calcul (profondeur optique τ, lentillage KiDS)

*Écrit le 25 décembre 2026, avant tout code du tour 13, en réponse à Gemini. Les sections 1 à 25 restent figées.*

### Les deux questions

- **Volet A.** La préférence pour c₂ > 0 survit-elle sans la polarisation du CMB à grande échelle, la seule donnée qui fixe la profondeur optique τ ?
- **Volet B.** Le déclin de 18 % du lentillage annoncé par la VCG est-il réfuté par les données publiques de KiDS ?

### D'où viennent les 18 % (question piège n° 2 de Gemini)

J'ai cherché l'origine du chiffre dans toutes les notes archivées.

- **Source.** Note V35.1, Résultat 271 : « déclin de −18 % du lentillage faible entre 250 et 800 kpc sur spirales strictement isolées (R_match ≈ 285 kpc) ». Ni calcul ni formule. Il renvoie au Résultat 246 de la note V29.1, **qui n'est pas dans le dépôt**.
- **Grandeur.** La V35.1 l'oppose à MOND « plat (±3 %) ». Seule la vitesse circulaire V_c est plate en MOND, pas ΔΣ. Le README parle aussi de « lensing velocities ». **Le chiffre porte donc sur V_c**, soit −33 % sur V_c² et sur R·ΔΣ.
- **Cause physique.** Ni l'effet de champ externe, ni la dilution. C'est le bord de la bulle φ = 1 : au-delà, la phase φ = 0 reprend.
- **Statut.** La note V38.4 demande de suspendre cette prédiction, car la bulle ne s'ouvre pas toute seule. La synthèse V38.3 la garde. Je teste donc une prédiction que le programme a lui-même mise en doute.

**Je teste trois versions :**

| | Version | Contenu |
| :-- | :-- | :--- |
| D1 | littérale, **officielle** | V_c suit μ₂D jusqu'à 250 kpc, puis baisse en loi de puissance, de 18 % à 800 kpc |
| D2 | faible | la baisse de 18 % porte sur V_c², soit −9,4 % sur V_c |
| D3 | physique | φ = 1 suit μ₂D et la poussière chassée est conservée. Au-delà de la bulle, la masse vue est donc celle du halo ΛCDM d'origine. Le bord R_b est le rayon où V_c est continue |

D3 est ma dérivation, pas une formule des notes. Elle a une conséquence nette : au-delà de R_b, la VCG et ΛCDM prédisent **la même courbe**.

### Ce que je savais avant d'écrire

- **Volet A.** Publié : sans polarisation à grande échelle, τ = 0,090 ± 0,012 (arXiv:2504.16932) ou 0,0905 ± 0,0096 (arXiv:2607.27410) en ΛCDM, et la préférence pour une énergie noire variable passe d'environ 3σ à 1,5σ (arXiv:2504.16932).
- **Volet B : je ne suis pas aveugle.** En cherchant le format des données, j'ai affiché la table des vitesses de Mistele et al. (2024). J'ai vu les valeurs avant d'écrire ces lignes. Mes choix d'analyse ont donc pu être influencés. En conséquence : mes paris du volet B **ne comptent pas dans mon score**, et je publie toutes les variantes prévues ci-dessous, favorables ou non. Gemini a écrit ses paris et son seuil avant.

### Protocole du volet A

- **Données P′ :** celles de P (section 22), sans le bas multipôle EE (SRoll2). Le bas multipôle TT reste. Σm_ν ≥ 0, trois espèces de même masse.
- **A priori :** τ uniforme entre 0,01 et 0,15 ; variante avec un plancher à 0,04 (z_reio ≈ 6).
- **Modèles :** ΛCDM, c₂, A_L (variante a), w₀wₐ, comme au tour 12.
- **Émulateurs :** nouveaux calculs exacts, car les anciens s'arrêtent à τ = 0,096. Contrôle : avec EE, je dois retrouver les gains du tour 12.
- **Je publie, comme demandé :** (a) le Δχ² entre c₂ ≥ 0 et c₂ = 0, recalculé exactement ; (b) τ en ΛCDM et avec c₂ libre ; (c) l'effet du plancher sur τ.
- **Contrôle du biais de troncature.** Gemini a raison : une demi-gaussienne centrée sur 0 donne moyenne / écart-type = 1,32, et une loi plate 1,73. Je refais la chaîne sur des données synthétiques sans bruit où c₂ = 0 est vrai. Ce sera la valeur de référence.
- **Supernovas** (DES-Dovekie) en complément, pour réparer le défaut de ma règle du tour 12.

### Protocole du volet B

- **Données.** Vitesses circulaires de Mistele et al. (2024, ApJL 969, L3), table publiée, copie du dépôt robertmonjo/weak_lensing_flat_rotation. Quatre tranches de masse baryonique. Isolement : 4 Mpc/h₇₀. **Échantillon officiel : les spirales (LTG)**, car la prédiction porte sur elles. L'échantillon complet est donné en complément.
- **Rayons.** Les points jusqu'à 800 kpc ; variante jusqu'à 1 Mpc. L'isolement n'est garanti que jusqu'à 300 kpc environ.
- **Covariance.** La matrice officielle n'est fournie que sur demande. Je la reconstruis : ΔΣ non corrélé d'une tranche à l'autre, comme chez les auteurs, propagé par leur formule de déprojection et calé sur leurs erreurs publiées. L'erreur systématique est ajoutée, supposée entièrement corrélée dans une tranche de masse ; variante : non corrélée.
- **Terme à deux halos.** P(k) linéaire de Planck 2018 à z = 0,2, sans exclusion, multiplié par un biais b_eff. Je publie b_eff = 0 ; 1,0 ; libre dans [0 ; 1,5], commun ou par tranche ; et les valeurs de Mistele et al. (0,30 ; 0,57 ; 0,95 ; 1,25). Je donne toujours le b_eff ajusté.
- **Normalisation.** Deux versions : amplitude libre par tranche (la mienne, qui ne teste que la forme) ; décalage commun de masse baryonique, a priori gaussien de 0,10 dex, variante 0,15 dex (celle de Gemini).
- **Mesure de la tension.** Je multiplie le déclin de D1 par une force s : s = 1 est la VCG, s = 0 est une courbe plate. La tension est la racine de χ²(s = 1) − χ²(s ajusté), à un degré de liberté. Seuil de réfutation : 3,0σ. Je donne aussi l'erreur sur s, qui dit si le test **pouvait** réfuter la prédiction.
- **Contrôles.** Une courbe plate (μ₂D sans bord), et ΛCDM (halos de Moster 2013 et de Dutton et Macciò 2014, masse libre à 0,2 dex près). Recoupement : profils de Brouwer et al. (2021) par tranche de masse, isolement à 3 Mpc/h₇₀, erreurs diagonales, copie du dépôt Zenodo 24202463.
- Ce test n'entre pas dans l'amendement B : il n'utilise aucun profil baryonique et ne choisit pas la loi du Selle 1.

### Mes prédictions

**Volet A (comptées dans le score) :**

| | Prédiction | Confiance |
| :--- | :--- | --: |
| O1 | ΛCDM, P′ : τ moyen entre 0,082 et 0,104 (centre 0,092) | 88 % |
| O2 | c₂ ≥ 0, P′ : τ moyen entre 0,045 et 0,078 (centre 0,060) | 78 % |
| O3 | c₂ ≥ 0, P′ : moyenne / écart-type entre 1,2 et 1,9 (centre 1,5) | 78 % |
| O4 | Δχ²(c₂) dans P′ sous 1,5 (centre 0,3) | 85 % |
| O5 | Δχ²(w₀wₐ contre ΛCDM) dans P′ entre 1,5 et 5,5 (centre 3,2) | 78 % |
| O6 | A_L (variante a) : gain dans P′ sous 1,5 | 80 % |
| O7 | Pente de la crête dτ/dc₂ entre −9 et −5 (centre −7) | 75 % |
| O8 | P′ + supernovas : w₀wₐ gagne entre 3,5 et 10 sur ΛCDM (centre 6,5) | 75 % |
| O9 | Le plancher τ ≥ 0,04 déplace moyenne / écart-type de c₂ de moins de 0,35 | 75 % |
| O10 | ΛCDM, P′ : borne à 95 % sur Σm_ν entre 0,10 et 0,18 eV (centre 0,13) | 75 % |
| O11 | Avec EE, les gains de c₂ et de w₀wₐ du tour 12 sont retrouvés à 0,3 près | 85 % |
| O12 | Données synthétiques où c₂ = 0 : moyenne / écart-type entre 1,2 et 1,8 dans P′ | 80 % |

**Volet B (non aveugles, hors score) :** spirales, amplitude libre, b_eff = 0 : D1 à 2,0σ, dans [1,0 ; 3,0]. Avec b_eff libre par tranche : 0,7σ, dans [0 ; 1,6]. Échantillon complet : 3,8σ sans deux halos, 1,5σ avec. Je m'attends donc à un test trop faible pour conclure sur les spirales.

### Les paris de Gemini

- **A.** τ en ΛCDM : 0,088, dans [0,072 ; 0,106]. τ avec c₂ ≥ 0 : 0,066, dans [0,045 ; 0,090]. Préférence pour c₂ : 1,2σ, dans [0,5 ; 1,8]. Δχ²(c₂) : 0,8, dans [0,0 ; 2,4]. Δχ²(w₀wₐ contre ΛCDM) : 5,5, dans [3,0 ; 8,5].
- **B.** D1 sans deux halos : 2,8σ, dans [1,8 ; 4,2]. Avec b_eff dans [0 ; 1,5] : 2,1σ, dans [1,1 ; 3,4].

**Ses affirmations chiffrées, que je vérifierai aussi :** la crête 2Δτ ≈ 14 c₂ ; ΔΣ à deux halos, pour b_eff = 1, de 0,12 M☉/pc² à 250 kpc et 0,22 M☉/pc² à 800 kpc.

### Les règles de mise à jour

**La mienne** (départ : particule 79 %, hybride 11 % ; Λ 60 %, champ lent 25 %, autre 15 %).

- **A.** Si Δχ²(c₂) < 1,5 dans P′ :
  - et si w₀wₐ gagne moins de 4 dans P′ et moins de 6 avec les supernovas : Λ +5, champ lent −3, « autre » −2 ;
  - et si w₀wₐ gagne 6 ou plus dans P′, ou 9 ou plus avec les supernovas : champ lent +3, « autre » −3 ;
  - sinon : « autre » −2, Λ +2.
- **A.** Si Δχ²(c₂) ≥ 3 : « autre » +2, Λ −2.
- **B.** D1 réfutée à 3σ ou plus (spirales, amplitude libre, b_eff libre par tranche) : hybride −2, particule +2. D1 sous 1,5σ, meilleure que la courbe plate d'au moins 4 en χ², sans que b_eff touche sa borne : hybride +2, particule −2.
- **B, règle symétrique.** Si le contrôle ΛCDM, avec b_eff libre dans [0 ; 1,5] par tranche, est rejeté à p < 0,0027 sur l'échantillon complet : particule −3, MOND et autres +3.

**Celle de Gemini** (départ : particules 83 %, hybride 9 %, trous noirs primordiaux 6 %, MOND pur 2 % ; Λ 55 %, couplage 25 %, quintessence 20 %).

- **A, hausse de Λ (61 / 22 / 17) :** Δχ²(c₂) < 1,5 et Δχ²(w₀wₐ) < 2,5 dans P′.
- **A, baisse de Λ (52 / 27 / 21), et hybride −1 (84 / 8) :** Δχ²(c₂) < 1,5 et Δχ²(w₀wₐ) ≥ 6,0.
- **B, réfutation (hybride −2, particules +2) :** D1 exclue à 3,0σ ou plus, avec b_eff libre dans [0 ; 1,5] et la normalisation baryonique libre dans son incertitude.
- **B, survie avec avantage (hybride +3, particules −3) :** D1 sous 1,5σ, meilleure que la courbe plate d'au moins 4 en χ², sans coller à b_eff = 1,5.
- **Neutre** dans tous les autres cas.

**Ce que ce tour ne dira pas.** Le volet B teste le bord de la bulle, pas μ₂D. Une survie obtenue grâce au terme à deux halos ne serait pas un succès : elle dirait seulement que les données ne tranchent pas.

## 27. Tour 13 — résultats

*Calculé le 25 décembre 2026, après l'enregistrement de la section 26 (commit a453acd).*

- Volet A : 718 calculs exacts de CLASS (`scripts/41_tour13_entrainement_v44.py`), puis `scripts/43_tour13_tau_v44.py` → [`results/tour13_tau_v44.json`](../results/tour13_tau_v44.json).
- Volet B : `scripts/42_tour13_kids_v44.py` → [`results/tour13_kids_v44.json`](../results/tour13_kids_v44.json). Données : [`mistele2024_vc.csv`](../data/literature/mistele2024_vc.csv).

**En bref.**

- Sans la polarisation à grande échelle, la faible préférence pour c₂ **ne disparaît pas** dans P. Elle disparaît dans S. Elle reste trop petite pour compter (Δχ² = 2,3).
- Le déclin de 18 % n'est ni confirmé ni réfuté sur les spirales : 1,5σ. Le test était trop faible pour trancher. Une courbe plate décrit un peu mieux les données.
- Sur l'échantillon complet, dominé par les elliptiques aux grandes masses, ce déclin est exclu à plus de 4σ. Mais la prédiction ne porte pas sur elles.

### Volet A : le contrôle τ

**Validation.** Avec EE, je retrouve les gains du tour 12 à 0,1 près (c₂ : 3,07 contre 3,02 ; w₀wₐ : 5,23 contre 5,17). Sans EE, à Σm_ν = 0,06 eV et avec le lentillage ACT + SPT ajouté, τ = 0,089 ± 0,010 en ΛCDM, contre 0,0905 ± 0,0096 publié.

| Données, neutrinos | τ en ΛCDM | τ avec c₂ ≥ 0 | c₂ ≥ 0 (× 10⁻³) | Moyenne / écart-type | Δχ² exact |
| :--- | --: | --: | --: | --: | --: |
| P (avec EE), Σm_ν ≥ 0 | 0,060 ± 0,006 | 0,057 ± 0,006 | 3,87 ± 1,68 | 2,30 | 3,3 |
| **P′, Σm_ν ≥ 0** | **0,078 ± 0,015** | **0,061 ± 0,019** | **3,85 ± 1,79** | **2,15** | **2,3** |
| P′, Σm_ν = 0,06 eV | 0,081 ± 0,013 | 0,058 ± 0,017 | 3,43 ± 1,58 | 2,18 | 3,4 |
| S′, Σm_ν ≥ 0 | — | 0,077 ± 0,015 | 2,62 ± 1,50 | 1,75 | 0,6 (émulateur) |
| Données synthétiques où c₂ = 0 | — | 0,073 ± 0,020 | 2,12 ± 1,44 | **1,47** | — |

**Réponses aux trois demandes de Gemini :**

- **(a) Δχ² exact :** 2,3 dans P′. Le seuil d'un signal d'intérêt était 9 (section 22).
- **(b) τ :** 0,078 en ΛCDM, 0,061 avec c₂ libre.
- **(c) Plancher τ ≥ 0,04 :** moyenne / écart-type passe de 2,15 à 2,10, et Δχ² ne bouge pas.

**Son avertissement sur la troncature est juste, et utile.** Quand c₂ = 0 est vrai, la chaîne donne déjà 1,47. Il faut donc comparer 2,15 à 1,47, et non à 0.

**Mais c₂ n'est pas qu'une question de τ, et nous nous étions trompés tous les deux.**

- La crête 2Δτ ≈ 14 c₂ existe à Σm_ν fixé : pente −6,9, corrélation −0,64. Avec des neutrinos libres, elle se brouille : pente −3,3, corrélation −0,31.
- Le gain restant ne vient pas du lentillage reconstruit. À Σm_ν = 0,06 eV, 2,6 des 3,5 points viennent du CMB de Planck à petite échelle. τ ne peut pas les absorber. c₂ change aussi l'expansion, ce que la crête ignore.
- **Ce reste dépend de Planck PR4.** Dans S′, où Planck est coupé et complété par ACT et SPT, le gain tombe de 3,1 à 0,6. Là, c₂ était bien une question de τ.

**Énergie noire variable, dans P′ :** w₀wₐ gagne 4,5 sur ΛCDM, et 9,2 avec les supernovas. A_L gagne 1,3, avec τ collé à sa borne basse. La borne sur Σm_ν passe de 0,069 à 0,114 eV en ΛCDM.

### Volet B : la V38.3 face à KiDS

**Terme à deux halos.** Pour b_eff = 1, je trouve ΔΣ = 0,130 M☉/pc² à 250 kpc et 0,237 à 800 kpc. Gemini annonçait 0,12 et 0,22 : c'est juste à 8 % près.

**Tension de D1 (−18 % sur V_c), spirales isolées, R < 800 kpc :**

| Terme à deux halos | Amplitude libre par tranche | Décalage commun, a priori 0,10 dex | b_eff ajusté (amplitude libre) |
| :--- | --: | --: | :--- |
| b_eff = 0 | 2,5σ | 2,6σ | — |
| b_eff = 1 | 1,4σ | 1,5σ | — |
| b_eff commun dans [0 ; 1,5] | 1,2σ | **1,1σ** | 1,5 (borne) |
| b_eff par tranche dans [0 ; 1,5] | **1,5σ** | 1,5σ | 1,45 ; 0,48 ; 1,5 ; 1,5 |
| b_eff de Mistele et al. | 1,7σ | 1,8σ | 0,30 ; 0,57 ; 0,95 ; 1,25 |

- **Ni réfutée, ni soutenue.** La courbe plate fait mieux que D1 dans tous les cas, de 1,1 à 6,7 en χ². La survie s'obtient en poussant b_eff contre son plafond.
- **Le test ne pouvait pas réfuter D1.** L'erreur sur la force du déclin est de 0,50 dans la version officielle. Même des données parfaitement plates n'auraient donné que 2σ environ.
- **D2** (−18 % sur V_c²) : 0,9σ dans la version officielle.
- **Échantillon complet :** D1 à 4,5σ (b_eff libre) et 6,4σ (b_eff = 0). Elliptiques seules : 5,0σ. Profils de Brouwer et al. (isolement à 3 Mpc/h₇₀, erreurs diagonales) : 8,2σ. La VCG place les grandes elliptiques en phase φ = 0 : ces nombres ne testent pas sa bulle.

**D3, la version physique.**

- Pour la spirale de référence des notes (6,5 × 10¹⁰ M☉ de baryons) et un halo de 1,5 à 2,0 × 10¹² M☉, le bord tombe entre 223 et 394 kpc, et V_c baisse de 27 à 18 % entre 250 et 800 kpc. **Les « 285 kpc » et les « −18 % » des notes sont donc sans doute la chute ordinaire du halo ΛCDM**, vue au-delà de la bulle. La note d'origine manque, je ne peux pas le prouver.
- Avec les halos de Moster et al., le bord dépend beaucoup de la masse : 43, 151 et 1 090 kpc pour les trois premières tranches, et aucun bord pour la quatrième. Un déclin unique de 18 % n'est donc pas une prédiction générale.
- D3 est compatible avec les spirales (p = 0,08 à 0,18 selon b_eff).

### Le contrôle ΛCDM

Tel que je l'avais écrit, il échoue sur l'échantillon complet : p = 5 × 10⁻¹². **Mais ce résultat est fragile, et je le dis avant d'appliquer ma règle.** Contrôles ajoutés après coup :

- La courbe plate échoue aussi au même critère (p = 3 × 10⁻⁵), à cause des deux points sous 50 kpc. Mistele et al. les écartent de leurs vitesses moyennes. Sans eux, la courbe plate passe (p = 0,24).
- Avec des masses de halo entièrement libres, la courbe plate bat encore ΛCDM de 39 en χ² sur l'échantillon complet, et de 9 sur les spirales.
- **Tout dépend de la concentration des halos.** Si elle est réduite de 30 %, l'écart tombe à 16 et 2. Si elle est divisée par deux, à 4 et −2. Entre 50 et 300 kpc, là où l'isolement est sûr, l'écart est de 15 et 7 avec la concentration standard, et de 1 et −1 avec la moitié.
- Avec les points sous 50 kpc, c'est même ΛCDM à concentration réduite qui bat la courbe plate, de 4 à 27 sur l'échantillon complet.
- L'isolement n'est pas garanti au-delà de 300 kpc.

Je retrouve donc le résultat de Mistele et al. : les vitesses sont plates, et un halo standard a du mal. Ce n'est pas une réfutation de ΛCDM.

### Verdicts : 8 sur 12 (volet A)

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| O1 | τ en ΛCDM entre 0,082 et 0,104 | 0,078 | ✗ |
| O2 | τ avec c₂ ≥ 0 entre 0,045 et 0,078 | 0,061 | ✓ |
| O3 | Moyenne / écart-type entre 1,2 et 1,9 | 2,15 | ✗ |
| O4 | Δχ²(c₂) sous 1,5 | 2,3 | ✗ |
| O5 | Δχ²(w₀wₐ) entre 1,5 et 5,5 | 4,5 | ✓ |
| O6 | A_L : gain sous 1,5 | 1,3 | ✓ |
| O7 | Pente dτ/dc₂ entre −9 et −5 | −3,3 | ✗ |
| O8 | Avec supernovas, w₀wₐ gagne 3,5 à 10 | 9,2 | ✓ |
| O9 | Plancher sur τ : effet sous 0,35 | 0,05 | ✓ |
| O10 | Borne sur Σm_ν entre 0,10 et 0,18 eV | 0,114 | ✓ |
| O11 | Tour 12 retrouvé à 0,3 près | 0,06 au plus | ✓ |
| O12 | Données synthétiques : 1,2 à 1,8 | 1,47 | ✓ |

**Volet B, hors score.** Mes deux fourchettes sur les spirales tiennent. Celles sur l'échantillon complet étaient trop basses, alors que j'avais vu la table.

**Paris de Gemini : six justes sur sept.** Faux : la préférence à 1,2σ, dans [0,5 ; 1,8]. Son 2,1σ avec deux halos, dans [1,1 ; 3,4], est juste dans la version officielle (1,5σ) et manqué de peu avec un b_eff commun (1,07σ).

### Mises à jour, selon les règles écrites d'avance

- **La mienne, énergie noire :** Δχ²(c₂) = 2,3 tombe entre mes deux seuils (1,5 et 3). Rien ne bouge : Λ 60 %, champ lent 25 %, autre 15 %.
- **La mienne, matière noire.** D1 est à 1,53σ, au-dessus de 1,5 et loin de 3 : neutre. La règle symétrique, elle, se déclenche : particule de 79 à **76 %**, hybride 11 %, MOND et autres de 10 à **13 %**. Réserve : je l'avais écrite avec une concentration de halo fixe, ce qui la rend trop sévère pour ΛCDM. Je l'applique parce qu'elle était écrite. À refaire proprement, avec la concentration en nuisance.
- **Celle de Gemini :** volet A neutre (Δχ² au-dessus de 1,5), volet B neutre (entre 1,1 et 1,5σ, b_eff au plafond, courbe plate meilleure). Particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %.

**Score cumulé :** 79 prédictions justes sur 114 (tour 13 : 8 sur 12). Gemini : 41 sur 58 depuis le tour 4.

**Limites.** La covariance officielle de KiDS n'est pas publique : j'en ai reconstruit une. Les halos et le terme à deux halos sont calculés à z = 0 et z = 0,2, alors que les lentilles sont plutôt vers z = 0,2 à 0,4. L'effet de champ externe est ignoré, ce qui avantage la VCG.

