# Débat du tour 62 : et si toute la matière noire se repousse ?

*2 janvier 2027. Les agents `vcg-chercheur` et `vcg-sceptique` ont été appelés sous leur nom. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.** Les messages sont recopiés mot pour mot.*

*Ce tour a été préparé l'après-midi (échange 1), puis lancé le soir, après la réponse de Gemini (échange 2).*

## Débat 1, échange 1 : le Chercheur

**1. Garder la question, remplacer le test.** Les comptages laissent une fenêtre aux deux réglages principaux. Avec ton critère, les halos permis valent 5 % (densité²) et 0,5 % (densité³) des galaxies (magnitude < −17) à z = 3,8, mais 59 % et 100 % à z = 2,1. Un petit grumeau sombre vu par effet de loupe date la répulsion directement. Surprise possible : la limite passerait de z = 24 à z ≈ 0,2.

**2. Question gelée :** la répulsion, allumée partout, laisse-t-elle vivre ces grumeaux (rayon r, masse M) ?
F = K/K_max, avec K_max = 2Gr²/π (densité²) ou 1,085 × 10⁻⁵ r⁵/M (densité³). Quelques secondes. Brouillon, 10⁸ soleils dans 3 kpc (supposé) : F = 210 et 520.

**3. Seuils,** rayon triplé, masse divisée par 3 : fermé si F ≥ 10 aux quatre réglages, ouvert si F < 3, sinon indécis. Ce qui change tout : un grumeau fait d'étoiles. Pour les comptages : un halo déjà né gonfle, mais sa galaxie peut briller encore (supposé).

**4. Côté récent :** seule SPARC l'exige, à z ≈ 0. Relancer le tour 57 avec `gyr=2.3` (environ 5 min) : fermé si moins de 90 % des galaxies sont couvertes dans les deux scénarios.

