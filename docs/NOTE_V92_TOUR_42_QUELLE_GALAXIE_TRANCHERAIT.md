# Note V92 — Tour 42 : quelle galaxie trancherait la question des trous noirs du Big Bang ?

[← V91](NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 42.*

**D'où vient ce tour.** Gemini a répondu au message reformulé, sans connaître mes résultats du tour 41. Il propose deux pistes que je peux calculer : d'où vient le facteur 2 sur les bulles (tour 40), et refaire le test de Hubble sur plusieurs galaxies.

**Déjà visible avant ce protocole :**

- **La critique de Loeb existe déjà.** Cline (arXiv:2409.01993, septembre 2024) montre que son exclusion ne tient pas. Gemini l'a trouvée ; je l'avais manquée. Mon résultat du tour 40 n'est donc pas nouveau.
- **Les estimations de Gemini sur la capture contiennent les miennes :** 0,4 à 0,9 ; 1,1 à 2,2 ; 1,7 à 3,5 trous noirs pour 0,2 ; 0,5 ; 0,8 M☉. Même accord sur la durée de vie et sur le maillon faible (la galaxie).
- **James Webb a compté plus de 10 000 étoiles dans Boötes I** (Ding et al. 2026, arXiv:2605.15069) : pente −1,60 ± 0,04, ou −1,31 ± 0,07 puis −1,99 ± 0,2 au-dessus de 0,47 M☉. Cette galaxie a un facteur η de 0,004 seulement : les trous noirs n'y feraient rien. C'est un témoin.

### Volet A — Le facteur 2 des bulles

Je réécris le calcul de zéro, d'après les équations 7, 11, 12, 13 et C1 à C8 de Gouttenoire et Volansky 2023, avec un intégrateur à précision contrôlée. Comparaison de ln P à β/H = 4, 5, 6, 7 et 8, pour un seuil de 0,45 et de 0,50 et α = 100 :

- **mon ancien script est faux** si le nouveau calcul retrouve la formule publiée à 15 % près : je corrige alors la note V90 ;
- **mon ancien script est confirmé** si les deux calculs s'accordent à 15 % près : je cherche alors laquelle des causes de Gemini redonne la formule (critère de départ, volume du cône, convention, instant d'effondrement).

### Volet B — Le témoin de James Webb

L'ajustement du tour 41 (pentes de dix galaxies), avec Boötes I mesurée par James Webb à la place de Hubble. Une seule pente de naissance, commune à toutes ; un décalage propre à chaque équipe (0,2) ; une dispersion naturelle libre. Trois densités : publiée, halo pointu, halo à cœur.

### Volet C — La prévision

Pour chaque galaxie naine du catalogue à moins de 100 kpc, plus faible que M_V = −7,7, dont la dispersion est mesurée : à combien de σ écarterait-on « toute la matière noire » (f = 1) si c'est faux ?

- Répartition des étoiles de naissance : celle de Boötes I selon James Webb, de 0,2 à 0,8 M☉.
- Nombre d'étoiles : 1,04 par masse solaire d'étoiles (moyenne de Triangulum II et Segue 1), au plus 10 000 par galaxie.
- Inconnues : les deux pentes (écart de 0,2 entre galaxies, plus l'erreur du témoin), et η (erreurs sur la dispersion et la taille, plus 0,2 pour le halo).
- **Calage sur l'article publié :** Triangulum II doit donner 3,7σ et Segue 1 un peu moins de 2σ avec le témoin de Hubble (Reticulum II). Un seul facteur de calage, fixé sur Triangulum II, s'applique à toutes.
- Trois densités, comme au volet B. **Officielle : halo pointu.** Les galaxies à simple plafond sont comptées à part.

| Total des galaxies à dispersion mesurée, halo pointu | Verdict |
| :--- | :--- |
| 5σ ou plus | la question est tranchable |
| de 3 à 5σ | un indice sérieux, pas plus |
| moins de 3σ | insuffisant |

**Mise à jour des parts :** la prévision ne change rien. Seul le volet B peut le faire : si Δχ² ≥ 9 contre f = 1 avec le halo pointu, les trous noirs passent de 2,5 à 2,0 et les particules de 88,0 à 88,5. La baisse est petite, car ce test ne touche pas les masses au-dessus de 2 × 10²⁰ g.

### Prédictions

| | Prédiction de Gemini, tirée de sa réponse | Juste si |
| :--- | :--- | :--- |
| G1 | Ses trois fourchettes de capture | mes valeurs du tour 41 y sont |
| G2 | Durées de vie sans frein : 22–90, 57–230, 100–400 millions d'années | les fourchettes recouvrent les miennes |
| G3 | Étape la plus fragile : la densité de la galaxie | même conclusion au tour 41 |
| G4 | Le facteur 2 vient d'une de ses quatre causes (60 %) | la cause est trouvée et figure dans sa liste |
| G5 | Galaxies utiles : Ursa Major II, Segue 1, Boötes I, Tucana III | trois sur quatre dépassent 1σ, densité publiée, toutes les étoiles |
| G6 | Le test sera confirmé ou infirmé sur plusieurs galaxies d'ici 2031 (75 %) | 5σ au total sans Triangulum II, halo pointu |

G1 à G3 étaient vérifiables avant ce protocole ; je les compte car Gemini n'avait pas vu mes chiffres.

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| E1 | Le nouveau calcul des bulles confirme mon ancien script | 60 % |
| E2 | Je trouve l'origine du facteur 2 | 35 % |
| E3 | Avant calage, ma méthode donne 2,8 à 4,8σ pour Triangulum II | 65 % |
| E4 | Boötes I et Ursa Major II : moins de 1σ chacune, même avec toutes leurs étoiles | 90 % |
| E5 | Meilleure galaxie à dispersion mesurée : Segue 1 | 45 % |
| E6 | Halo pointu, galaxies mesurées : 3σ ou plus au total | 50 % |
| E7 | Halo à cœur : moins de 2σ au total | 80 % |
| E8 | Volet B, halo pointu : Δχ² sous 9 | 70 % |
