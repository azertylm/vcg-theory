# Débat du tour 58 (note V108)

*Les deux agents nommés n'étaient pas chargés dans la session : j'ai utilisé deux agents généraux, avec les consignes de `vcg-chercheur.md` et de `vcg-sceptique.md`. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.***

## Débat 1, échange 1 : le Chercheur (mot pour mot)

**1. Question.** Le gaz et la loupe trouvent-ils le même poids pour une même galaxie ?

**2. Publié (ouvert, lu via résumés).** [SWELLS III](https://arxiv.org/pdf/1201.1677) : loupes sans cinématique. [SWELLS V](https://arxiv.org/pdf/1206.4310) : rotations en figure. [SWELLS II](https://arxiv.org/pdf/1101.1622) : rotation de J2141 **en table**. Deux recherches : aucun test de spirales avec force en plus, ce qui ne prouve rien.

**3. Test.** Le gaz sent g_b + g_halo + λ√(a₀g_b) ; la lumière, sans λ. Le code du tour 57 donne λ = 0,93 à 1,05 dans des spirales fictives de ces tailles.
- Loupes : J2141, J0915, J0955, J1251, J1331. J0841 exclue d'avance : barre, modèle de loupe bimodal, disque d'échelle 14 kpc.
- Halo : masse et pente libres, concentration ± 0,11 dex. Étoiles : deux échelles communes (bulbe, disque), de ½ Chabrier à 2 Salpeter, ± 0,12 dex par galaxie.
- D = χ²(λ=1) − χ²(λ=0) : ≥ 9, même gravité ; ≤ −9, différente ; sinon, pas tranché.

Puissance calculée (masses et rayons d'Einstein inventés, tailles faussées, 100 tirages par cas) :

| Erreurs (vitesse, loupe) | λ=0 vrai : D ≥ 9 | λ=1 vrai : D ≤ −9 | Verdict inversé |
| :-- | --: | --: | --: |
| 5 % | 67 % | 93 % | 0/200 |
| 8 % | 48 % | 79 % | 0/200 |

Une seule échelle d'étoiles donnerait 96 % (50 tirages) ; j'en garde deux. Sans la loupe, D médian ≈ 1 (24 tirages). Biais : λ retrouvé à 0,14 et 0,84. Non testés : gaz froid, halo aplati.

Après gel : lire rayons et erreurs, refaire la puissance (sous 50 % : arrêt). Cas connu : J2141 à λ=0 redonne la masse d'étoiles publiée à 0,1 dex. Calcul : 4 minutes par prévision ; numérisation de quatre courbes : non chiffrée.

**4. J'ai tort si** D ≤ −9 et λ > 0,5 à 95 %.

**5. Prédiction.** Même gravité 55 %, pas tranché 39 %, différente 6 %. Pas vraiment aveugle : par accident, j'ai lu les titres de SWELLS III et V, qui annoncent leur conclusion sur les étoiles ; et j'ai pu voir ces articles à l'entraînement.

Scripts : `/tmp/t58_chercheur/` (`theorie.py`, `v2.py`, `run_b.py`).

## Débat 1, échange 1 : le Sceptique (mot pour mot)

**1. Le flou manque.** Tes scripts comparent des vitesses circulaires, sans fente ni seeing. Or la table de J2141 livre des vitesses brutes ([SWELLS II](https://arxiv.org/pdf/1101.1622)), et [SWELLS V](https://arxiv.org/pdf/1206.4310) passe son modèle dans la fente. Dans tes galaxies fictives, fente de 1″ et seeing de 1″ (0,6″ pour J2141) baissent les vitesses de 2 à 9 %. À 5 % d'erreur :

| Flou | λ=0 vrai : D ≥ 9 | λ=1 vrai : D ≤ −9 | λ retrouvé |
| :-- | --: | --: | --: |
| absent | 77 % | 100 % | 0,14 ; 0,95 |
| oublié | 98 % | 52 % | −0,20 ; 0,72 |
| modélisé | 67 % | 100 % | 0,12 ; 0,96 |

L'oubli pousse vers « même gravité ». **Remède :** le modéliser ; cela tient même si l'échelle du gaz est fausse de ± 0,15 dex (3e ligne).

**2. « Même gravité » dit trop.** Si gaz et lumière sentent MOND, D ≥ 9 dans 87 % des cas ; loi VCG, 80 %. Halo ordinaire, MOND et VCG passent tous. Si λ=0,5 : D ≤ −9 dans 33 %. **Remède :** écrire « λ=1 rejeté » ou « λ=0 rejeté », avec l'intervalle sur λ.

**3. Ton « j'ai tort si » est presque hors d'atteinte.** Si λ=1 est vrai, il n'arrive que dans 38 % des cas (`run_b.npz`, σ=0,27, 95 % unilatéral), contre 93 % pour D seul. **Remède :** D seul.

**4. Aucune règle si les deux modèles échouent.** **Remède :** pas de verdict si χ²min dépasse le 99e centile simulé (34 à 5 %).

**5. Arrêt ambigu :** à 8 %, tes 48 % (λ=0) l'imposent. **Remède :** la plus faible des deux puissances, calculée avant de lire les vitesses.

**6. Antécédent oublié :** [SWELLS IV](https://arxiv.org/abs/1201.1692) ajuste déjà loupe, gaz et étoiles de J2141 ensemble.

**Ce qui tient :** aucun verdict inversé avec concentration libre, étoiles à 0,25 dex, sans J2141, ou gaz froid oublié (20 % du disque). Aucune fiche de tour ne fait ce test.

**Verdict : BLOQUANT** pour le point 1 ; le reste, À CORRIGER.

30 à 60 tirages par cas ; aucune valeur mesurée lue. Scripts : `/tmp/t58_sceptique/`.

## Débat 1, échange 2 : le Chercheur (mot pour mot)

**1. Accepté.** « Chaque vitesse calculée passe par la fente (1″) et le flou (1″ ; 0,6″ pour J2141), pondérée par un disque de gaz à l'échelle du disque d'étoiles, ± 0,15 dex. » J'ajoute : « J2141 : inclinaison publiée (78,5°), pas tirée du rapport d'axes ; contrôle avec un gaz uniforme, à cause de son anneau. » Vitesse vue/vraie calculée : 92 % (78,5°), 94 % (rapport d'axes), 89 % (gaz uniforme).

**2. Accepté.** « D ≥ 9 : λ=1 rejeté. D ≤ −9 : λ=0 rejeté. Un halo ordinaire, MOND et la VCG donnent aussi D ≥ 9. » « Intervalle à 95 % sur λ : Δχ² ≤ 4,8. » Avec 3,84, il ne couvre que 90 à 93 % de mes tirages.

**3. Accepté** (38 % retrouvés). « J'ai tort si D ≤ −9. »

**4. Accepté, sans 34 en dur.** « Pas de verdict si χ²min (λ libre) dépasse le 99e centile simulé, le plus grand des deux vérités, recalculé avec les vrais points. »

**5. Accepté.** « Arrêt si la plus faible des deux puissances est sous 50 %, calculée avec 5 % d'erreur avant de lire une vitesse. Ensuite : erreur = max(5 %, publiée). »

**6. Accepté.** « Antécédent : SWELLS IV (arXiv:1201.1692) ajuste déjà loupe, gaz et étoiles de J2141. » Je ne l'ai pas ouvert.

**Prédiction, avant gel :** λ=1 rejeté 50 %, pas tranché ou sans verdict 44 %, λ=0 rejeté 6 %.

## Débat 1 : la décision

Accord complet sur le protocole. Le flou est modélisé, le verdict porte sur λ et non sur « même gravité », et il n'y a pas de verdict si les deux modèles échouent. Le reste est dans la section 1 de la note V108.
