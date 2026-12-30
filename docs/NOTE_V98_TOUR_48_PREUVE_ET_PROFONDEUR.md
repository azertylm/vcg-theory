# Note V98 — Tour 48 : une preuve d'impossibilité, et la règle de la profondeur face aux groupes

[← V97](NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini a proposé la preuve et les données.*

## 1. Protocole et engagements avant le calcul

*Écrit le 30 décembre 2026, avant tout code du tour 48.*

**Deux questions.** Gemini dit avoir démontré qu'aucune fonction K ne peut sauver la VCG à un seul champ. Est-ce vrai ? Et la règle de la profondeur classe-t-elle bien des objets qu'elle n'a jamais vus, les groupes de galaxies et les elliptiques ?

### Volet A. La preuve de Gemini

Son argument, en trois lignes :

1. La densité de poussière croît avec s. Descendre dans un puits de gravité ou remonter dans le passé, c'est donc aller dans le même sens.
2. Pour garder 90 % de la croissance à k = 0,2 par Mpc, il faudrait K″ ≥ 2 (1+z)² k_req² **à toute époque**, avec k_req de 0,4 à 0,6 par Mpc. Alors s ne bouge que de 4,8 × 10⁻⁷ entre z = 2 et aujourd'hui, et une galaxie se remplit.
3. Une fonction avec une seule marche peut tenir une galaxie, mais elle entasse la poussière à 400 kpc.

**Le point faible que je vois.** « À toute époque » est trop fort. La croissance s'additionne sur des milliards d'années : elle supporte une interruption brève. Le meilleur modèle du tour 47 le montre peut-être déjà.

**Mon contre-exemple candidat : l'escalier.** Au lieu d'une marche, plusieurs, serrées les unes contre les autres. Entre deux marches, la poussière n'a presque pas de pression et les structures grandissent. Sur une marche, la croissance s'arrête, mais très peu de temps. À chaque époque, la marche suivante empêche la poussière de se tasser dans les galaxies au-delà de quelques fois la densité moyenne.

```math
s(\rho)=s_{\rm base}(\rho)+\sum_{j=0}^{N}\frac{d}{1+(X^{\,j+1/2}\bar\rho_0/\rho)^{4/w}}
```

Grille : espacement X de 1,2, 1,5, 2 et 3 ; hauteur d de 3 × 10⁻⁶, 6 × 10⁻⁶, 10⁻⁵ et 3 × 10⁻⁵ ; largeur w de 0,01, 0,03, 0,1 et 0,3. Les marches s'arrêtent à la densité de z = 2, plus une.

**Les critères sont ceux que Gemini demande, et rien de plus :**

| | Critère |
| :--- | :--- |
| **Croissance** | T ≥ 0,9 à k = 0,2 par Mpc, T ≥ 0,5 à k = 1, densité à moins de 2 % de a⁻³ |
| **Galaxies, aujourd'hui et avant** | À z = 0, 0,5, 1 et 2, la poussière change la gravité de 10 % au plus au dernier point mesuré, dans au moins 90 % des 175 galaxies |
| **Loin des galaxies** | À 400 kpc, vitesse au plus 1,10 fois celle des baryons seuls (médiane, étoiles de 3 à 10 × 10¹⁰ M☉), à z = 0 et 0,25 |

**Ce que dirait une réussite :** la preuve est fausse, une telle fonction existe. Pas qu'elle est naturelle : dix marches réglées à la main ne sont pas une théorie. **Contrôles prévus :** J_Y = 0 et −1 ; des marches jusqu'à z = 10.

### Volet B. La règle de la profondeur, sur des objets nouveaux

**La règle, sans aucun réglage nouveau.** Dans le meilleur modèle du tour 47, la poussière tient au repos dans un puits d'au plus **5,1 × 10⁻⁶ c²**. Au-delà, elle s'effondre : l'objet doit montrer une masse invisible que la loi μ₂D n'explique pas. En deçà, μ₂D doit suffire.

**Les objets (32) :**

| Jeu | Objets | Source |
| :--- | :--- | :--- |
| Groupes | Les 16 groupes de Gastaldello et al. 2007 | arXiv:astro-ph/0610134 |
| Elliptiques en rayons X | NGC 720, NGC 4125, NGC 4261, NGC 6482 | Humphrey et al. 2006, arXiv:astro-ph/0601301 |
| Elliptiques et lenticulaires, amas globulaires | Les 12 de Bílek et al. 2019 qui ne sont pas dans un amas de galaxies | arXiv:1903.05659 |

Les 5 galaxies d'amas de Bílek sont hors score : il faudrait la profondeur de leur amas. NGC 1407, 4472 et 4649 de Humphrey servent de contrôle.

**La profondeur** est calculée avec les baryons seuls et μ₂D, du centre à 5 Mpc, avec le même champ externe qu'au tour 47. Étoiles : profil de Hernquist, Υ_K = 0,8 en bande K, ou le bas de la fourchette de Bílek en bande B (IMF de Kroupa). Groupes : autant d'étoiles dans les autres galaxies que dans la centrale, réparties comme le gaz ; gaz en loi de puissance, d'exposant 1,4 si l'article ne donne pas de rayon intermédiaire.

**La mesure.** Au rayon r_m, je calcule

```math
R=\frac{g\,\mu_{2D}(g/a_0)}{g_{\rm baryons}}
```

R = 1 : μ₂D suffit. R > 1,5 : il manque de la masse. Rayon r_m : r_out pour les groupes, 10 rayons effectifs pour les elliptiques en rayons X, la moitié du rayon du dernier amas globulaire pour Bílek. Erreur sur ln R : 0,23 pour les étoiles et 15 % sur la masse totale, propagés. Un objet est **décidé** si R s'écarte de 1,5 de plus d'une erreur.

**L'ordre des opérations.** Les phases prédites sont poussées sur GitHub avant que je calcule un seul R.

| Résultat | Condition (objets décidés, au moins 12) | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- | :--- |
| **Réussite** | Au moins 80 % bien classés, au moins 60 % dans chaque classe, et mieux que « tout en φ = 0 » et « tout en φ = 1 » | 87,0 / 7,0 / 3,0 / 2,5 / 0,5 |
| **Échec** | Moins de 65 % bien classés, ou pas mieux que la meilleure des deux réponses uniformes | 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |
| **Indécis** | Le reste | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |

**Contrôles prévus :** Υ × 0,75 et × 1,5 ; exposant du gaz 1,1 et 1,7 ; pas d'étoiles hors de la galaxie centrale, ou trois fois plus ; loi de McGaugh ; tous les objets, même indécis. Et une question sans seuil : la profondeur **range**-t-elle mieux les objets que la masse de baryons seule ? (aire sous la courbe, 0,5 = hasard, 1 = parfait).

### Volet C. Les filaments

Gemini objecte que les grandes structures ont des puits plus profonds (10⁻⁵ c²) que ceux des galaxies. Deux galaxies identiques auraient alors des phases différentes selon leur adresse.

**Mon idée :** la poussière ne ressent un grand puits que si sa pression l'y équilibre. Sinon elle y tombe, et s ne change pas. La part ressentie est le rapport r du tour 47, pression sur poids. Je calcule donc le décalage typique de s, r(k) |Φ(k)|, sommé sur les échelles de 0,003 à 0,3 par Mpc, et je le compare aux 5,1 × 10⁻⁶ que la poussière peut tenir.

### Ce que je sais déjà

- Angus, Famaey et Buote (2008, arXiv:0709.0108) ont montré qu'il manque de la masse à MOND dans des groupes, dont la plupart des miens. Milgrom (2012, arXiv:1205.1308) a montré que NGC 720 et NGC 1521 suivent MOND.
- J'ai estimé les profondeurs à la main : groupes vers 10⁻⁵ c², petites elliptiques vers 4 × 10⁻⁶, grandes elliptiques isolées de 6 à 10 × 10⁻⁶. Je n'ai lu aucune masse totale de ces articles.
- **NGC 720 est donc un mauvais présage :** la règle la met en φ = 0, et Milgrom dit que MOND lui suffit.
- L'idée d'une gravité qui dépend de la profondeur du puits est d'EMOND : Zhao et Famaey (2012, arXiv:1207.6232), testée sur des amas par Hodson et Zhao (2017, arXiv:1701.03369). Je n'ai pas trouvé de test publié sur des elliptiques et des groupes ensemble.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| N1 | Au moins un escalier passe tous les critères du volet A : la preuve de Gemini est incomplète | 65 % |
| N2 | Avec J_Y = 0, aucun escalier ne garde T ≥ 0,9 à k = 0,2 | 85 % |
| N3 | Volet B : réussite | 40 % |
| N4 | Au moins 14 des 16 groupes manquent de masse (R > 1,5) | 75 % |
| N5 | La profondeur range les objets avec une aire d'au moins 0,80 | 60 % |
| N6 | Elle les range mieux que la masse de baryons seule | 50 % |
| N7 | Au moins deux des trois elliptiques isolées (NGC 720, 4125, 6482) contredisent la règle | 50 % |
| N8 | Au meilleur point du tour 47, les filaments décalent s de plus de la moitié de ce que la poussière peut tenir | 60 % |

**Les paris de Gemini :** la règle classe bien au moins 80 % des groupes et des elliptiques, 45 % ; une fonction K sans défaut existe, 2 %.