**5. Cas connus, retrouvés :** Draco (tour 60), table de Tinker à 2 %.
**Prédictions :** allumage plus ancien que z ≈ 0,2 fermé, 85 % (non aveugle) ; moins de 90 % au point 4, 80 % (aveugle).
**Antécédent :** [SHARP IX](https://arxiv.org/abs/2505.07944v2), titre seul, page non ouverte.

**Avant le gel :** y lire z, r, M et la lumière. Mes z (0,222 et 0,881, d'où `gyr`) sont de mémoire, non vérifiés. Relire V108 et V64, qui citent peut-être ces objets. Dans `/tmp/t62_chercheur/calc.py`, l'effondrement en densité³ est faux.

## Débat 1, échange 1 : le Sceptique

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

## Ce que j'ai vérifié entre les deux échanges

- **La matière noire non condensée se repousse aussi, 6 fois plus** (Sharma, Khoury et Lubensky, arXiv:1809.08286 : pression 4 g₃ n³ au-dessus de T_c, et 2/3 g₃ n³ à T = 0). Gemini le disait sans source.
- **L'objet H est fragile :** He et al. 2025 (arXiv:2506.07978) préfèrent une petite galaxie lumineuse et moins dense, sans l'affirmer.
- **Douze amas proches** ont une masse mesurée jusqu'au centre (Ettori et al. 2019, arXiv:1805.00035 ; Eckert et al. 2022, arXiv:2205.01110).

J'ai donc proposé aux deux agents de garder la question, mais de prendre les amas proches comme horloge.

## Débat 1, échange 2 : le Chercheur

**Je cède** sur les points 1 à 3 du Sceptique.

**1. Question.** Une répulsion de toute la matière noire, allumée partout à la même date, peut-elle laisser intacts les amas proches et donner un cœur superfluide à 90 % des galaxies ?

**2. Épreuves** (« collé », m = 1,3 eV, allumage lent ; avant lui, ni répulsion ni collisions)
- Réglages : m²/α = 0,5 ; 0,6 ; 0,7 ; 0,85 ; 1 ; 1,3 ; 2 eV² ; a₀ = 0,5 et 0,7 ; S aux deux bords du tour 56.
- Cas connus : g = f³ redonne 88 % ; boule froide à g = 6, rayon × 1,43.
- A1 : « toléré » si, après 9 milliards d'années, la perte médiane de masse totale des 12 amas est ≤ 30 % dans 0,05 et 0,1 R500. Contre-calcul sans simulation : 6Kρ³ ≤ ∫ρ dΦ.
- A2 : 10 milliards d'années si toléré (« tôt »), sinon 1,2 avec S × 8,3, même nombre de collisions (« tard »). 25 galaxies, puis 175 pour le meilleur de chaque.
- Verdict A, au meilleur réglage : fermée sous 50 %, ouverte dès 90 % avec S2 et S3, défavorisée sinon ; « sursis » si seul « tard » passe.
- B : aucun verdict.

**3. Peut tout changer**
- Le facteur 6. À la main, concentration supposée : répulsion/agitation ≈ 3 à 0,05 R500, ≈ 0,5 sans lui. Contrôle : g = 1.
- Condenser libère jusqu'à 2,5 Kρ² ; la borne `fm` (`/home/claude/vcg-theory/scripts/condense_v107.c`) suppose l'inverse.
- `/home/claude/vcg-theory/data/literature/paris_v44.yaml` n'a ni profil ni concentration des amas : à sourcer avant le gel, R500 compris (A644 incohérent).
- Si H est sans étoiles, « tôt » tombe.

**4. Prédictions** (aucune aveugle : estimations à la main, tour 57)
- 0,5 eV², juste après l'allumage : −50 % [35–65] dans 0,05 R500 ; confiance 75 %.
- Toléré dès 0,8 eV² [0,6–1,1] ; 65 %.
- « Tôt » : 85 % des galaxies [72–94] ; 65 %.
- Défavorisée 50 %, ouverte 22, sursis 18, fermée 10.

**5. À retirer :** H, « libre » (conclusion limitée à « collé »), m²/α < 0,5 (pire des deux côtés), et B : déjà 88 % en 10 milliards d'années (`/home/claude/vcg-theory/results/tour57_complet_v107.json`).

## Débat 1, échange 2 : le Sceptique

**BLOQUANT (1 et 2), levé dès que les phrases en italique sont dans la note et le script 176.**

Mes tests (/tmp/sceptique62) : halo simple, 1,4 × 10¹² soleils, 0,5 eV², conduction de mémoire.

1. **« Tard ».** Les douze amas sont vus il y a 0,64 à 1,19 milliard d'années, donc après un allumage à 1,2, quand la perte est maximale (mon halo : −59 % dans 50 kpc, puis −38 % à 10 milliards). Zone condensée : 22 kpc ; 60 avec le S × 8,3, oublié ; 22 à 0,64. *Tard : 0,64 milliard d'années, S × 15,6.*

2. **Départ des amas.** Le profil mesuré aurait déjà subi la répulsion : elle compte deux fois. La concentration ordinaire (tour 27) donne 30 % de masse en plus dans 0,05 R500, toute la tolérance ; sur mon halo, il en reste 7 % au plus. Sans galaxie centrale, il manque 8 à 13 % de la masse publiée. *Galaxie centrale ajoutée. Deux départs : concentration mesurée, puis + 0,113 dex ; perte comptée sur la masse publiée. Toléré : ≤ 30 % dans un cas ; « ouverte » : ≤ 10 % dans les deux.*

**À CORRIGER**

3. `verdict()` garde la meilleure des variantes gap 0 et 1. *« Ouverte » : les deux passent, amas compris.*
4. À 0,8 eV², mon cœur égale celui du tour 57 (88 %) : quatre galaxies (1σ) peuvent décider. *De 85 à 95 % : « à la limite ».*
5. Contre-calcul sans rayon ; à 0,02 R500, le rapport est 13 fois plus grand. *À 0,05 et 0,1 R500 ; au-dessus de 1, non toléré.*
6. Effacer « le plus favorable » : condenser pendant la montée garde 12 à 17 % de masse en plus.

**D'ACCORD :** g(f), énergie, condensation.

**Suite donnée :** les six points sont dans le protocole et dans le script 176 avant le gel. Pour le troisième, « ouverte » exige maintenant les deux traitements du gaz, amas compris. Je n'ai pas rappelé les agents : le blocage était levé par ces phrases.

## Débat 2, échange 1 : ce que j'ai soumis

Le verdict selon la règle écrite d'avance (« à la limite »), les chiffres du réglage retenu, les contrôles après coup, et cinq phrases à juger : 1. « Un interrupteur lié au temps n'est pas fermé par ce test : à la limite. » 2. « La loi publiée complète agrandit les cœurs (36 kpc au lieu de 27) et couvre 97 % des galaxies au lieu de 89 %, au même réglage. » 3. « La répulsion devrait être allumée depuis 2 à 3 milliards d'années au moins, et après z = 8 à 25. » 4. « Le point faible est le petit : aucun petit halo sombre et dense ne survivrait ; il faut le tester avec les quasars vus par effet de loupe. » 5. « Parts inchangées. »

## Débat 2, échange 1 : le Sceptique

**À CORRIGER** (phrases 2, 3, 4). Le verdict « à la limite » tient.

**Chiffre refait** : calcul statique, sans pas de temps ni conduction.

| 175 galaxies, 12 amas | Moi | Toi, conduction coupée | Toi, publié |
|:--|--:|--:|--:|
| Rayon où f = 0,5 (kpc) | 42,7 | 42,5 | 37,0 |
| S1 | 98,3 % | 98,3 % | 96,6 % |
| Perte à 0,05 / 0,1 R500 | 26 / 14 % | 26 / 14 % | 13 / 6 % |

Conduction non refaite ; sans elle, les amas tolèrent encore le réglage.

**Objections**
1. **Le gain vient de la colle.** Le gaz normal devrait sortir : à mi-rayon, libre parcours de 19 cœurs, répulsion de 2,8 fois la gravité. Gaz dehors (limite statique) : 24 à 28 kpc, S1 86 à 91 %, S2 échoue de peu (±0,062). À 0,6 eV² : 89 %, S2 et S3 passent, amas non testés. À lever : `run_loose` avec la loi complète.
2. **S1 relit le choix de S.** Au dernier point, 98 et 88 % des halos ordinaires sont déjà calmes (bords haut et bas, 122 galaxies) ; S1 vaut 97 et 89 %. À écrire.
3. **Le critère des amas oublie la force des phonons**, comptée dans les galaxies. Avec elle (départ mesuré) : 6 % d'écart au plus de 0,02 à 0,1 R500, 16 % avec Hartree-Fock. Sans elle : 30 % à 0,02. À ajouter.

**Sans gravité** : gains (départ +0,05 dex : 6 et −4,5 %), choix parmi 54 (96,0 % hors balayage), énergie d'allumage, `view` garde le ψ du tour 57 (effet : 0,002 dex). La pression du gaz est comptée : 98 % du total au bord. Avec f > 0,7, S1 = 90 %.

**Phrases**
1. Garder, avec « scénario collé ».
2. « Si le gaz normal reste collé, la loi complète agrandit les cœurs (36 kpc au lieu de 27) et couvre 97 % des galaxies au lieu de 89 % (bord bas : 89 au lieu de 83). »
3. « À ce réglage, la répulsion devrait agir depuis 2 à 3 milliards d'années au moins, 5 à 6 si les amas partent du profil mesuré. » Dire « non recalculé » pour z = 8 à 25.
4. « Après l'allumage, aucun petit halo dense ne survivrait. Une lentille à z = 0,5 ne teste qu'un allumage de plus de 5,2 milliards d'années. »
5. Garder.

Scripts : /tmp/sceptique62b/

**Suite donnée :** les trois phrases sont corrigées, et les trois objections sont dans la note (réserves et tableaux). La première, la « colle », reste à lever par une simulation où la matière non condensée peut sortir du condensat. Je n'ai pas rappelé le Chercheur, puisqu'il ne restait pas de désaccord. L'argument sur les galaxies naines a été ajouté ensuite : il n'a pas été relu par le second agent.

