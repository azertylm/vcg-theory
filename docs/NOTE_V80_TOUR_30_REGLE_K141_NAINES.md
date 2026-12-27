# Note V80 — Tour 30 : la règle k = 141, testée sur 57 galaxies naines

[← V79](NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V81 →](NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md)

**En une phrase :** La règle k = 141 échoue sur les naines (d0 = −2,5, il fallait +3) ; le mécanisme est abandonné.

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

## 2. Résultats

*Écrit le 27 décembre 2026, après le calcul. La liste des phases a été publiée avant toute comparaison (commit d9fa720). Les lignes marquées \* sont des contrôles ajoutés après coup.*

### Le verdict : échec (cas 4)

**La règle k = 141 ne marche pas sur les naines.** Elle fait un peu moins bien que « tout en φ = 0 », c'est-à-dire que la matière noire ordinaire partout.

| | Valeur | Il fallait |
| :--- | --: | :--- |
| d0, avance sur « tout φ = 0 » | −2,5 | au moins +3 |
| d1, avance sur « tout φ = 1 » | +89,3 | au moins +3 |
| d_jk, en retirant une naine | −4,1 | au moins +1,5 |
| Naines en φ = 1 | 10 sur 57, soit 18 % | plus de 10 % pour ne pas être trivial |
| Rayon de la bulle dans les 22 elliptiques | 46 kpc | au plus 50 kpc |

- **d1 ne prouve rien.** Mettre toutes les naines en φ = 1 est très mauvais, on le savait. Presque toute règle prudente gagne contre cela.
- **Le plafond des elliptiques est respecté** pour la médiane, mais 73 % seulement sont sous 60 kpc, au lieu des 80 % voulus par Gemini.

**Conséquence :** Gemini abandonne ce mécanisme, comme convenu. Ses parts passent à 90,4 % pour les particules et 0,6 % pour l'hybride. Les miennes passent à **87,5 % et 6,0 %**. MOND et autres restent à 6,5 %.

### Les dix naines placées en φ = 1

Dispersions en km/s. Le dernier écart est positif si φ = 1 décrit mieux la naine.

| Naine | Observée | φ = 0 | φ = 1 | Écart en ln Z |
| :--- | --: | --: | --: | --: |
| NGC 147 | 16,0 | 21,7 | 29,3 | −4,1 |
| IC 1613 | 10,8 | 20,3 | 21,6 | −2,4 |
| M 32 | 92,0 | 52,2 | 52,6 | +0,0 |
| UGC 4879 | 9,6 | 8,8 | 10,5 | +0,1 |
| Sagittarius dIrr | 9,4 | 8,5 | 10,5 | +0,1 |
| NGC 6822 | 23,2 | 23,4 | 25,1 | +0,1 |
| WLM | 17,5 | 15,2 | 18,6 | +0,2 |
| NGC 205 | 35,0 | 26,4 | 32,7 | +0,6 |
| NGC 185 | 24,0 | 17,7 | 24,5 | +1,3 |
| Leo I | 9,3 | 6,7 | 9,3 | +1,7 |

- **Deux naines font l'échec : NGC 147 et IC 1613.** Leurs étoiles bougent plus lentement que ne le prévoit chaque phase, et φ = 1 s'en éloigne le plus.
- **M 32 échappe aux deux phases.** Mon modèle y est trop simple.
- **\* IC 1613 est sur le fil :** son seuil est à k = 139,6, pour une règle à 141. En φ = 0, elle ramènerait d0 à 0,0, et le verdict resterait le même.

### \* Le test pouvait-il réussir ?

J'en doutais. La règle met φ = 1 là où les étoiles et le gaz pèsent lourd, donc là où les deux phases se ressemblent. L'écart médian entre leurs prédictions est de 23 %, contre un facteur 2,8 pour les autres naines.

**Mon doute était infondé.** J'ai tiré 4 000 fois des dispersions au hasard :

| Si la vérité est… | d0 moyen | Chance de succès | Chance d'un d0 aussi bas que −2,5 |
| :--- | --: | --: | --: |
| la règle est juste | +5,7 | 75 % | 0,5 % |
| tout est en φ = 0 | −6,4 | 0,4 % | 84 % |

L'échec est donc réel, et pas dû à un test trop faible. Il suppose toutefois que μ₂D et ses erreurs sont bien décrites, ce que M 32 et NGC 147 ne garantissent pas.

### Les contrôles

