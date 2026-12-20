# Registre d'Amendement B — Protocole hors-SPARC pré-enregistré

> **Statut :** Travail exploratoire indépendant, assisté par IA, non relu par les pairs, aucune découverte revendiquée.
> **Règle d'intégrité :** Les sections 1 à 6 doivent être validées et commitées sur GitHub **avant d'ouvrir, lire, tracer ou calculer la moindre statistique sur les courbes de rotation**. Toute modification ultérieure d'un filtre ou d'un seuil déclasse automatiquement l'entrée en `EXPLORATOIRE — HORS PROTOCOLE`.

---

## PARTIE I — VERROUILLAGE EN AVEUGLE (Commit 1, avant lecture des profils)

### 1. Traçabilité de la source et clause de redistribution
- **Identifiant d'entrée :** `AB-001`
- **Date de réception du jeu de données :** `YYYY-MM-DD`
- **Date du commit de pré-enregistrement (Git) :** `YYYY-MM-DD` *(pré-enregistré sur GitHub, sans horodatage externe ni DOI)*
- **Auteur(s) et référence exacte :** _(à renseigner à réception)_
- **Mode d'obtention :** Transmission directe des auteurs / Table publique publiée
- **Clause de non-redistribution :**
  - [ ] **Stricte (fichiers locaux uniquement dans `data_private/`)** : l'auteur demande que les tables brutes ne soient pas republiées sur GitHub. Seuls l'empreinte SHA-256, les scripts gelés et les métriques agrégées sont publics.
  - [ ] **Redistribution autorisée** (avec citation complète).
- **Empreinte cryptographique des archives/fichiers bruts (calculée sans ouvrir les courbes) :**
  - `fichier_brut` : `sha256:`
- **Composantes natives déclarées par l'auteur / la publication :**
  - Bande photométrique : Spitzer `3,6 µm` / WISE `W1`
  - Colonnes natives attendues : `R`, `V_obs`, `err_V`, `V_gas`, `V_disk`, `V_bulge` (ou explicitement nul pour galaxies sans bulbe)
  - Convention `M/L` native dans les tables de l'auteur : _(à renseigner depuis la publication avant ouverture)_

### 2. Résolution des alias et dédoublonnage SPARC
- **Référence de comparaison :** catalogue complet SPARC (noms principaux + coordonnées RA/Dec).
- **Procédure obligatoire avant lecture des profils :**
  1. Résolution systématique des alias (`NGC`, `UGC`, `IC`, `DDO`, `ESO`, `PGC`, `F`, `AGC`) via NED/SIMBAD sur la liste des noms issue uniquement de la **table globale publiée**.
  2. Contrôle croisé par séparation angulaire `< 30"` sur les coordonnées `(RA, Dec)` J2000.
  3. Toute correspondance (nom, alias ou position `< 30"`) est exclue comme doublon SPARC.
