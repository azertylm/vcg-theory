# Note V90 — Tour 40 : peut-on déjà exclure les trous noirs nés du Big Bang ?

[← V89](NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Idée de Valentin Richaud, réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 40.*

**D'où vient ce tour.** Au tour 39, des trous noirs de 10¹⁷ à 10²² g, nés dans la première seconde, restaient permis comme matière noire. LISA ne volera pas avant une dizaine d'années. Question : que disent les données **déjà publiques** ? Gemini a dressé une liste de tests, donné ses prédictions, et proposé une idée neuve, les reliques de Planck.

**Ce que Gemini n'a pas cité, trouvé avant tout calcul :**

- INTEGRAL/SPI, 16 ans (Berteaud et al. 2022) : limite publiée jusqu'à 4 × 10¹⁷ g, et non 1 à 2 × 10¹⁷ ;
- le télescope Hubble (arXiv:2503.03352) : dans la galaxie naine Triangulum II, des trous noirs de 10¹⁹ g ne pourraient pas être toute la matière noire (3,7σ), car ils auraient détruit des étoiles ;
- A. Loeb (arXiv:2408.10799) : les éphémérides du Système solaire excluraient 6 × 10¹⁸ à 10²² g ;
- Subaru 2026 (arXiv:2602.05840) : douze candidats trous noirs, que Mróz et Udalski identifient à des étoiles variables (arXiv:2604.00111) ;
- les bulles du Big Bang : un article de 2026 (Phys. Rev. Lett. 136, 171404) trouve que les anciens calculs surestimaient beaucoup le nombre de trous noirs ; un autre défend le mécanisme (« Reviving primordial black hole formation », Phys. Rev. D).

### Volet A — Le bas de la fenêtre : la lueur de Hawking

Rayonnement calculé de bout en bout, facteurs de corps gris compris, pour un trou noir immobile et pour une rotation de 0,9. Contrôles : puissance connue en photons sans rotation (3,36 × 10⁻⁵ en unités naturelles, Page 1976), et amplification maximale connue par la rotation (environ 4,4 % pour la lumière). Données : spectre de SPI en forme de halo de matière noire (Zenodo 6505275, CC BY 4.0), dont seuls les noms de fichiers ont été vus. Limite à 95 % sur la part de matière noire ; M_min est la masse où cette part vaut 1.

### Volet B — Le haut : Subaru vers Andromède

Nombre d'éclairs attendus en 39,3 heures : étoiles par tranche d'éclat (Niikura, reprises en 2026), taille des étoiles de 4 à 15 rayons solaires, halos des deux galaxies, seuil d'amplification 1,34, efficacité 0,5. Zéro éclair retenu, selon Mróz et Udalski. M_max : la masse où l'on attend 3 éclairs. Variantes : étoiles de 1 et de 2 à 5 rayons, efficacité de 0,3 et 0,7, diffraction.

### Volet C — La distance Terre–Mars (question 1 de Gemini)

Simulation : trous noirs lancés au hasard (densité locale 0,4 GeV/cm³, vitesses du halo), effet sur la Terre, Mars et le Soleil, pendant 10 et 20 ans, puis **réajustement** des orbites et de la masse du Soleil. Puis une ceinture de 300 astéroïdes de masses mal connues (30 %) réajustée aussi. Précision réelle : environ 1 m par point, 21 000 points (INPOP21a).

Détectable : signal sur bruit d'au moins 5, une fois tout réajusté, dans la moitié des tirages.

### Volet D — L'exclusion de Loeb tient-elle ?

Loeb compte la masse contenue dans 50 fois la distance Terre–Soleil. Mais une masse située **hors** d'une orbite n'agit presque pas sur elle. Dans la même simulation, j'ajuste une perte de masse du Soleil, comme le font les éphémérides, avec Mars puis Saturne (Cassini, 21 m). **Critère :** l'exclusion est confirmée si la dispersion de cette fausse perte dépasse la limite utilisée par Loeb, 5 × 10⁻¹⁴ M☉ par an.

### Volet E — Les bulles du Big Bang (question 2 de Gemini)

Calcul du retard de transition selon l'ancienne méthode (Gouttenoire et Volansky 2023) : quelle durée β/H donne toute la matière noire à 10²⁰ g ? Puis les ondes des bulles et du plasma, et le signal de LISA en 4 ans, comparés à ceux des simples rides (tour 39). Toujours cité avec la critique de 2026.

### Volet F — Les reliques de Planck (question 3 de Gemini)

Intégration de l'Univers rempli de micro-trous noirs qui s'évaporent, avec le nombre d'espèces qui varie. Masse maximale de départ pour que les restes fassent toute la matière noire, et fenêtre ouverte avec la limite sur les ondes. **Déjà vu :** le coefficient de Gemini pour cette limite est environ 7 fois plus bas que celui des articles (1,1 × 10⁻⁶ à 10⁴ g).

### Le décompte et mes parts

La fenêtre du tour 39 compte 5 facteurs dix (10¹⁷ à 10²² g). Une plage est fermée si mon propre calcul l'exclut à 95 %, ou si deux analyses publiées indépendantes l'excluent. Hubble (une seule galaxie, une seule équipe) est cité à part.

| Plage encore ouverte | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- |
| Au moins 4 facteurs dix | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |
| De 2 à 4 | 88,5 / 6,0 / 3,0 / 2,0 / 0,5 |
| Moins de 2 | 89,5 / 6,0 / 3,0 / 1,0 / 0,5 |

**Celle de Gemini** (départ 90,0 / 0,7 / 6,0 / 3,3 pour particules, hybride, trous noirs, MOND) : fenêtre ouverte, Mars bruité et réglage fin confirmés, 91,0 / 0,7 / 5,0 / 3,3 ; fenêtre entièrement fermée, 95,0 / 0,7 / 1,0 / 3,3 ; excès de Gaia DR4 et champ externe à plus de 4σ, ou détection d'ondes : hors de ce tour. Entre les deux premiers cas, la première ligne s'applique.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Q1 | M_min sans rotation : de 3 à 6 × 10¹⁷ g | 80 % |
| Q2 | Rotation 0,9 : M_min monte d'au moins 1,5 fois | 75 % |
| Q3 | M_max : de 2 à 20 × 10²² g | 70 % |
| Q4 | Mars, 10²⁰ g, 10 ans, orbites réajustées : écart médian de 0,1 à 2 cm | 70 % |
| Q5 | Aucune masse de 10¹⁷ à 10²² g n'est détectable aujourd'hui avec Mars | 75 % |
| Q6 | L'exclusion de Loeb n'est pas confirmée | 85 % |
| Q7 | Ancienne méthode des bulles, transition forte : β/H de 5 à 8 | 80 % |
| Q8 | LISA voit la queue des bulles à plus de 10 | 65 % |
| Q9 | Reliques : masse de départ maximale de 0,5 à 1,5 × 10⁶ g | 80 % |
| Q10 | Au moins 4 facteurs dix restent ouverts | 70 % |

**Prédictions de Gemini, notées ici :** M_min = 1,5 × 10¹⁷ g, de 0,8 à 2,5 (80 %) ; M_max = 4 × 10²² g, de 2 à 8 (75 %) ; Mars, écart médian de 1 à 15 cm (75 %) ; β/H de 5 à 10, pic entre 0,1 et 1 Hz, amplitude de 10⁻⁹ à 10⁻⁷ (70 %) ; LISA au-dessus de 10 pour les bulles, entre 1 et 30 pour le plasma (65 %) ; plafond des reliques à 1,0 × 10⁶ g (question, sans confiance). Sa prédiction sur le champ externe de SPARC n'est pas testée : la table de Chae et al. 2021 n'est pas accessible.

**Déjà connu, donc pas à l'aveugle :** les limites publiées citées plus haut ; Q1, Q3, Q7 et Q9 s'appuient dessus.
