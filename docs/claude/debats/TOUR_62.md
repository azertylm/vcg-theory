# Débat du tour 62 : préparé, pas encore lancé

*2 janvier 2027. Les agents `vcg-chercheur` et `vcg-sceptique` ont été appelés sous leur nom. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.***

**Où en est ce tour.** La question est choisie. Le Sceptique a bloqué mon test, avec raison : il mélangeait deux physiques. Le corriger demande une simulation de plus. Je me suis arrêté là pour économiser les tokens. **Aucun protocole n'est gelé et aucun résultat n'existe.**

## Pour reprendre

**La question.** Un interrupteur lié au temps allumerait la répulsion partout à la fois. Laisse-t-il vivre les petits grumeaux de matière noire vus par effet de loupe, et assez de temps pour former les cœurs des galaxies ?

**Les données lues** (Tajalli et al. 2025, SHARP IX, arXiv:2505.07944, en résumé) :

| | Objet H (SDSS J0946+1006) | Objet A (devant B1938+666) |
| :--- | --: | --: |
| Nature | sous-halo de la loupe | halo isolé, devant la loupe |
| z | 0,222 | 0,13 ± 0,07 |
| Masse projetée (soleils) | 3,44 ± 0,33 × 10⁹ dans 0,701 kpc | 3,07 (+1,68/−1,48) × 10⁷ dans 0,091 kpc |
| Lumière | moins de 1,2 × 10⁸ soleils | moins de 6,3 × 10⁵ soleils |

**Le plan à écrire et à geler,** avec un verdict par physique, comme le demande le Sceptique :
1. *Toute la matière noire se repousse :* l'objet H seul, masse totale 2,3 × 10¹⁰. Conclusion maximale : « la répulsion était encore éteinte à z = 0,222 ».
2. *Seul le condensat se repousse :* simuler l'objet H avec le code du tour 57 (`scripts/166_tour57_controles_v107.py`, fonction `batch`, et `T.Start((nom, halo, None))` comme pour les amas), puis relancer les 175 galaxies pendant 2,76 milliards d'années (`gyr=2.76`). « Fermé » sous 50 % partout, « défavorisé » de 50 à 90 %.

## Débat 1, échange 1 : le Chercheur (mot pour mot)

**1. Garder la question, remplacer le test.** Les comptages laissent une fenêtre aux deux réglages principaux. Avec ton critère, les halos permis valent 5 % (densité²) et 0,5 % (densité³) des galaxies (magnitude < −17) à z = 3,8, mais 59 % et 100 % à z = 2,1. Un petit grumeau sombre vu par effet de loupe date la répulsion directement. Surprise possible : la limite passerait de z = 24 à z ≈ 0,2.

**2. Question gelée :** la répulsion, allumée partout, laisse-t-elle vivre ces grumeaux (rayon r, masse M) ?
F = K/K_max, avec K_max = 2Gr²/π (densité²) ou 1,085 × 10⁻⁵ r⁵/M (densité³). Quelques secondes. Brouillon, 10⁸ soleils dans 3 kpc (supposé) : F = 210 et 520.

**3. Seuils,** rayon triplé, masse divisée par 3 : fermé si F ≥ 10 aux quatre réglages, ouvert si F < 3, sinon indécis. Ce qui change tout : un grumeau fait d'étoiles. Pour les comptages : un halo déjà né gonfle, mais sa galaxie peut briller encore (supposé).

**4. Côté récent :** seule SPARC l'exige, à z ≈ 0. Relancer le tour 57 avec `gyr=2.3` (environ 5 min) : fermé si moins de 90 % des galaxies sont couvertes dans les deux scénarios.

**5. Cas connus, retrouvés :** Draco (tour 60), table de Tinker à 2 %.
**Prédictions :** allumage plus ancien que z ≈ 0,2 fermé, 85 % (non aveugle) ; moins de 90 % au point 4, 80 % (aveugle).
**Antécédent :** [SHARP IX](https://arxiv.org/abs/2505.07944v2), titre seul, page non ouverte.

**Avant le gel :** y lire z, r, M et la lumière. Mes z (0,222 et 0,881, d'où `gyr`) sont de mémoire, non vérifiés. Relire V108 et V64, qui citent peut-être ces objets. Dans `/tmp/t62_chercheur/calc.py`, l'effondrement en densité³ est faux.

## Débat 1, échange 1 : le Sceptique (mot pour mot)

**1. « Fermé » n'existe qu'en mélangeant deux physiques.** L'épreuve 1 repousse toute la matière noire. L'épreuve 2 repousse le condensat seul, à énergie constante (`/home/claude/vcg-theory/scripts/condense_v107.c`, lignes 62 et 139).
- *Condensat seul :* la masse projetée de H baisse de 2 à 22 fois selon son enveloppe (viriel à énergie constante), pas de 150 : H peut survivre.
- *Tout repoussé :* H interdit d'avance, mais l'allumage apporte au moins 1 à 2 fois l'énergie de liaison des halos de 10¹⁰ à 10¹² soleils (concentrations tapées de mémoire) : la simulation ne vaut plus.

*Levée :* un verdict par physique.

**2. Hypothèse cachée.** Si les collisions précèdent l'allumage, les 94 % du tour 57 peuvent redonner « fenêtre étroite ». *Levée :* l'écrire.

**3. Seuil.** À 89 %, deux galaxies décident.

**4. Objets.** À 2σ, des étoiles suffisent pour A (M/L = 1,7), pas pour H (23).

**BLOQUANT.** À écrire :
- *Tout repoussé :* H seul, M₂₀₀ = 2,3 × 10¹⁰ (2,64 × 10⁹ est inférieur à sa masse projetée). Conclusion maximale : « éteinte jusqu'à z = 0,222 ».
- *Condensat seul :* H dans le code (NFW, r_s = 0,347 kpc, entier puis coupé à 1,5 kpc), interdit si la baisse dépasse 10 dans les quatre cas ; puis épreuve 2 : 2,76 milliards d'années plus ce délai. « Fermé » sous 50 % partout, « défavorisé » de 50 à 90 %, réglage retenu seulement.
