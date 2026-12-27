# Note V67 — Tour 17 : matière noire complète contre μ₂D, satellites de la Voie lactée

[← V66](NOTE_V66_TOUR_16_NAINES_ISOLEES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V68 →](NOTE_V68_TOUR_18_BINAIRES_GAIA.md)

**En une phrase :** La matière noire gagne de 38,1 (ln Z).

*Sections 34 et 35 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 34. Tour 17 — protocole et engagements avant le calcul (matière noire complète contre μ₂D, satellites de la Voie lactée)

*Écrit le 26 décembre 2026, avant tout code du tour 17, en réponse à Gemini. Les sections 1 à 33 restent figées.*

**La question.** Un seul modèle de matière noire, sans phase et sans réglage, décrit-il des satellites de la Voie lactée jamais testés ici mieux que μ₂D ?

**Ce que je savais avant d'écrire.**

- J'ai lu la liste avec un filtre qui cache les dispersions. J'ai vu les luminosités, les tailles, les distances et les barres d'erreur.
- **Ce test n'est pas aveugle.** Ces dispersions sont publiées, et j'en connais la plupart de mémoire, à peu près.
- On sait depuis au moins 2010 (McGaugh et Wolf) que les naines ultra-faibles s'écartent des prédictions de MOND. J'attends donc un échec net de μ₂D. Ce ne sera pas une découverte.
- Eridanus II a déjà servi au tour 16, dans la variante élargie.

### L'échantillon (règle de Gemini)

Satellites de la Voie lactée du catalogue de Pace (v1.1.3), avec une dispersion mesurée et L_V ≥ 10⁴ L☉. Sans les six du tour 14, sans Sagittarius, sans les deux Nuages de Magellan. La coupe porte sur la luminosité, jamais sur la dispersion.

**Onze satellites :** Antlia II, Boötes I, Boötes III, Canes Venatici I, Canes Venatici II, Carina, Centaurus I, Eridanus II, Hercules, Leo I, Leo II. La clause de secours ne sert pas.

**Échantillon étendu (hors verdict) :** jusqu'à L_V ≥ 10³ L☉, avec un terme pour les étoiles binaires. Minor et al. (2010) donnent un gonflement d'au plus 30 % entre 4 et 10 km/s. J'applique un facteur uniforme entre 1 et 1,3 sous 10⁴ L☉, car je ne sais pas quelles naines ont plusieurs époques d'observation.

**Un biais à signaler.** Le catalogue donne une simple limite supérieure pour plusieurs naines faibles. Les écarter favorise le modèle A, qui prédit des dispersions plus fortes. Une variante de l'échantillon étendu les inclura.

### Les deux modèles

- **A, matière noire complète.** Masse du halo par Moster et al. (2013), concentration par Dutton et Macciò (2014), avec leurs dispersions. Forme du halo par Di Cintio et al. (2014) selon X = log₁₀(M★/M_halo), et NFW pour X ≤ −4,1. Marées par les traces de Peñarrubia et al. (2010), dont les exposants publiés à γ = 0 ; 0,5 et 1 sont interpolés sur la pente interne. Masse liée par la loi radiale de Han et al. (2016).
- **R₂₀₀ de la Voie lactée :** pour une masse de 1,0 × 10¹² M☉. Variantes : 0,7 et 1,5 × 10¹².
- **B, μ₂D partout.** a₀ = 0,77 × 10⁻¹⁰, champ externe de la Voie lactée, vitesse commune et autres nuisances du tour 14. Variante : McGaugh à 1,20.
- **Commun aux deux :** Υ_V = 2 ± 0,15 dex, facteur d'anisotropie 1 ± 0,12, même vraisemblance, évidence intégrée. Aucun paramètre n'est ajusté sur ces satellites.
- **Témoins, avant de lire les dispersions :** 1 000 faux échantillons tirés de chaque modèle.

**Contrôle de Gemini (hors verdict) :** corrélation de rang entre ln(σ observée/σ de A) et le péricentre publié par Pace, Erkal et Li (2022), avec le Grand Nuage. Centaurus I n'est pas dans leur table : le calcul porte sur dix satellites.

