# Recueil des Notes V46 à V50 — statut

[`RECUEIL_NOTES_V46_V50.pdf`](RECUEIL_NOTES_V46_V50.pdf) (7 pages, daté des 21 et 22 décembre 2026, SHA-256 `913f9734ac40ecfb61f7a6c16857fe5d276c6111c393a3ca4bd81ea881bdfa7f`) est un document de travail. Il est archivé tel quel, sans retouche, le 24 décembre 2026.

**Statut :** travail exploratoire assisté par IA, non relu par les pairs, sans découverte revendiquée. Le recueil n'est pas un résultat de la VCG. Ses chiffres nouveaux, en particulier les paris de Gemini, les répartitions internes des compteurs et les tables de la Note V50, ne sortent d'aucun script du dépôt : ils sont **non recalculés**. Les chiffres qu'il reprend des tours 1 à 9 sortent de [`docs/NOTE_V44_PARIS_CHIFFRES.md`](../NOTE_V44_PARIS_CHIFFRES.md) et des scripts 16 à 30.

## Corrections relevées

1. **Q₂ « QUMOND complet » (Note V46, § 4).** Les valeurs 1,75 à 2,03 × 10⁻²⁷ s⁻² à 8,3 kau ne viennent pas de la quadrature de la Note V45. Elles viennent du solveur sur grille de `scripts/07_audit_v38.py`, passé en mode QUMOND par `scripts/30_tour9_filtre_xi_v44.py`, et la méthode des noyaux du script 07 donne la même valeur à 0,2 % près. La quadrature de la Note V45 est locale : elle ne peut pas porter l'opérateur non local (1 − ξ²∇²)⁻¹.
2. **α_DR4 = 0,138 à 9,5 kau (Note V46, § 4).** Cette valeur est interpolée sur les courbes de gain du script 07, calculées dans son mode par défaut, AQUAL. Elle n'est donc pas calculée dans la même théorie que le Q₂ QUMOND cité à côté.
3. **Préférence pour 10 cm²/g (Note V46, § 3).** Elle vient d'un Laplace au maximum sur quatre points de grille (1, 3, 10 et 30 cm²/g, `scripts/28_tour8_calibration_v44.py`), pas d'un échantillonnage emboîté. C'est une indication, pas une mesure.
4. **Calcul n° 1 du cahier des charges (Note V48, § 2).** Le noyau 4πG·ik / [k²(1 + k²ξ²)] correspond à un filtre simple. Le filtre de la V38.3, tel que le code le script 07, s'applique au champ d'entrée (A = O g_N) et au flux (O[(ν − 1) A]). La définition à tester doit donc être fixée avant tout calcul. Une FFT 3D n'est pas nécessaire pour une masse ponctuelle dans un champ uniforme, qui est axisymétrique : le script 07 résout déjà ce cas en modes de Legendre.
5. **Dépôt.** Le cahier des charges (Note V48, § 2) mentionne l'envoi des demandes de profils aux auteurs. Au 24 décembre 2026, aucune demande n'est envoyée.
