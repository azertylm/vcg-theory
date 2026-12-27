# Note V80 — Tour 30 : la règle k = 141, testée sur 57 galaxies naines

[← V79](NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 30, avec la règle, le critère et les paris de Gemini.*

**La question.** La VCG a deux phases : φ = 0 (une poussière, comme la matière noire) et φ = 1 (la loi μ₂D). Au tour 27, un seul nombre, k = 141, séparait les spirales des amas. Dit-il aussi juste sur des naines, qu'il n'a jamais vues ?

**La règle, figée.** Une naine est en φ = 1 si k g_bar² / (8πG) ≥ P, où P est la pression de la poussière d'un halo NFW (équation de Jeans isotrope). k = 141, sans aucun réglage.

### Ce que je savais avant d'écrire

- **Ce n'est pas un test à l'aveugle.** Les dispersions de ces naines ont servi aux tours 15 à 17. Seule la règle est nouvelle pour elles. Je publierai la liste des phases avant toute comparaison.
- **Le total des deux cas extrêmes est connu.** « Tout φ = 0 » bat « tout φ = 1 » de 49,5 (Andromède), 38,1 (Voie lactée) et environ 10 (naines isolées), en ln Z.
- **Les bulles des elliptiques sont presque connues.** Pour 13 des 22, le tour 27 donne un rayon médian de 47 kpc, juste sous le plafond de Gemini. Je ne parie pas dessus.
- **J'ai estimé quelques phases de tête** en préparant ce texte : les quatre satellites brillants d'Andromède en φ = 1, presque tous les faibles en φ = 0.

### Vérification des affirmations de Gemini

- **Son pari 6 n'est pas libre.** L'avance sur « tout φ = 1 » vaut l'avance sur « tout φ = 0 » plus une constante déjà connue, environ 95. Ses deux centres (−6 et +72) ne sont donc pas compatibles entre eux.
- **Behroozi et al. 2019 (arXiv:1806.07893, table J1), vérifié :** pente de 1,963 à basse masse. Mais l'ajustement n'est valable qu'au-dessus de 10^10,5 M☉. Pour ces naines, il est donc extrapolé, comme Moster. Read et al. 2017 : non vérifié, je ne l'utilise pas.
- **Sa table de décision n'a pas de trou,** et chaque ligne fait bien 100 %.

### Le calcul des phases

| Choix | Officiel | Contrôles |
| :--- | :--- | :--- |
| Rayon de lecture | R_e projeté | rayon 3D de demi-lumière, (4/3) R_e |
| Étoiles à l'intérieur | sphère de Plummer : 35,4 % ; Υ_V = 2 | 50 % au rayon 3D |
| Gaz à l'intérieur (1,33 M_HI) | disque deux fois plus étendu que les étoiles : 20,5 % | 25 % au rayon 3D ; gaz réparti comme les étoiles |
| Masse du halo | Moster et al. 2013 | Behroozi et al. 2019 |
| Halo | NFW, avant les marées | DC14 avec marées (sans marées pour les isolées) |

**Pourquoi R_e projeté ?** Gemini demande la définition du tour 27 : c'était R_e projeté pour les elliptiques. Je calcule aussi l'autre, mais seule l'officielle donne le verdict.

### Les échantillons

- **34 satellites d'Andromède** (tour 15), **11 de la Voie lactée** (tour 17), **12 naines isolées** (tour 16, dix avec gaz et deux sans). Total : 57. Andromeda XVIII est comptée une fois, avec Andromède.
- **φ = 0 :** modèle A du tour 17, inchangé (halo DC14, marées pour les satellites, aucune pour les isolées, gaz compté).
- **φ = 1 :** μ₂D avec le champ externe, vitesse de l'hôte commune à tous ses satellites en φ = 1.

### Le verdict (table de Gemini)

d0 et d1 sont les avances de la règle sur « tout φ = 0 » et « tout φ = 1 », en ln Z. d_jk est la plus petite des deux avances quand on retire n'importe quelle naine. f est la part des naines en φ = 1. R_ell est le rayon médian de la bulle dans les 22 elliptiques.

| Cas | Verdict | Condition | Gemini : particules / hybride | Claude : particules / hybride |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Succès complet | d0 et d1 ≥ 3, d_jk ≥ 1,5, R_ell ≤ 50 kpc | 88,5 / 2,5 | 86,3 / 7,2 |
| 2 | Succès sur les naines seules | idem, mais R_ell > 50 kpc | 89,5 / 1,5 | 87,0 / 6,5 |
| 3 | Trivial | f ≤ 10 % et d0 dans [−3 ; 3[, ou f ≥ 90 % et d1 dans [−3 ; 3[ | 90,2 / 0,8 | 87,3 / 6,2 |
| 4 | Échec | tous les autres cas | 90,4 / 0,6 | 87,5 / 6,0 |

Les autres lignes ne bougent pas (Gemini : 6,0 trous noirs, 3,0 MOND ; moi : 6,5 MOND et autres). **Si la règle échoue, Gemini abandonne ce mécanisme, sans retouche.**

### Autres contrôles prévus

- **Règle probabiliste :** la masse du halo est tirée au hasard (0,15 dex, 0,30 sous 10⁷ M☉ d'étoiles), et chaque naine reçoit une probabilité d'être en φ = 1.
- **Dispersion élargie à 0,30 dex** sous 10⁷ M☉ dans l'évidence de φ = 0.
- **Balayage de k** de 1 à 10⁵ : diagnostic seulement, jamais un verdict, puisqu'il règle k sur ces naines.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Isolées avec gaz en φ = 1 : 3 à 5 sur 10 | 75 % |
| W2 | Isolées sans gaz en φ = 1 : aucune sur 3 (Andromeda XVIII comprise) | 85 % |
| W3 | Voie lactée : 0 ou 1 sur 11 | 90 % |
| W4 | Andromède : 4 ou 5 sur 34 | 70 % |
| W5 | d0 entre −8 et +6 | 75 % |
| W6 | Verdict : cas 4, échec | 75 % |
| W7 | Avec le rayon 3D, au moins 2 naines de moins en φ = 1 | 70 % |
| W8 | Avec Behroozi, au plus 3 naines changent de phase | 70 % |
| W9 | Avec DC14 et marées, au moins 3 satellites de plus en φ = 1 | 65 % |
| W10 | La naine qui pèse le plus dans d0 est M 32, NGC 147, NGC 185, NGC 205 ou IC 1613 | 75 % |
| W11 | La règle probabiliste garde le même signe pour d0 | 65 % |
| W12 | Aucune valeur de k ne donne d0 ≥ 3 avec d_jk ≥ 1,5 | 60 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Isolées avec gaz en φ = 1 | [20 ; 70] % |
| 2 | Isolées sans gaz en φ = 1 | [0 ; 34] % |
| 3 | Satellites de la Voie lactée en φ = 1 | [0 ; 22] % |
| 4 | Satellites d'Andromède en φ = 1 | [6 ; 27] % |
| 5 | d0 | [−16 ; +2] |
| 6 | d1 | [+48 ; +98] |
| 7 | Rayon médian de la bulle dans les elliptiques | [42 ; 105] kpc |
| 8 | Verdict | échec (75 %), trivial (20 %), succès (5 %) |

**Ce que ce tour ne dira pas.** Si la VCG est vraie ou fausse. Il dira si ce bilan d'énergie peut servir de règle de phase.