**Une précision que j'ajoute à la règle de Gemini.** Un écart de plus de 4σ en A est dit « expliqué par le péricentre » si A surestime la dispersion et si le péricentre publié est inférieur à 50 kpc.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | A : χ²/N entre 0,8 et 2,6 (centre 1,5) | 78 % |
| U2 | B : χ²/N entre 12 et 50 (centre 28) | 70 % |
| U3 | A moins B : entre 60 et 260 en ln Z (centre 140) | 72 % |
| U4 | A gagne nettement, au sens de la règle de Gemini | 82 % |
| U5 | Gain de DC14 sur le NFW avec marées : entre −0,5 et +6 (centre 2,5) | 72 % |
| U6 | A surestime entre 4 et 8 satellites sur 11 | 70 % |
| U7 | B sous-estime au moins 10 satellites sur 11 | 85 % |
| U8 | Le pire satellite pour A est Antlia II ou Boötes III | 75 % |
| U9 | Le pire satellite pour B est Boötes I, Boötes III ou Antlia II | 85 % |
| U10 | Corrélation avec le péricentre non significative (p > 0,05) | 78 % |
| U11 | Échantillon étendu : A moins B entre 100 et 400 | 65 % |
| U12 | A est un bon modèle en valeur absolue : au moins 1 % des témoins font pire que les données | 60 % |

**Notre désaccord :** Gemini attend χ²/N = 7,5 pour B, moi 28. Les barres d'erreur sont petites et le champ externe est fort.

### Les paris de Gemini (intervalles à 80 %)

- Nombre de satellites : 11 [8 ; 15].
- A : χ²/N 1,9 [1,0 ; 3,4] ; 60 % de satellites surestimés [40 ; 80].
- B : χ²/N 7,5 [3,5 ; 18] ; 85 % de satellites sous-estimés [65 ; 100].
- A moins B : +28 [+10 ; +65]. Gain de DC14 : +1,5 [−2 ; +6].
- Hors verdict : corrélation +0,35 [−0,10 ; +0,75] ; échantillon étendu +55 [+20 ; +120].

Cela fait neuf paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 88 / 4 / 6 / 2 pour particules, hybride, trous noirs primordiaux, MOND pur). Écarts en ln Z.

| Issue | Condition | Nouveau partage |
| :--- | :--- | :--- |
| A gagne nettement | A − B ≥ 5, χ²/N de A ≤ 2,5, aucun écart de plus de 4σ inexpliqué | 90,5 / 2,5 / 6 / 1 |
| A gagne un peu | A − B entre 2 et 5, ou ≥ 5 avec χ²/N de A entre 2,5 et 3,5 | 89 / 3,5 / 6 / 1,5 |
| B gagne nettement | B − A ≥ 5, χ²/N de B ≤ 2,5 | 85 / 3 / 6 / 6 |
| A échoue | χ²/N de A > 3,5, sans victoire nette de B | 86 / 5 / 6 / 3 |
| Indécis | écart sous 2, les deux χ²/N ≤ 3,5 | inchangé |

**La mienne** (départ : particule 86, hybride 7, MOND et autres 7), avec les mêmes conditions.

- A gagne nettement : particule +1, hybride −0,5, MOND et autres −0,5. C'est peu, parce que je m'y attends.
- A gagne un peu, ou indécis : rien.
- B gagne nettement : MOND et autres +5, particule −4, hybride −1.
- A échoue : hybride +2, MOND et autres +2, particule −4.

**Ce que ce tour ne dira pas.** Un succès de A ne réfute pas la VCG : elle a aussi une phase φ = 0, qui se comporte comme de la matière noire froide. Il dirait seulement que la phase φ = 1 n'est pas utile pour ces satellites. L'appui principal de φ = 1 reste les courbes de rotation des spirales.

## 35. Tour 17 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 34 (commit a66fd7f).*

- Modèles et témoins : `scripts/53_tour17_modeles_v44.py` → [`results/tour17_temoins_v44.json`](../results/tour17_temoins_v44.json), publiés au commit f11efc5, avant la lecture des dispersions.
- Duel : `scripts/54_tour17_duel_v44.py` → [`results/tour17_duel_v44.json`](../results/tour17_duel_v44.json).
- Contrôles ajoutés après coup : `scripts/55_tour17_controles_v44.py` → [`results/tour17_controles_v44.json`](../results/tour17_controles_v44.json).

**En bref.**