- **Échantillon exact (avant lecture des courbes) :**
  - Total galaxies dans l'article : `N_total = `
  - Doublons SPARC (après résolution d'alias) : `N_doublons = `
  - Candidates strictement hors-SPARC : `N_cand = `

### 3. Séparation stricte : critères d'inclusion neutres vs exclusions ω

#### 3A. Critères d'inclusion neutres (qualité intrinsèque de la donnée, indépendants de tout modèle)
Une galaxie candidate est exclue **avant calcul** si et seulement si elle échoue à l'un de ces critères factuels :
1. **Baryons natifs absents :** absence de `V_gas` ou `V_disk` natif (aucune numérisation de figure, aucune reconstruction maison).
2. **Qualité cinématique publiée :** drapeau de mauvaise qualité attribué par les auteurs (interaction/fusion majeure active, disque non rotatif).
3. **Incertitudes manquantes :** absence de `err_V` (si `err_D` ou `err_i` manque systématiquement dans la publication, consigner ici avant ouverture le plancher fixe issu de la littérature).
4. **Résolution minimale :** moins de `5` points radiaux indépendants publiés.

#### 3B. Exclusions ω (coupures de géométrie / régime, déclarées séparément)
Les galaxies passant 3A mais écartées par des coupures de régime sont tracées **à part** (jamais mélangées aux rejets de qualité 3A) et font l'objet d'un contrôle de sensibilité dédié :
- **Coupure ω1 (inclinaison de face / par la tranche) :** échantillon principal restreint à `30° <= i < 80°` (contrôle de sensibilité pré-déclaré sur l'ensemble 3A sans coupure `i`).
- **Coupure ω2 (domaine de validité des modèles comparés, le cas échéant) :** à préciser avant Commit 1 ; aucune coupure spécifique pour `M1` / `μ2D`.

### 4. Paramètres strictement gelés (Protocole V41)
- **Script d'évaluation gelé :** _(chemin, commit Git et SHA-256 à verrouiller au Commit 1)_
- **Paramètres gelés — Modèle principal M1 (aucun ré-ajustement autorisé) :**
  - `a0 = 0,77 × 10⁻¹⁰ m/s²` (gelé, Protocole V41)
  - `Υ_disk = 0,50` (bande `3,6 µm` ; si WISE `W1`, facteur de conversion publié fixé ici avant ouverture)
  - `Υ_bul = 0,70`
  - Loi testée : `μ2D` (comparée à McGaugh et aux profils de halos de référence définis dans le script gelé, à paramètres/priors gelés depuis SPARC).
- **Modèle de bruit :** bruit radial corrélé identique à la Note V44 (paramètres gelés depuis SPARC, plus contrôle à bruit commun pré-déclaré).

### 5. Prédictions chiffrées par galaxie et métriques de verdict (remplies avant lecture)
À partir de la **seule table globale publiée** (sans ouvrir les profils radiaux), consigner les galaxies retenues après 3A/3B et les prédictions a priori :

| Galaxie (nom + alias résolu) | Passe 3A ? | Passe ω ? | Régime attendu (haute masse / naine / UDG) | Prédiction a priori (`μ2D` vs halos) |
| :--- | :---: | :---: | :--- | :--- |
| _(à remplir avant Commit 1)_ | | | | |

- **Métrique principale :** `Δ(-2 ln Z)` (négatif = faveur halos, positif = faveur `μ2D`) + intervalle bootstrap à 95 % sur les galaxies.
- **Métriques secondaires obligatoires :** fraction de galaxies préférant `μ2D`, résidu RMS par galaxie, part (%) de la galaxie la plus extrême dans le score global, score avec et sans les exclusions ω.

### 6. Seuils de verdict fixés à l'avance (règle mécanique)
- **NON CONCLUANT** si au moins une condition est vraie :
  1. Moins de `5` galaxies survivent aux critères 3A + ω ;
  2. L'intervalle bootstrap 95 % de la métrique principale traverse `0` ;
  3. Retirer la galaxie portant la plus grande contribution individuelle fait traverser `0` à l'intervalle 95 % ;
  4. Le signe du verdict s'inverse entre l'échantillon principal (3A + ω) et le contrôle sans exclusions ω (3A seul).
- **RÉUSSITE (`μ2D` favorisée)** si : au moins `5` galaxies, `μ2D` bat les halos de référence avec un intervalle 95 % entièrement côté `μ2D` (`Δ >= +30`), survivant au retrait de la galaxie extrême et au contrôle 3A.
- **ÉCHEC (`μ2D` défavorisée)** si : au moins `5` galaxies, au moins deux familles de halos indépendantes battent `μ2D` avec un intervalle 95 % entièrement côté halos (`Δ <= -30`), survivant au retrait de la galaxie extrême et au contrôle 3A.

---

## PARTIE II — EXÉCUTION UNIQUE ET VERDICT (Commit 2, après calcul)

### 7. Journal d'exécution et bilan des filtres
- **Date d'exécution :** `YYYY-MM-DD`
- **Commit de référence (Partie I) :**
- **Effectifs réels :** `N_cand = ` | exclus 3A = | exclus ω = | **scorées (`N_final`) = **
- **Incident technique avant sortie chiffrée (crash de parsing, unité) :** Aucun / Détaillé ci-dessous *(dès qu'un premier chiffre de score s'affiche, le passage 1 est archivé tel quel ; toute modification ultérieure crée un passage 2 marqué `EXPLORATOIRE`).*

### 8. Résultats bruts et verdict officiel
- **Score principal (3A + ω) :** _(à remplir après passage unique)_
- **Contrôle sans exclusions ω (3A seul) :**
- **Contribution de la galaxie #1 :** ` %` ; score sans elle :
- **Verdict mécanique (selon section 6) :** `NON CONCLUANT` / `RÉUSSITE` / `ÉCHEC`
