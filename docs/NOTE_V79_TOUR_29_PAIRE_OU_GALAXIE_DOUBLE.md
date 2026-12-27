# Note V79 — Tour 29 : deux galaxies, ou une seule deux fois plus lourde ?

[← V78](NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 29, avec les règles et les paris de Gemini.*

**La question.** Une paire de spirales pèse-t-elle autant qu'une seule spirale deux fois plus lourde ? Dans MOND, oui : de loin, seule compte la masse totale de matière ordinaire. Avec des particules, non : la galaxie lourde vit dans un halo beaucoup plus que deux fois plus massif.

**Ce que ce tour est.** Une étude de faisabilité, sans donnée nouvelle. **Aucun partage ne change.**

### Ce que je savais avant d'écrire

- **Les rapports eux-mêmes sont connus** (contrôle après coup du tour 28), à 300 kpc et sans fausses paires : MOND 0,99 ; VCG 0,97 (0,75 à 500 kpc) ; ΛCDM 0,64 avec un halo commun, donc 0,70 avec deux halos superposés. Les paris 1 à 3 de Gemini sont de vraies prédictions pour lui sur la VCG seulement : je lui avais donné les deux autres.
- **Le nombre de spirales lourdes** : j'ai fait un calcul de tête en lisant la source, entre 3 000 et 4 200. Je ne parie donc pas dessus.
- **La signification** n'est pas calculée.

### Vérification des affirmations de Gemini

- **Fausses paires : il a raison.** Dans MOND, deux galaxies sans lien s'additionnent, ce qui donne 1,33 et tire la moyenne vers 1,05. Elles éloignent MOND de ΛCDM au lieu de les rapprocher.
- **Rareté des spirales lourdes : confirmée.** Mandelbaum et al. 2016 (arXiv:1509.06762, table 1) comptent 11 040 bleues sur 49 027 galaxies dominantes entre 10^11,0 et 10^11,2 M☉ d'étoiles, soit 23 %.
- **Il ne parie que sur le sens favorable :** « si ΛCDM est vrai, MOND est-il rejeté ? ». L'autre sens compte autant. Si MOND est vrai, ΛCDM peut s'adapter, car la masse des halos lourds est mal connue. Je calcule les deux.
- **Dispersion de 0,22 dex et fourchette de 2,7 à 4,5 :** citées de mémoire, non vérifiées.

### Une faiblesse de mon tour 28

J'ai écrit que ΛCDM prédit « environ 0,64 ». Ce chiffre vient de deux points d'une relation mesurée à cinq points, qui n'est même pas régulière : le halo des bleues va de 11,80 à 11,73, puis 12,15, 12,61 et 12,69 (log₁₀, table B1). Les erreurs vont de 0,09 à 0,22 dex. Une relation plus lisse donnerait un halo moins de 3,6 fois plus massif, donc un rapport plus proche de 1. **Je calcule donc trois relations.**

### Les mesures

Trois empilements de lentillage : P (paires), S (somme de deux galaxies seules de 6 × 10¹⁰ M☉, décentrées), D (spirale seule de 1,2 × 10¹¹ M☉).

1. **Test officiel, celui de Gemini :** le rapport P / D.
2. **Test à trois piles, que j'ajoute :** P / D et P / S ensemble. L'idée est que chaque théorie a une cachette différente. MOND se cache dans P / S derrière le champ externe, mais pas dans P / D. ΛCDM se cache dans P / D derrière la masse des halos lourds, mais pas dans P / S, où il prédit 1.

### Les modèles

- **MOND et VCG :** ceux du tour 28, bulle de 309 kpc pour la paire et pour la galaxie lourde.
- **ΛCDM, officiel :** deux halos superposés, multipliés par 1,00 ± 0,05. Gemini m'a convaincu : deux spirales intactes à 200 kpc n'ont pas encore fusionné leurs halos. Contrôle : halo commun (0,92 à 300 kpc).
- **Masse du halo lourd :** officiel, table de Mandelbaum interpolée ; contrôles, une droite ajustée sur les cinq points, et Moster et al. 2013 (tous types).

### Les nuisances

| Nuisance | Incertitude | Origine |
| :--- | :--- | :--- |
| Masse de la galaxie lourde par rapport à la paire | 0,10 dex | Gemini ; contrôles à 0, 0,05, 0,07 et 0,12 |
| Masse du halo lourd à masse d'étoiles donnée | 0,11 dex | erreurs de la table B1, aux deux masses |
| Halo de la paire (ΛCDM) | 0,05 | adopté |
| Champ externe | 0,4 dex autour de 0,01 | tour 25 |
| Part de fausses paires | 0,17 ± 0,08 | tour 28 |
| Plancher | 3 % par rapport, corrélé en rayon | tour 28 |

### Les nombres

- **Paires :** 1 742 (tour 28). Contrôle avec 6 500.
- **Galaxies seules :** les 66 218 isolées de Li et al. 2026, réparties selon les comptages bleus de Mandelbaum, dans une tranche de 0,2 dex centrée sur chaque masse.
- **Rubin :** sources 7,7 fois plus utiles, et six fois plus de lentilles dans les trois piles.
- **Biais d'Eddington :** calculé avec les mêmes comptages et une erreur de 0,12 dex sur la masse d'étoiles (valeur de Gemini).

**Signification :** données sans bruit du modèle vrai, ajustement du modèle faux avec toutes les nuisances. Rayons de 150 à 800 kpc. Contrôle prévu : échantillon réaliste (masses étalées de 0,2 dex, séparations de 100 à 300 kpc).

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | P / D aujourd'hui, ΛCDM vrai : MOND rejeté à 1,0 à 2,0σ | 70 % |
| Y2 | Idem avec Rubin : 2,6 à 3,8σ | 70 % |
| Y3 | P / D avec Rubin, MOND vrai : ΛCDM rejeté à moins de 2σ | 70 % |
| Y4 | L'erreur de masse de 0,10 dex coûte 45 à 70 % de Y2 | 70 % |
| Y5 | Trois piles avec Rubin : plus de 3σ dans les deux sens | 60 % |
| Y6 | Trois piles aujourd'hui : 0,9 à 1,8σ (plus petit des deux sens) | 65 % |
| Y7 | Connaître parfaitement le champ externe change Y2 de moins de 5 % | 80 % |
| Y8 | L'échantillon réaliste change Y2 de moins de 15 % | 65 % |
| Y9 | Relation en droite : ΛCDM à 300 kpc passe entre 0,75 et 0,95 | 65 % |
| Y10 | Avec cette droite, Y2 tombe sous 2,5σ | 60 % |
| Y11 | Trois piles avec Rubin, VCG ou ΛCDM : 2 à 4σ | 60 % |
| Y12 | Trois piles avec Rubin, VCG ou MOND : 3 à 5σ | 55 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | P / D de MOND à 300 kpc | [0,97 ; 1,07] |
| 2 | P / D de ΛCDM à 300 kpc | [0,59 ; 0,78] |
| 3 | P / D de la VCG à 300 kpc | [0,84 ; 1,14] |
| 4 | Spirales lourdes isolées aujourd'hui | [1 800 ; 8 500] |
| 5 | Perte de signification due à l'erreur de masse, avec Rubin | [28 ; 60] % |
| 6 | Signification aujourd'hui (ΛCDM vrai) | [0,9 ; 2,1]σ |
| 7 | Signification avec Rubin (ΛCDM vrai) | [2,3 ; 4,8]σ |
| 8 | Plafond avec une infinité de galaxies (ΛCDM vrai) | [2,6 ; 5,2]σ |

Les paris 1 à 3 sont jugés sur le rapport vrai, sans fausses paires ; je donne aussi le rapport observé. Les paris 5 à 8 sont jugés sur P / D, avec les nuisances officielles.

### Mises à jour

Aucune. Gemini garde 90 / 1 / 6 / 3 et moi 87,3 / 6,2 / 6,5. Il accepte pour le tour 30 le test à l'aveugle de k = 141 sur les naines : je n'y touche pas.

**Ce que ce tour ne dira pas.** Si MOND ou ΛCDM a raison. Il dira quel test choisir, et ce qui le bloque.