- **La matière noire gagne nettement** sur les onze satellites : +38,1 en ln Z. χ²/N vaut 2,09 pour elle et 9,57 pour μ₂D.
- **Gemini a ses neuf paris justes.** J'avais prévu un échec de μ₂D trois fois trop fort.
- **Ce sont les marées qui comptent, pas les cœurs.** Le cœur de Di Cintio n'apporte rien ici (−0,4).
- **Mais ce même modèle, sans rien changer, efface aussi l'avance de μ₂D sur les naines isolées à gaz du tour 16** (contrôle ajouté après coup).

### Le duel

Dispersions en km/s. Dernière colonne : ln Z de A moins ln Z de B.

| Satellite | σ observée | σ en A | Tension | σ en B | Tension | Écart |
| :--- | --: | --: | --: | --: | --: | --: |
| Antlia II | 5,98 | 13,0 | 2,0σ | 1,6 | 4,7σ | +9,4 |
| Boötes I | 4,00 | 6,0 | 1,4σ | 0,7 | 6,1σ | +19,0 |
| Boötes III | 1,69 | 6,1 | 2,3σ | 0,4 | 1,5σ | −2,0 |
| Canes Venatici I | 7,66 | 9,5 | 1,0σ | 3,4 | 4,4σ | +10,1 |
| Canes Venatici II | 5,28 | 4,2 | 0,8σ | 1,5 | 3,7σ | +6,4 |
| Carina | 6,60 | 7,6 | 0,5σ | 4,0 | 1,7σ | +1,1 |
| Centaurus I | 4,20 | 4,6 | 0,4σ | 1,2 | 4,6σ | +10,9 |
| Eridanus II | 6,90 | 7,5 | 0,2σ | 2,6 | 4,1σ | +8,1 |
| Hercules | 2,25 | 5,8 | 2,8σ | 1,2 | 1,5σ | −2,9 |
| Leo I | 9,29 | 6,7 | 1,1σ | 9,3 | 0,1σ | −1,7 |
| Leo II | 7,53 | 6,4 | 0,8σ | 5,1 | 2,4σ | +2,2 |

- **A surestime 8 satellites sur 11**, mais aucun n'est à 3σ. Les pires sont Hercules et Boötes III.
- **B sous-estime 10 satellites sur 11**, dont 6 à plus de 3σ. Pour limiter les dégâts, l'ajustement voudrait une vitesse de la Voie lactée de 56 km/s au lieu de 175.
- **μ₂D fait mieux que A sur trois satellites :** Boötes III, Hercules et Leo I. Pour Leo I, sa prédiction est presque exacte.
- **McGaugh à 1,20 échoue aussi** (χ²/N = 8,07). Cet échec n'est pas propre à μ₂D.
- **Aucun satellite ne décide seul :** en retirant n'importe lequel, l'écart reste d'au moins +30,3.

### Les variantes de A

| Modèle | χ²/N | Surestimés (sur 11) | Écart avec B (ln Z) |
| :--- | --: | --: | --: |
| **A, principal** | 2,09 | 8 | +38,1 |
| NFW avec marées, sans cœur | 2,25 | 10 | +38,5 |
| Cœur de Di Cintio, sans marées | 6,68 | 8 | +14,1 |
| Voie lactée à 0,7 × 10¹² M☉ | 2,25 | 8 | +37,3 |
| Voie lactée à 1,5 × 10¹² M☉ | 1,92 | 8 | +39,0 |
| 0,4 dex sur la masse du halo | 1,40 | 8 | +39,5 |

- **Sans marées, A serait mauvais.** Les marées apportent 24 en ln Z.
- **Le cœur ne change presque rien.** Il aide un peu Carina, Antlia II et Canes Venatici I. Il abîme Leo I et Leo II.

**Les témoins, calculés avant de lire les dispersions.** Si A est vrai, l'écart attendu est de 156 ± 51. Si B est vrai, de −55 ± 8. Les données donnent +38.

- B est donc exclu dans ce cadre, sous ses propres hypothèses.
- **A n'est pas parfait non plus.** L'écart est plus petit que ce qu'il annonce, en partie parce que Boötes III et Hercules ont des dispersions très basses. En qualité absolue, 2,7 % seulement des témoins de A font pire que les données.

### Les contrôles prévus, hors verdict