| Contrôle | Naines en φ = 1 | d0 | Cas |
| :--- | --: | --: | --: |
| Rayon 3D | 8 | −0,1 | 4 |
| Gaz réparti comme les étoiles | 11 | −3,1 | 4 |
| Halos de Behroozi 2019 | 8 | −0,1 | 4 |
| Pression du halo DC14 après marées | 11 | −3,1 | 4 |
| Dispersion de 0,30 dex dans φ = 0 | 10 | −2,5 | 4 |
| Loi de McGaugh dans φ = 1 | 10 | −4,0 | 4 |
| Règle probabiliste | — | −0,8 | — |

**Tous donnent l'échec.** Et aucune valeur de k entre 1 et 10⁵ ne réussit : la meilleure, k = 3,4, choisie après coup, donne +1,9. Ce n'est donc pas la valeur 141 qui est en cause : sur ces naines, c'est l'idée même d'un simple bilan d'énergie.

### Mes prédictions : 11 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| W1 | Isolées avec gaz en φ = 1 : 3 à 5 sur 10 | 5 sur 10 | oui |
| W2 | Isolées sans gaz : aucune sur 3 | 0 sur 3 | oui |
| W3 | Voie lactée : 0 ou 1 sur 11 | 1 sur 11 | oui |
| W4 | Andromède : 4 ou 5 sur 34 | 4 sur 34 | oui |
| W5 | d0 entre −8 et +6 | −2,5 | oui |
| W6 | Verdict : cas 4, échec | cas 4 | oui |
| W7 | Rayon 3D : au moins 2 naines de moins | 2 de moins | oui |
| W8 | Behroozi : au plus 3 changements | 2 | oui |
| W9 | DC14 et marées : au moins 3 satellites de plus | 0 | **non** |
| W10 | Naine qui pèse le plus : une des cinq nommées | NGC 147 | oui |
| W11 | Règle probabiliste : même signe | −0,8 | oui |
| W12 | Aucun k ne réussit | au mieux +1,9 | oui |

Beaucoup étaient faciles : j'avais estimé des phases de tête avant de parier, et je l'avais écrit.

### Les paris de Gemini : 8 sur 8

| | Pari | Intervalle | Résultat | Juste ? |
| :--- | :--- | :--- | --: | :--- |
| 1 | Isolées avec gaz | [20 ; 70] % | 50 % | oui |
| 2 | Isolées sans gaz | [0 ; 34] % | 0 % | oui |
| 3 | Voie lactée | [0 ; 22] % | 9 % | oui |
| 4 | Andromède | [6 ; 27] % | 12 % | oui |
| 5 | d0 | [−16 ; +2] | −2,5 | oui |
| 6 | d1 | [+48 ; +98] | +89,3 | oui |
| 7 | Bulle des elliptiques | [42 ; 105] kpc | 46 kpc | oui |
| 8 | Verdict | échec (75 %) | échec | oui |

**Un sans-faute.** Le pari 6 dépendait du pari 5, comme je l'avais signalé.

**Depuis le début :** 222 sur 315 pour moi, 154 sur 204 pour Gemini.

### Erreurs et limites

- **Erreur dans mon protocole :** j'avais annoncé un écart connu d'environ 95 entre les deux extrêmes. C'est 91,7. J'avais oublié qu'Andromeda XVIII, à elle seule, pesait 8 dans les naines isolées ; sans elle, leur écart est de 4,1.
- **Pas de test à l'aveugle :** les dispersions étaient connues, seule la règle était nouvelle.
- **Halos des naines extrapolés,** chez Moster comme chez Behroozi.
- **Deux valeurs de H₀** (67,4 et 70) coexistent dans mes scripts. L'effet sur la pression est de 5 à 8 %. \* Refaire le calcul avec 67,4 ne change aucune phase (Leo A passe tout près : seuil à 143,4).
- **Ce résultat ne réfute pas la VCG.** Il ferme une façon de choisir la phase. Mais à ce jour, **aucune règle de phase n'est validée** : ni les quatre du tour 15, ni celle-ci. Tant qu'il n'y en a pas, la VCG peut choisir la phase après coup, et c'est sa plus grande faiblesse.

### Fichiers

- `scripts/82_tour30_phases_v80.py` → [`results/tour30_phases_v80.json`](../results/tour30_phases_v80.json) et [`results/tour30_controles_v80.json`](../results/tour30_controles_v80.json) : phases, sans dispersion.
- `scripts/83_tour30_verdict_v80.py` → [`results/tour30_verdict_v80.json`](../results/tour30_verdict_v80.json) : comparaison et verdict.
- `scripts/84_tour30_controles_v80.py` → [`results/tour30_controles_apres_coup_v80.json`](../results/tour30_controles_apres_coup_v80.json) : contrôles ajoutés après coup.
- `tests/test_paris_v80.py` ; protocole figé par empreinte.
