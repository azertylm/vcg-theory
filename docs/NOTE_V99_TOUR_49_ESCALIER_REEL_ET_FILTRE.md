# Note V99 — Tour 49 : l'escalier dans un Univers réel, et le filtre du Système solaire

[← V98](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. Les objections contre l'escalier viennent de Gemini.*

## 1. Protocole et engagements avant le calcul

*Écrit le 30 décembre 2026, avant tout code du tour 49.*

**La question.** Au tour 48, j'ai trouvé une fonction K en escalier qui garde les galaxies sans poussière. Gemini répond que mon calcul est trop simple : il suppose un Univers presque uniforme. Dans le vrai, une région 41 % plus dense que la moyenne touche déjà la marche suivante. A-t-il raison ? Et peut-on remettre le filtre qui protège le Système solaire ?

### Volet A. L'escalier avec de vraies structures

**L'objection.** Dès qu'une région dépasse la marche suivante, la pression annule le poids de sa poussière, et plus seulement « un court instant ». Mon chiffre de 97,5 % de croissance ne vaudrait que pour des contrastes minuscules.

**Une correction à faire d'abord.** Le terme J de l'équation se lit sur l'accélération du khronon, pas sur la gravité ambiante. Pour une poussière en chute libre, cette accélération est nulle, donc J_Y = −1, même dans l'Univers jeune. Gemini et moi avions tous deux pris la gravité moyenne de l'Univers. Dans le calcul qui suit, J se lit au bon endroit.

**Le calcul.** Une simulation à une dimension, avec des nappes de poussière et de baryons, de z = 49 à aujourd'hui. À chaque pas, je résous l'équation complète, sans la linéariser :

```math
\rho_K(s)-\frac{c^2}{4\pi G}\nabla\!\cdot\!\big[(1-\mu)\,\nabla s\big]=\rho_\tau ,\qquad \dot{\mathbf v}=-\nabla\Phi-c^2\nabla s
```

- Boîte de 400 Mpc, 2 048 cellules, deux nappes par cellule et par espèce, 6 tirages.
- Même puissance par échelle que dans l'Univers réel (σ₈ de Planck), jusqu'à k = 2 par Mpc.
- Loi μ₂D, prolongée de façon stable au-delà de 3,73 a₀ (Note V42).
- **T_nl(k)** : racine du rapport des puissances, avec escalier et avec une matière noire froide, pour les mêmes tirages, aujourd'hui.

Je teste les 14 escaliers retenus au tour 48 (5 avec des marches jusqu'à z = 2, 9 jusqu'à z = 10).

**La poussière déjà tombée.** Avant la première marche, rien n'empêche la poussière de s'effondrer dans de petits halos. Une fois dedans, elle est trop dense pour sentir les marches, et rien ne l'en chasse. Je calcule la part de la masse d'un halo de galaxie déjà prise dans des halos plus petits (plus de 10⁷ M☉) à cette époque, avec la formule d'arbres de fusion de Lacey et Cole (1993). Je la compare aux baryons des 175 galaxies.

| Verdict | Condition |
| :--- | :--- |
| **L'escalier survit** | Au moins un escalier garde T_nl ≥ 0,90 entre k = 0,15 et 0,25 par Mpc, et sa poussière déjà tombée reste sous 20 % des baryons (galaxie médiane) |
| **Affaibli** | Au moins un passe le premier critère, aucun les deux |
| **Écarté** | Aucun ne garde T_nl ≥ 0,90 |

**Validation du code avant usage :** contrastes minuscules, retrouver la croissance linéaire du script 131 à 2 % près ; escalier de hauteur nulle, T = 1 ; onde seule sans pression, solution exacte de Zel'dovich. **Contrôles prévus :** deux fois plus de cellules ; k entre 0,03 et 0,07 et vers 1 ; une surdensité sphérique isolée.

**Limite connue :** une dimension n'est pas trois. Les nappes ne font ni filaments ni halos.

### Volet B. Un disque froid et un objet chaud

Gemini répond non : à densité égale, l'équation ne voit le mouvement de la matière qu'à l'ordre v²/c². C'est aussi mon avis. Je calcule seulement la taille de ces termes pour une spirale, une elliptique et un amas, et je ferme cette piste. **Le moratoire sur les règles de phase s'applique :** pas de règle « chaud contre froid ».

### Volet C. Le filtre

**Ce que propose Gemini :** un champ auxiliaire B, sans dérivée dans le temps, qui lisse seulement la partie « gravité modifiée » sur 40 parsecs.

**Ce que nous avions déjà.** La Note V42 a dérivé d'une action un filtre proche, avec deux champs auxiliaires, et une loi stable. Il agit sur l'accélération du khronon. L'équation à un seul champ utilise la même accélération : le filtre peut donc s'y brancher tel quel. Personne ne l'avait fait dans ce dépôt.

Le filtre est dit **disponible** si les quatre conditions sont remplies, avec la loi stable H_B de la Note V42 :

1. l'énergie de B est convexe, pour toute accélération de 10⁻³ à 10³ a₀ ;
2. le quadrupôle Q₂ à 40 pc est au moins 1 000 fois plus petit que l'erreur de Cassini (1,8 × 10⁻²⁷ s⁻², Park et al. 2026) ;
3. la croissance des structures change de moins de 0,1 % ;
4. sur les points de SPARC, la gravité change de moins de 1 % (disque exponentiel d'échelle verticale 300 pc).

Je dirai aussi ce que ce filtre fait à μ₂D, et aux galaxies ultra-faibles plus petites que lui.

### Volet D. Quatre masses plus récentes

NGC 720, NGC 533, NGC 5129 et RGH 80 pesaient dans l'échec de la règle de la profondeur. Je remplace leurs masses par des mesures plus récentes : Humphrey et al. 2011 (arXiv:1010.6078) pour NGC 720, Sun et al. 2009 (arXiv:0805.2320) pour les groupes, si elles y sont. Même règle, même seuil, mêmes baryons, sauf le gaz s'il est mesuré à nouveau. Un objet absent garde son ancienne masse. **Je n'ai lu aucune de ces nouvelles masses.** Je sais que Milgrom (2012) trouve que MOND suffit pour NGC 720.

### Règle des paris

| Résultat | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- |
| Escalier écarté | 89,5 / 4,5 / 3,0 / 2,5 / 0,5 |
| Escalier affaibli | inchangé : 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |
| L'escalier survit | 88,5 / 5,5 / 3,0 / 2,5 / 0,5 |

Si le volet D change le verdict du tour 48, l'hybride reprend 0,5 aux particules. Le filtre seul ne change rien : il était déjà acquis pour la V38.3.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| O1 | Aucun escalier ne garde T_nl ≥ 0,90 vers k = 0,2 : Gemini a raison | 80 % |
| O2 | Le meilleur T_nl vers k = 0,2 est entre 0,6 et 0,9 | 60 % |
| O3 | Entre k = 0,03 et 0,07, au moins un escalier garde T_nl ≥ 0,90 | 60 % |
| O4 | Avec des marches jusqu'à z = 10, la poussière déjà tombée dépasse 20 % des baryons | 50 % |
| O5 | Le filtre est disponible | 85 % |
| O6 | NGC 720 passe sous R = 1,5 avec les données de 2011 | 65 % |
| O7 | Le verdict du tour 48 sur la règle de la profondeur ne change pas | 90 % |

**Les paris de Gemini :** l'équation distingue un disque froid d'un objet chaud, 5 % ; un filtre stable de 40 parsecs existe, 70 %. Ses parts : 85,0 / 6,5 / 2,5 / 4,5 / 1,5.