- **Péricentre :** corrélation de +0,32 sur dix satellites, non significative (p = 0,37). Le signe est celui attendu par Gemini.
- **Échantillon étendu (31 satellites) :** +99,8 avec le terme des étoiles binaires, +116,5 sans. Avec les quatre limites supérieures en plus : +91,0. Les ultra-faibles confirment le verdict. Sans le terme des binaires, χ²/N vaut 1,35 pour A et 9,43 pour B.

### Contrôles ajoutés après coup

- **La piste du tour 16 : un cœur partout.** Sur ces satellites, il ne gagne que +1,5 sur A. Il aide les plus diffus et abîme les plus denses (Canes Venatici II, Centaurus I, Leo II). Pas de quoi remplacer Di Cintio.
- **Le modèle A, sans rien changer, sur Andromède :** χ²/N passe de 2,07 à 1,63. Le cœur y apporte +5,4.
- **Le modèle A sans marées, sur les 13 naines isolées du tour 16.** C'est le contrôle le plus important pour la VCG.
  - Avec gaz, φ = 1 battait le halo sans cœur de 8,9. Face à A, elle perd de 5,4.
  - Cette avance de A vient de Phoenix et d'IC 1613. Sur les huit autres naines à gaz, c'est l'égalité (+0,8 pour φ = 1).
  - Sur les 13 naines, A bat « tout en φ = 1 » de 12,2 et la règle R1 de 8,5, sans aucune règle de phase.
- **Réserve.** Ces deux jeux étaient déjà connus. A n'y a pas été ajusté, mais ce ne sont pas des tests neufs.

### Verdicts : 8 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| U1 | A : χ²/N entre 0,8 et 2,6 | 2,09 | ✓ |
| U2 | B : χ²/N entre 12 et 50 | 9,57 | ✗ |
| U3 | A moins B : 60 à 260 | +38,1 | ✗ |
| U4 | A gagne nettement | oui | ✓ |
| U5 | Gain de DC14 : −0,5 à +6 | −0,42 | ✓ |
| U6 | A surestime 4 à 8 satellites | 8 | ✓ |
| U7 | B sous-estime au moins 10 satellites | 10 | ✓ |
| U8 | Pire satellite pour A : Antlia II ou Boötes III | Hercules | ✗ |
| U9 | Pire satellite pour B : Boötes I, Boötes III ou Antlia II | Boötes I | ✓ |
| U10 | Corrélation non significative | p = 0,37 | ✓ |
| U11 | Échantillon étendu : 100 à 400 | +99,8 | ✗ |
| U12 | Au moins 1 % des témoins font pire | 2,7 % | ✓ |

**Paris de Gemini : neuf justes sur neuf.** Plusieurs sont tout près du centre : χ²/N de A (1,9 annoncé), corrélation (+0,35 annoncé), nombre de satellites (11).

**Pourquoi je me suis trompé.** Je citais de mémoire des dispersions trop anciennes. Le catalogue donne maintenant 1,69 km/s pour Boötes III et 2,25 pour Hercules, bien moins que mes souvenirs. Ces deux naines auraient pesé lourd contre μ₂D.

### Mises à jour, selon les règles écrites d'avance

- **Gemini :** particules 88 → **90,5 %**, hybride 4 → **2,5 %**, trous noirs primordiaux 6 %, MOND pur 2 → **1 %**.
- **Moi :** particule 86 → **87 %**, hybride 7 → **6,5 %**, MOND et autres 7 → **6,5 %**. Énergie noire inchangée des deux côtés.

**Ce qu'il faut retenir pour la VCG.**

- Sur les satellites, la phase φ = 1 n'est pas utile. Ce n'est pas une réfutation : la VCG peut les mettre en φ = 0.
- Sur les naines isolées à gaz, son avance du tour 16 dépendait d'un halo sans cœur. Face à un cœur publié, il n'en reste rien.
- L'appui de φ = 1 repose donc surtout sur les spirales de SPARC, et sur la régularité de leurs courbes. Là aussi, les halos de Di Cintio faisaient mieux ou jeu égal, selon le modèle de bruit (tours 2 à 10).

**Limites.** Équilibre supposé. Étoiles arrachées par les marées non modélisées. Masse de la Voie lactée fixée, avec deux variantes. Dispersions connues, à peu près, avant les paris. Eridanus II avait servi au tour 16.

**Score cumulé :** 110 prédictions justes sur 159 (tour 17 : 8 sur 12). Gemini : 73 sur 101 depuis le tour 4.

