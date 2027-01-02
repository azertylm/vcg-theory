# Débat du tour 60 (note V110)

*Les agents `vcg-chercheur` et `vcg-sceptique` ont été appelés sous leur nom. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.***

## Débat 1, échange 1 : le Chercheur (mot pour mot)

**1. Trois pistes**
- **A. Les atomes règlent-ils la matière noire ?** Une cause qui calmerait la poussière, avec de la vraie masse, donc ressentie par la lumière.
- **B. Le superfluide dans l'Univers jeune.** Calculé ici : un condensat de 73 kpc (pression en ρ²), s'il existait déjà à z = 3 400, aurait une pression de 0,21 ρc². Cela peut fermer la version à deux champs sans simulation.
- **C. Galaxies sans matière noire (DF2, DF4).** Absentes de nos notes, mais la VCG accepte les deux réponses : test faible.

**2. Mon choix : A**

**Question.** Si la matière noire n'agit qu'en touchant les atomes, peut-elle savoir combien il y a d'étoiles ?

**Publié** (lu à travers un résumé automatique). [Famaey, Khoury et Penco](https://arxiv.org/pdf/1712.01316) et [leur suite](https://www.arxiv.org/pdf/1912.07626) tirent la loi en a₀ d'un échange d'énergie avec les atomes, étoiles et gaz à égalité. Aucun ajustement à SPARC vu. Le tour 53 ne testait qu'un frottement.

**Test** (5 minutes, SPARC seul)
- Géométrie, calculé ici, type Voie lactée : 3 particules sur un milliard touchent une étoile en 10 milliards d'années. Il faudrait un échange tous les 50 millions d'années.
- Mesure de w, poids des étoiles face au gaz : V² = V²_bar + √[K a₀ G (M_gaz + w M_étoiles)], K libre.
- Cas connus : 2 × 10⁻¹⁴ eV/s par atome (éq. 9.12), retrouvé. Sur 149 galaxies à vitesses fictives, w ressort à 0,00 (+0,03) si le gaz agit seul, à 1,02 ± 0,15 à égalité.

**J'aurais tort si** w < 0,3 à 95 %, ou si la section 10 du premier article contient une force à longue portée. Contacts fermés si w > 0,3 à 95 %. Sinon, indécis.

**Pari.** w entre 0,5 et 1,2 : 85 %. Contacts fermés : 90 %.

**Réserves.** Test non aveugle (relation de Tully-Fisher connue). Gaz moléculaire absent de SPARC : variante à prévoir.

**Gain.** Un échec écarte d'un coup frottement, chauffage et refroidissement par contact.

`/tmp/t60_chercheur/poids.py`

## Débat 1, échange 1 : le Sceptique (mot pour mot)

**B, reformulée. Pas A.**

**Contre A**
1. Ton « j'aurais tort si » dépend de la section 10 du [premier article](https://arxiv.org/pdf/1712.01316). Son titre, « Gas versus Stars », est ta question. Je n'ai pas pu la lire (page coupée), toi non plus apparemment. **Lève :** la lire.
2. Issue connue : toute loi qui ne voit que la masse totale donne w = 1, MOND et VCG compris. Ta géométrie ferme les contacts, pas SPARC.

**Antécédents de B** (lus via résumés)
- [Li et al.](https://arxiv.org/pdf/1310.6061), égalité matière-rayonnement : leur limite, convertie par moi, laisse 5,0 kpc ; 16 avec un seuil dix fois plus lâche.
- [Hartman et al.](https://arxiv.org/pdf/2108.07496) : dès 1 kpc, rejet à 2,4σ, sensible à l'a priori.
- [Mistele](https://arxiv.org/pdf/2009.03003) laisse ces échelles de côté.

Couvrir 90 % des courbes de SPARC demande 43 kpc ; 5 kpc en couvrent 17 %.

**À corriger dans B**
1. **73 kpc est le raccord au halo, pas le bord.** Avec ses paramètres (6,4 µeV ; λ₄ = 1,7 × 10⁻²⁰), je retrouve ce raccord (68 à 72) et un bord à 156 kpc. Ta formule donne 0,97 ; l'équation relativiste, 0,21. Ton 0,21 est un hasard.
2. **« S'il existait déjà » décide de tout.** Mistele suppose des particules non condensées à grande échelle. Or la répulsion y reste : ⟨n²⟩ ≥ ⟨n⟩², et je trouve 2,00 fois plus avec des ondes aléatoires. **Lève :** un couplage qui change, avec sa cause.
3. **Seuil :** 0,001 est arbitraire. Prendre la croissance à z = 3.
4. À répulsion constante, c'est presque joué d'avance. L'inconnue est la date d'allumage : après z ≈ 4 à 6 avec ses paramètres (calcul simplifié).
5. La matière noire froide passe : réussir ne prouverait rien.

**Question à retenir :** « Avec une répulsion assez forte pour couvrir 90 % de SPARC, les galaxies naissent-elles, matière noire condensée ou non ? Sinon, quand doit-elle s'allumer ? »

**Verdict : BLOQUANT pour A. B : À CORRIGER, points 1 à 3.**

Scripts : `/tmp/t60_sceptique/`

## Débat 1, échange 2 : le Chercheur (mot pour mot)

**J'accepte B et retire A.**

**Tes idées**
- Deux versions ensemble : oui, seul l'exposant change.
- Allumage publié ([Berezhiani et Khoury](https://arxiv.org/pdf/1507.01019), lu par résumé) : Λ et α varient en (T/T_c)^(1/4), loi posée, non déduite. Leur a₀ dépend alors de la vitesse (§ 7.3) : SPARC peut le tester.
- C'est bien la bascule : la répulsion doit rester éteinte dans Draco.

**1. Question.** Une même répulsion peut-elle couvrir 90 % des courbes de SPARC, laisser naître les petites structures vues à z = 3 et épargner Draco, allumage publié compris ?

**2. Données.** DESI (arXiv:2601.21432, au dépôt), z = 3, k = 0,009 s/km : 0,379 ± 0,032 ; pente −2,309 ± 0,019. Matière froide, tour 50 : 0,352 et −2,299. SPARC : 43,4 kpc. Draco : LVDB ; la loi seule y échoue de 6,8σ (tour 14).

**3. Équations** (5 minutes)
- P = Kρ^γ ; c_s² = γKρ^(γ−1). γ = 2 : K = 2GR²/π, R = 43,4 et 156 kpc. γ = 3 : K du tour 57.
- δ̈ + 2Hδ̇ = 4πGρδ − c_s²k²δ_mn/a², allumée à z_a ; atomes sans pression.
- a₀ ∝ V^s ; allumage publié : s = 0,5 (déduit ici).

**4. Seuils**
- A : Δχ² ≤ 4. B : c_s² ≤ 3σ² dans Draco. C (un champ) : s > 0,25 à 95 %, pour Υ = 0,4, 0,5 et 0,6.
- Fermé : aucun réglage ne passe A et B, et s < 0,25 partout. Ouvert : un réglage passe tout ; j'aurais tort. Sinon, indécis.

**5. Cas connus, retrouvés**
- Croissance freinée : 0,98506 contre 0,98500 (formule).
- Vitesses fictives : s = −0,08 ± 0,08 pour 0 ; 0,42 ± 0,07 pour 0,5.

**6. Prédictions**
- Répulsion constante : Δχ² > 100 (95 %).
- 43,4 kpc : allumage permis seulement après un z de 15 à 30 (75 %).
- s entre −0,25 et 0,20 (75 %).

**J'accepte** ses points 1 à 5 ; mon 0,21 était un hasard. Condensé pour juger, non condensé en variante (pression × 2 ou × 6).

**Je refuse** « toi non plus » : section 10 lue, par résumé. Et une simple date : dans Draco, c_s vaudrait 1 300 km/s pour σ = 9,5 (estimé ici). B est donc presque joué ; C ne l'est pas.

**À lire avant de geler** (trouvés, non ouverts) : [croissance linéaire](https://ar5iv.labs.arxiv.org/html/2001.02591), [structures](https://arxiv.org/pdf/2409.02953).

## Débat 1, échange 2 : le Sceptique (mot pour mot)

**1. « Ouvert » est impossible.** B échoue à tous tes réglages : 1 348 à 35 570 km/s (ton script) pour 16,5 permis. Et la théorie ne prédit pas cette densité : ses auteurs disent les naines superfluides, et invoquent pour Draco des marées ou des intrus. **Lève :** sortir B du verdict.

**2. « Fermé » dit trop.** Λ ∝ x^(−p) et α ∝ x^(2p/3) gardent a₀ constant ; dès p = 0,26, tout s'éteint assez dans le cosmos. Un allumage qui sature échappe aussi à C. **Lève :** deux verdicts séparés.

**3. Biais de C à corriger d'avance.** Si s vrai = 0,15, « fermé » sort à 77 % en brut, 34 % corrigé.

**Doutes de la session**
- s = 0,5 : le Chercheur a raison. [L'article](https://arxiv.org/pdf/1507.01019), lu deux fois par résumé (fractions abîmées), ne montre pas de racine ; avec elle, Λ baisserait de 60 fois, pour 2 500 voulus. Le § 7.3 accepte que a₀ varie.
- [Banerjee et al.](https://ar5iv.labs.arxiv.org/html/2001.02591) (lu en partie) : croissance accélérée par les atomes, sans Lyman-α. [Tema](https://arxiv.org/pdf/2409.02953) : aucun spectre. A reste à faire.
- C n'a presque rien d'aveugle : ne pas compter sa prédiction.
- Seraient fermées : répulsion constante et loi publiée. Resteraient les lois du point 2, sans cause connue (moratoire V81).

**À écrire** (mes valeurs : calcul simplifié)
- A, répulsion constante, phonons négligés : fermée si Δχ² > 4. Je trouve 0,37 kpc au plus (ρ²) ; allumage après z = 25 (43 kpc) ou 8 (156 kpc).
- A, loi publiée : κ_Λ = 10⁴, puis libre. Chez moi 10⁴ échoue ; il faut 2 à 5 × 10⁵ au réglage du tour 57, plus de 10⁶ aux valeurs des auteurs.
- C : s_c = s + 0,08 ; loi publiée rejetée si s_c + 1,64σ < 0,41 pour les trois Υ. C'est sa plus petite prédiction chez moi (0,41 à 0,58 selon les halos) ; 0,25 n'a pas de base.

**Verdict : BLOQUANT** (1 et 2), levé par ces lignes.

Scripts : `/tmp/t60_sceptique/e2_*.py`

## Débat 1 : la décision

- **La piste B l'emporte :** la répulsion dans l'Univers jeune. Le Chercheur a retiré la sienne.
- **Les deux objections bloquantes sont levées :** Draco sort du verdict, et il y a deux verdicts séparés, l'un pour la répulsion constante, l'autre pour la loi publiée.
- **Je garde les valeurs du Sceptique :** le biais de la pente est retiré d'avance, et la loi publiée est rejetée par SPARC si s + 1,64 erreur < 0,41.
- **J'ajoute le départ complet.** Le Sceptique commençait à z = 3 400, en ignorant ce qui se passe avant. Or la pression y est bien plus forte. Le verdict sur la loi publiée se juge donc depuis l'ère du rayonnement, et le départ favorable reste affiché.
- Les numéros arXiv cités ont été vérifiés sur INSPIRE.

## Débat 2, échange 1 : le Sceptique (mot pour mot)

*Il répondait à une première conclusion qui disait : « Si elle est constante, elle est fermée, même dans le cas le plus favorable. La loi publiée […] peut la réduire de 6 millions de fois, et il en faudrait 2 milliards […]. C'est le même problème que la bascule de la VCG. »*

**1. Chiffres retrouvés** (jauge synchrone, neutrinos libres ; ma pente froide : −2,25 pour −2,30)

| | Toi | Moi |
| :-- | --: | --: |
| ρ², départ complet | 0,020 kpc | 0,021 |
| ρ², z < 3 400 | 0,31 kpc | 0,34 |
| Λ (ρ³), complet | 2,1 × 10⁹ | 1,9 × 10⁹ |
| Λ (ρ³), z < 3 400 | 1,9 × 10⁵ | 1,9 × 10⁵ |

SPARC sans modèle de biais : s entre 0,25 et 0,52 (Υ = 0,5). Ton 0,39 tient.

**2. Oui, mais pas à cause du domaine relativiste.** Si la pression agit dès z = 15 000, la loi au mieux échoue, et P/ρ n'y vaut que 6 × 10⁻⁵. Écrire : « fermée si la matière noire existait déjà, avec cette pression, avant z ≈ 15 000 ». Seul « 2 milliards » dépend de z ≈ 10⁶.

**3. Phrases à corriger**
- « La réduire de 6 millions de fois » est faux : ce facteur porte sur Λ. La pression suit 1/Λ² : 4 × 10¹³ fois, pour 4 × 10¹⁸ voulues.
- « Le cas le plus favorable » : non, allumée après z = 8 à 25, elle passe. Écrire « même sans pression avant z = 3 400 ».
- « Le même problème que la bascule » : aucun calcul ne le montre. Écrire « cela rappelle ».

**À citer :** [Shapiro et al.](https://arxiv.org/pdf/2106.13244) (par résumé) trouvent déjà environ 10 pc pour ρ² : compatible, pas nouveau.

**Verdict : À CORRIGER** (phrases seulement).

Scripts : `/tmp/t60_sceptique/d2_synchrone.py`, `/tmp/t60_sceptique/d2_pente.py`

## Débat 2 : la décision

- **Accord.** Les quatre chiffres principaux sont retrouvés par un autre chemin, et toutes les phrases demandées sont corrigées.
- Le Chercheur n'a pas été rappelé, pour économiser les tokens : il ne restait aucun désaccord à trancher.
