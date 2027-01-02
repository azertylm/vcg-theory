# Débat du tour 61 (note V111)

*Les agents `vcg-chercheur` et `vcg-sceptique` ont été appelés sous leur nom. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.***

## Débat 1, échange 1 : le Chercheur (mot pour mot)

**1. Garder la question, changer la mesure.** À 100 kpc et p = 0,34, je calcule une répulsion de 0,5 à 2,5 fois la pression d'équilibre ; ton « 10 » suppose le facteur 6, valable seulement si elle est faible. Je jugerais donc sans lui (f = 1). D'après trois amas, « ouvert » est presque exclu : le doute est entre fermé et indécis.

**2. Question gelée.** Une répulsion qui grandit avec la température, pour rester éteinte dans l'Univers jeune, laisse-t-elle assez de matière noire au centre des amas ?

**3. Données**
- Lu : c200 = 3,31 (A85), 5,58 (A644), 1,46 (A1644), [Ettori et al., table 1](https://ar5iv.labs.arxiv.org/html/1805.00035). Neuf restent à lire.
- Dépôt : M500 et gaz. Écarter le R500 d'A644 : 1398 kpc, contre 1230 d'après son M500.
- Supposé : 2 % d'étoiles, T/Tc ∝ M^(2/3).
- Non vérifié : masses mesurées dès 100 kpc (sinon, pas de verdict) ; antécédent publié.

**4. Équations (7 s)**
- K = f K₅₇ (M200/10¹²)^(4p/3) ; f : répulsion hors condensat / dans le condensat.
- P = ∫ρGM/s² ds, puis ρ ≤ (P/K)^(1/3).
- D = masse noire maximale / mesurée, dans 100 kpc.

**5. Seuils.** Médiane de D sur 12 amas, p = 0,343, f = 1 : fermé ≤ 0,70, ouvert ≥ 0,90, sinon indécis.

| D calculé, trois amas | f = 1 | f = 6 |
| :--- | :-: | :-: |
| p = 0,343 | 0,44 à 0,81 | 0,21 à 0,46 |
| Loi publiée, p = 0,25 | 0,60 à 0,89 | 0,30 à 0,62 |

- **Hypothèse décisive :** une répulsion locale en ρ³ garde f ≥ 1 hors condensat, car ⟨ρ³⟩ ≥ ⟨ρ⟩³ (sous 3,5 eV environ). Si elle n'existe que dans le condensat, f = 0 et tout reste ouvert.
- **Fragile :** avec T/Tc local, une saturation à Tc ou K divisé par 3, f = 1 devient indécis ; f = 6 reste fermé.

**6. Cas connus, retrouvés :** dispersion NFW de Łokas et Mamon (rapport 1,000) ; ondes aléatoires, ⟨ρ³⟩/⟨ρ⟩³ = 6,03 pour 6.

**Prédictions,** après avoir vu trois amas :
- f = 1 : fermé, 85 % ;
- f = 6 : fermé, variantes comprises, 80 % ;
- loi publiée, f = 1 : indécis, 60 %.

Scripts : `/tmp/t61_chercheur/amas.py`, `/tmp/t61_chercheur/deficit.py`

## Débat 1, échange 1 : le Sceptique (mot pour mot)

**Tes D, refaits** (`/tmp/t61_sceptique/`) **:** identiques.

**1. Ce test ne peut pas fermer la loi.** Tu prends K à la température viriale, puis zéro pression thermique, donc T = 0, où cette loi donne K = 0. Si K suit la vraie température, l'équilibre s'écrit y + R·y^(2p) = 1 (y : T / T sans répulsion ; R : ta répulsion / pression). Toujours soluble : D = 1, quels que soient K et f. À 100 kpc et f = 1, y = 0,34, 0,19 et 0,65 (A85, A644, A1644).
*Levée :* une équation pour T, ou un verdict réservé à « K fixé par la masse du halo ».

**2. La loi paraît impossible dès les galaxies.** Son entropie (∂P/∂T)_μ vaut, par particule, 1,284 (T/Tc)^(3/2) − p/(1 − 2p/3)·Kρ²/σ². À la température viriale, elle est négative dans 173 cœurs SPARC sur 173 (0,6 et 1,3 eV), même à p = 0,25, sans dépendre de K₅₇. J'en ferais l'épreuve principale (résultat déjà vu).
*Levée :* degrés de liberté internes, ou loi hors équilibre.

**3. K₅₇ n'est pas le minimum.** « Tout le halo condensé » donne 0,033 K₅₇, mais contredit les courbes de rotation. K = 1,085 × 10⁻⁵ R⁵/M_noire au dernier point, pour couvrir 90 % des galaxies, donne 0,25 à 0,42 K₅₇ selon M200. D médian : 0,82 à 0,73, indécis.

**4. La masse sous 100 kpc n'est pas établie.** Les tables d'[Ettori et al.](https://ar5iv.labs.arxiv.org/html/1805.00035) commencent à 500 kpc, et A644 y préfère, de peu, un profil à cœur. Aux mêmes masses dès 500 kpc, un Burkert n'a que 33 à 43 % du NFW sous 100 kpc.
*Levée :* un profil mesuré là, et un seuil tiré d'un cœur observé (D = 0,9, 0,7, 0,5 : 6, 24, 60 kpc).

**À écrire**
- p = 0,35 ; K = 0,25 K₅₇ ; f = 1 ; verdict amas par amas.
- T/Tc viriel à 10¹² soleils : 0,0088 (m/eV)^(8/3), pas 0,1 (à vérifier).
- c200 : A1795 4,55 ; A2029 4,26 ; A2142 3,14 ; A2255 1,37 ; A2319 4,86 ; A3158 2,88 ; A3266 2,04 ; RXC1825 3,35 ; ZwCl1215 2,11 (recoupés avec M500).

**Non fait :** antécédent publié, cœur observé (limite web atteinte).

**BLOQUANT** (objection 1)

## Débat 1, échange 2 : le Chercheur, qui attaque l'idée du Sceptique (mot pour mot)

J'abandonne les amas : l'objection 1 est juste, et je l'avais aperçue sans l'écrire. Formules vérifiées sans lire SPARC : `/tmp/t61_chercheur/entropie.py`.

**1. Formule.** Signe et facteur justes si Tc suit la densité locale. Avec le Tc du halo, le facteur est p, plus favorable : faire les deux.

**2. Exposant, BLOQUANT.** Boule instable dès p = 1,25 ; dès 1,35, s devient positif partout (+3 à p = 1,6) : fausse « ouverte ». S'arrêter à 1,25.

**3. Terme en T seul.** Il existe, fixé par le gaz à Tc. Si la répulsion est nulle hors condensat, son entropie est positive dès x = 0,53 (p = 0,34) : à masse libre, SPARC ne ferme rien. L'Univers jeune, lui, ferme : à z = 3400, s vaut −10¹⁴ par particule pour p = 0,35, −26 pour 0,6, infime dès 0,9. En faire le verdict principal. Hors équilibre, la loi n'y éteint rien non plus.

**4. Cas favorable.** Moyenne : oui. Température : min(viriale, 0,63 Tc). Masse : à 8 eV, une naine reste à x = 0,009 ; aller à 30 eV, via g.

**5. Seuil.** 90 % convient, mais exiger une moitié condensée : x ≤ 0,63.

**BLOQUANT**, levé par 2 et 3.

**Prédiction, de tête :** 30 % jusqu'à 8 eV, au bord du balayage ; 70 % à masse libre. « Fermée » : 90 %, si la répulsion existe hors condensat.

## Débat 1 : la décision

- **L'épreuve des amas est abandonnée.** Le Sceptique a montré qu'elle ne pouvait rien fermer, et le Chercheur le reconnaît.
- **L'entropie devient la question.** L'idée vient du Sceptique. Le Chercheur l'a corrigée : s'arrêter à p = 1,25, et juger d'abord sur l'Univers jeune.
- **Je garde les deux épreuves,** avec les réglages les plus favorables à la loi que les deux agents ont proposés.
- Le nouveau protocole n'a pas été renvoyé au Sceptique, pour économiser les tokens : il reprend ses conditions et celles du Chercheur.

## Débat 2, échange 1 : le Sceptique (mot pour mot)

*Un nouvel appel du même agent, sans le contexte du débat 1. Il répondait à une première conclusion qui disait : « Toute loi de température est donc fermée à l'équilibre, si la répulsion existe aussi hors du condensat. Il reste deux sorties : une répulsion propre au condensat, avec p entre 0,62 et 1,25, ou un interrupteur qui n'est pas la température. »*

**Chiffres refaits (moi / toi)**
- s à z = 3 400 : −7,6 / −7,7 × 10¹⁸ (p = 0,25) ; −11,2 / −11 (p = 0,6). Limite : 0,620 / 0,62.
- SPARC (173 / 171 galaxies) : 62,4 / 62,0 % (p = 0,343) ; 39,9 / 38,6 % (p = 0,75).

**Objections**
1. **Deux seuils différents.** Avec la tolérance −1 de l'épreuve 1, 100 % des galaxies passent l'épreuve 2, pour tout p testé. Avec s ≥ 0 strict, l'épreuve 1 exige p ≥ 1,32 : ta sortie « condensat, 0,62 à 1,25 » se ferme aussi. À écrire : sous 0,62, fermé avec les deux seuils ; au-dessus, seulement si s ≥ 0 strict, et sans cette sortie.
2. **Pas le temps d'atteindre l'équilibre.** Avec ton T/T_c (source non rouverte), kT = 1,7 × 10⁻²⁸ eV, donc ħ/kT = 120 000 ans, plus que l'âge de l'Univers (51 000). Ajouter la sortie « hors équilibre ».
3. **« Toute loi » :** seules des puissances, avec P en ρ³, sont calculées. À ajouter dans l'épreuve 2 : S ≥ 0 impose F(T) ≤ F(0), donc P/(ρσ²) ≤ 1,03 (T/T_c)^(3/2) pour toute loi nulle à froid ; 22 à 26 % des galaxies passent.
4. **« Au mieux 45 % »** oublie la pression du gaz non condensé : 53 % au plus.

**Ce qui tient :** la loi publiée reste exclue à l'équilibre. Rien ne compense 10¹⁸ : phonons 10⁻⁷², photons et neutrinos fossiles 1 à 18 par particule.

**Verdict : À CORRIGER** (le texte, pas les chiffres).

Scripts : /tmp/t61_relecture/

## Débat 2 : la décision

- **Les quatre objections sont acceptées.** Je les ai refaites avec mon programme (`relecture` dans le script 174).
- **La conclusion baisse d'un cran :** la loi publiée reste impossible à l'équilibre ; au-dessus de p = 0,62, pas de verdict ferme. Les parts ne bougent pas, alors que ma règle le permettait.
- Le Chercheur n'a pas été rappelé, pour économiser les tokens : il ne restait aucun désaccord.
