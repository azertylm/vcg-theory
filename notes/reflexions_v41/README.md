# Réflexions V41 (post-V40.2) : huit notes théoriques exploratoires

*Notes exploratoires de réflexion théorique, assistées par IA, non relues par des pairs.* Elles datent du 18 décembre 2026. Aucune théorie n'y est présentée comme prouvée. Elles ne font pas partie de l'archive historique V1–V40.2 ([`archive/notes_historiques/`](../../archive/notes_historiques/README.md), 111 PDF). Notes 1 à 3 : état du dépôt `1a02841`. Notes 4 à 8 : dossier Google Drive `VCG_Reflexions_V41` (lot complet).

| N° | Note | SHA-256 |
| :-: | :--- | :--- |
| 1 | [Séparation temps/espace par le khronon, poussière CMB, loi galactique et quatre murs ouverts](note_vcg_khronon_mecanisme.pdf) | `2fcc07388b4d7a0ca06ba8748269c9406b2103e497afbc103c71985a844f5ab1` |
| 2 | [Mur n° 1 : caustiques dans les amas (Amas du Boulet) et régularisation par condensat quantique](note_vcg_caustiques_pression_quantique.pdf) | `34f14f6f289211aec59aa66e9ecd98d06272b94b3b20412aafaf64579d4783d4` |
| 3 | [Mur n° 2 : origine de l'échelle a₀ ≈ cH₀/(2π), horizon de Sitter et test décisif a₀(z)](note_vcg_origine_a0_horizon.pdf) | `ee010795e20afa2459b59caa0fd467c0dea23bd50507ffbe839c845ca9a97306` |
| 4 | [Le lentillage faible comme juge de paix (KiDS-1000, Mistele et al. 2024, Euclid) : CDM, condensat, MOND](note_vcg_04_lentillage_faible.pdf) | `79f1f5b19fac4045ec0568e0153fba21a4d4315c1dece8a17625b299ce608dd0` |
| 5 | [Mur n° 3 : stabilité non linéaire, fantômes, BBN/Tcherenkov, vides cosmiques et trous noirs](note_vcg_05_stabilite_trous_noirs.pdf) | `4c827a13d22ee04f2d52c7f66f1afc940a62ac7b2df15346648aff8c529b5abb` |
| 6 | [Mur n° 4 : contraintes locales (Cassini, quadrupole Q₂, pulsars α₁ et α₂) et bilan des branches](note_vcg_06_contraintes_locales_ppn.pdf) | `f31524bb741cbe75ed1f6df496a629c0b07ea1f9c866834dbbbd9a1fa049d1dd` |
| 7 | [Audit interne : signe de σ, statut de μ(x), cohérence de a₀ et de SPARC](note_vcg_07_audit_interne_action_sigma_mu.pdf) | `b4fb7ab06b67dc6ec045f2aaf04ef31f650029aa50bf6d92e875ae2dee2a799c` |
| 8 | [Plan du préprint unique, cahier de nettoyage du dépôt et prompt Claude Code](note_vcg_08_preprint_unique_nettoyage.pdf) | `766bcf0f995b38f2755f4d53ed4c6719b34bd59f6f13b1fa1a398c91dca61fa8` |

## Lecture prudente

- **Note 1** sépare le temps et l'espace avec un vecteur unitaire de type temps (architecture de type AeST) et liste quatre murs : caustiques, origine de a₀, stabilité non linéaire, contraintes PPN.
- **Note 2** propose un champ complexe quasi libre contre les caustiques. Rien n'est simulé (voir `CLAUDE.md`, chantier n° 2).
- **Note 3** compare trois explications de a₀ et propose a₀(z) comme discriminant. Le dépôt traite l'accord avec cH_Λ/(2π) comme une coïncidence d'ordre de grandeur (écart de 11 %, `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, Rés. 282).
- **Note 4** compare CDM, condensat et MOND avec le lentillage faible. Elle ne contient aucun calcul : c'est une matrice de falsification.
- **Notes 5 et 6** (stabilité, BBN, Tcherenkov, vides, trous noirs, Cassini, pulsars) : leurs 33 chiffres vérifiables sont recalculés par `scripts/verify_notes_v41.py` (`results/notes_v41_checks.json`). Les bornes publiées qu'elles citent (GW170817, Cassini, pulsars) ne sont pas recalculées ici.
- **Note 7** audite des contradictions attribuées à un README « V40.2 » : μ(x) = x/(1+x) « dérivée d'une action », a₀ = cH₀/6, 139 galaxies, 13 prédictions. **Ces énoncés ne figurent pas dans le README de ce dépôt** (vérifié par recherche textuelle) ; la règle de fond (μ₂D est une loi empirique) est appliquée explicitement dans le README.
- **Note 8** fixe le plan du préprint en six sections ([`docs/PREPRINT_VCG_SYNTHESIS.md`](../../docs/PREPRINT_VCG_SYNTHESIS.md)).
- Les chiffres des Notes 1 à 4, 7 (hors cH₀/6) et 8 sont **non recalculés**. Le « bilan » de la note 3 (« ce qui est mort ») va plus loin que le catalogue d'obstructions, dont seul le n° 10 est recalculé (`results/nogo_bounds_check.json`).
