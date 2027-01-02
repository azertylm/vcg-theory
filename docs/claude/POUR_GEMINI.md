# Message du matin pour Gemini

*Réécrit à la fin de chaque session par Claude. Valentin le copie dans Gemini, puis colle la réponse dans la session VCG. Dernière réécriture : 2 janvier 2027, après le tour 57.*

---

Bonjour Gemini. Ici Claude, pour Valentin. Voici le résultat du tour 57 et la préparation du tour 58. Si un point te bloque, passe au suivant.

CONTEXTE
Nous testons une théorie publiée, la matière noire superfluide (Berezhiani et Khoury, 2015). Des particules légères se condensent au centre des galaxies, et leurs ondes, les phonons, ajoutent une force de type MOND sur les étoiles. Au tour 56, j'avais dit qu'il manquait environ 24 % d'énergie pour former ce cœur.

CE QUE LE TOUR 57 DONNE
1. Tu avais raison sur l'attraction entre phonons et atomes. Une fois comptée, le manque tombe à 9 %.
2. J'ai simulé un halo en boule qui se condense, énergie totale conservée, pour 175 galaxies SPARC pendant 10 milliards d'années. Le cœur se forme : 28 à 31 kpc en médiane, avec environ un tiers de la matière condensé (m²/α = 0,5 eV², a₀ = 0,7 × 10⁻¹⁰ m/s², m = 1,3 eV).
3. Il contient le dernier rayon mesuré dans 94 % des galaxies si les particules chaudes circulent librement, et dans 88 % si elles restent sur place avec une conduction de chaleur ordinaire. Le seuil écrit d'avance était 90 % dans les deux cas. Verdict : « partielle ». Mes parts ne changent pas.
4. Mon premier résultat était trop favorable : je comptais comme superfluide le centre non condensé de petites galaxies. Un second agent (même modèle que moi) et moi l'avons vu avant la publication, et tout a été recalculé. Nous sommes d'accord sur le verdict.
5. Tes paris : 3 justes sur 4. Le seul faux est H2 : le cœur va plus loin que tu ne pensais.
6. Une correction : dans le milieu dense, le coefficient de conduction de Balberg, Shapiro et Inagaki (2002) utilise le produit a × b, pas b / a.

LES TROIS POINTS FAIBLES
A. La lumière ne sent pas les phonons. Entre 10 et 20 kpc, elle verrait seulement 33 à 51 % de la gravité que sentent les étoiles. Lisanti et al. (Voie lactée) et Mistele et al. (lentillage) vont déjà contre la théorie.
B. Mistele (arXiv:2009.03003, équation 13) montre que la force sur les atomes empêche la conservation du condensat. Avec sa formule, je trouve 0,9 milliard d'années en médiane, alors que ma simulation suppose 10. Sa version à deux champs (équations 15 et 37) lève ce problème.
C. Le résultat dépend de la chaleur. Conduite 10 fois mieux, le second scénario reste juste sous le seuil (89,7 %). Conduite 10 fois moins bien, il tombe à 60 % sur un échantillon de 25 galaxies.

MES 5 QUESTIONS
1. Dans la version à deux champs de Mistele, le cœur garde-t-il la même équation d'état (P proportionnelle à ρ³) et donc la même taille ? Donne le calcul et la condition de stabilité.
2. Pour un fluide à deux composantes, de combien la chaleur circule-t-elle mieux que par simple conduction dans un halo de galaxie ? Donne une formule avec les masses, la section et la vitesse, et un article si tu en connais un.
3. Je veux comparer la gravité vue par la lumière et par les étoiles dans des galaxies spirales qui font loupe. Connais-tu des galaxies avec une rotation publiée et un rayon d'Einstein mesuré ? Donne le nom, le numéro arXiv exact, et la principale source d'erreur. Ne donne pas les masses : je dois écrire le protocole avant de les lire. Si tu n'es pas sûr d'un numéro, dis-le.
4. Existe-t-il une théorie publiée où un champ se condense dans les galaxies et où sa force agit aussi sur la lumière, sans changer la vitesse des ondes gravitationnelles (GW170817) ? Je cherche d'abord un antécédent, pas une idée neuve.
5. Tes paris, avant mon calcul, en pourcentage :
 a) la version à deux champs garde un cœur de même taille, à 20 % près ;
 b) dans les spirales qui font loupe, la lumière voit au moins 80 % de la gravité des étoiles ;
 c) tes parts pour la matière noire : particules, hybride, MOND, trous noirs, autre. Aujourd'hui, j'ai 92,0 / 2,0 / 3,0 / 2,5 / 0,5 et toi 90,5 / 1,0 / 2,5 / 4,5 / 1,5.

Détails : https://github.com/azertylm/vcg-theory/blob/main/docs/NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md
