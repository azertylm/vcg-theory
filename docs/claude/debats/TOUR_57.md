# Débat du tour 57 (note V107)

*Le débat 1, avant le protocole, n'a pas eu lieu : la règle des deux agents est arrivée pendant le tour. Le Sceptique était un agent général avec les consignes de `vcg-sceptique.md`, car l'agent nommé n'était pas chargé dans la session. C'est le même modèle d'IA que l'auteur du calcul : **relu par un second agent, pas vérifié de façon indépendante.***

## Débat 2, échange 1 : le Sceptique (mot pour mot)

**A. Chiffre principal refait : confirmé (NGC 3917).** Mon chemin n'a ni pas de temps ni chaleur rendue au gaz. Je pars de ma dérivation du lagrangien (même K : 5,716 × 10⁻⁸), d'un gaz au seuil dans la zone calmée et d'une enveloppe adiabatique, puis je cherche la masse qui conserve l'énergie.

| Zone calmée au départ | Cœur | Condensé |
| :-- | --: | --: |
| 30,7 kpc (mon calcul) | 45 kpc | 30 % |
| 27 kpc | 40 kpc | 26 % |
| Chercheur, « libre » | 42 kpc | 25 % |

Écart : +5 % en rayon, +20 % en masse. La chaleur rendue (i) et le zéro des phonons (ii) ne décident donc pas du cœur ; votre contrôle sans phonons donne aussi 42 kpc.

**B. Objections** (votre code relancé hors dépôt)

1. **« Collé » : un centre non condensé est compté comme superfluide.** Au meilleur réglage, 25 % des 175 galaxies ont un centre normal (rayon médian 3,1 kpc). `view` y applique quand même toute la force des phonons ; le script 166 la coupe sous f = 0,5. Avec cette coupure, sur 175 galaxies :

| Réglage « collé » | S1 (≥ 90 %) | S2 (≤ 0,06) |
| :-- | --: | --: |
| 0,31 ; S bas ; 1,3 eV | 86 % (dernier point condensé) | 0,149 |
| 0,5 ; S bas ; 1,3 / 3,2 eV | 89 / 87 % | 0,053 |
| 0,5 ; S haut ; 1,3 eV | 95 % | 0,081 |

Aucun ne passe : ce serait « partielle », part de 2,0 %. Sur les 25 galaxies du balayage, 0,5 ; S bas passe encore (92 % ; 0,048). *Levée :* une seule définition dans 165 et 166, puis les 5 réglages sur 175 galaxies.

2. **Hypothèse cachée : condensat conservé 10 milliards d'années.** Le couplage aux atomes brise cette conservation ([Mistele, arXiv:2009.03003](https://arxiv.org/pdf/2009.03003), lu à travers un résumé) : t ≈ 10⁸ ans × M_DM/M_b. À votre réglage, je trouve 1,5 × 10⁸ ans × M_c/M_b, soit 1,2 milliard d'années en médiane, et moins de 10 dans 95 % des galaxies. *Levée :* le citer en réserve majeure.

3. **S2 ne teste pas la condensation.** Sans halo ni simulation, g_b + √(a₀g_b) donne −0,016 ± 0,035 dex et passe. *Levée :* l'écrire.

4. **S1 est presque imposé.** S bas est défini comme la valeur qui calme 90 % des galaxies au dernier rayon mesuré. Avec des collisions 6,6 fois plus lentes : 48 et 76 %. *Levée :* l'écrire.

5. **Scénarios pas vraiment opposés.** Même halo, même rythme. « Collé » n'a les phonons ni dans sa dynamique ni dans son énergie (`etot_glued`) ; ils sont ajoutés à la lecture. *Levée :* le dire.

**C. « La réponse courte »**
- « Contient toutes les étoiles mesurées dans 94 à 97 % » : faux pour « collé ». Sans point mesuré en zone normale : 71 %.
- « Qui ne coûte rien » : non. Le gaz paie 9 % de |E₀| en médiane, jusqu'à 45 % (25 galaxies, « libre »).
- « La lumière passe » : ajouter « au-delà de 50 kpc ». Dans le cœur, elle voit 30 à 53 %.
- « Ne fait pas mieux qu'un halo ordinaire » (corps de la note) : il fait moins bien. Dispersion « collé » 0,22 contre 0,17 dex (175 galaxies).
- « Sans apport d'énergie » et « 24 → 9 % » : d'accord.

**Verdict : BLOQUANT** pour « ouverte » et la part de 2,5 %, à cause du point 1. Le cœur de 34 à 39 kpc tient, sous l'hypothèse du point 2.

