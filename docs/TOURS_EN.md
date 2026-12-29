# Rounds 1 to 27, in English

*Claude's dated bets (an opinion, not a VCG result), reviewed and challenged by Gemini. Exploratory, AI-assisted, not peer-reviewed. The full notes are in French, one per round: see the [table of contents](NOTE_V44_PARIS_CHIFFRES.md).*

## Round 1 — [Note V51](NOTE_V51_TOUR_01_PARIS_DE_DEPART.md)

First bets and two calculations. The round-1 claim that MOND-type laws won "at equal footing" does not survive. Weinberg's anthropic Λ works only if the fluctuation amplitude Q does not scan.

## Round 2 — [Note V52](NOTE_V52_TOUR_02_HALOS_DC14.md)

Round 2, on the 62 control galaxies with distance, inclination and M/L nuisances for every model and Laplace evidence: feedback-modified ΛCDM haloes (DC14) beat μ₂D by 330 to 1,000 in −2 ln Z depending on the noise model.

## Round 3 — [Note V53](NOTE_V53_TOUR_03_AUDIT_DC14.md)

A round-3 audit (`scripts/19_tour3_audit_v44.py`) found that nested sampling agrees with the Laplace evidence to 0.6%, and with correlated radial residuals the gap is −331, 95% galaxy-bootstrap interval −579 to −97, 46 of 62 galaxies preferring DC14.

## Round 4 — [Note V54](NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md)

Round 4 (`scripts/22_tour4_efe_corenfw_v44.py`) added a separate bulge M/L, a free a0 and the external field effect to the MOND-type laws: DC14 still leads μ₂D by 319 (interval −592 to −72), but NFW and coreNFW haloes are level with the MOND-type laws (intervals include 0), so the ΛCDM lead rests on the DC14 profile alone. On SPARC in this setting μ₂D's a0 comes out at 0.89 × 10⁻¹⁰ m/s² without the external field and 1.22 × 10⁻¹⁰ with it, not 0.77.

## Round 5 — [Note V55](NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md)

Round 5 (`scripts/23_tour5_sidm_cein_v44.py`, `scripts/24_tour5_sidm_importance_v44.py`) added SIDM (Ren et al. 2019, solved with baryons) and the core-Einasto profile (Lazar et al. 2020): both are level with μ₂D (−186, interval −471 to +64; −124, interval −396 to +98). Without the 5 most extreme galaxies, no halo model beats μ₂D with an interval below 0, except DC14 on the 53 cleanest discs (−152, interval −266 to −33).

## Round 6 — [Note V56](NOTE_V56_TOUR_06_GNFW.md)

Round 6 (`scripts/25_tour6_gnfw_dc14libre_v44.py`, nested sampling) shows that this is not specific to DC14: a generalised NFW halo with a free inner slope and ΛCDM priors also beats μ₂D (−283 on 62 galaxies, −141 on the 53 clean ones), although on the 53 the interval includes 0 when gNFW is given μ₂D's correlated-noise amplitude; and DC14 with X decoupled from M*/M_halo does at least as well as DC14 itself, so the MaGICC relation adds nothing to the fit.

## Round 7 — [Note V57](NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md)

Round 7 (`scripts/27_tour7_yang_diversite_v44.py`) gives every halo model μ₂D's correlated-noise amplitude: all of them (gNFW, DC14, DC14 with X free, and the SIDM halo of Yang 2024 with one fixed cross-section and no per-galaxy shape freedom) still beat μ₂D on the 62 galaxies (−267 to −321, intervals below 0), but on the 53 clean discs every interval includes 0. The correlation between the fitted inner slope and disc surface brightness (+0.21) is reproduced by μ₂D mocks (+0.23), so it does not discriminate. In an added check, gNFW loses to μ₂D by 151 to 205 on μ₂D mocks, whereas it wins on the real curves: either μ₂D is wrong or the curves carry structure that the Gaussian noise model ignores.

## Round 8 — [Note V58](NOTE_V58_TOUR_08_CALIBRATION.md)

Round 8 (`scripts/28_tour8_calibration_v44.py`) calibrates this by simulation: on 20 mocks where μ₂D is true, 10 of them with non-circular motions and an M/L gradient at the amplitudes proposed by Gemini, gNFW always loses (Δ ≥ +123), while on 6 mocks where the SIDM halo of Yang is true Δ looks like the real data (−229 and −64 against −286 and −48). The systematics tested are limited (no warps, beam smearing or pressure support), so this does not exclude μ₂D.

## Round 9 — [Note V59](NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md)

Round 9 (`scripts/29_tour9_systematiques_dc14_v44.py`) adds those asymmetric effects: at the amplitudes tried they erase gNFW's lead on μ₂D mocks, but they leave about three times more correlated residuals than the real curves (τ ≈ 0.11 against 0.042), and the real data stay 12 standard deviations away on the 62 galaxies (1.9 on the 53 clean discs at μ₂D's τ). `scripts/30_tour9_filtre_xi_v44.py` finds that the V38.3 filter gives 1.55 times the AQUAL quadrupole in QUMOND, still below the Cassini bound.

## Round 10 — [Note V60](NOTE_V60_TOUR_10_CLOTURE_SPARC.md)

Round 10, the last one on SPARC (`scripts/31_tour10_recalibre_coupe_v44.py`), rescales these systematics until μ₂D recovers the observed τ: gNFW then loses on all 16 μ₂D mocks, and the real curves stay 10 standard deviations away on the 53 clean discs at μ₂D's τ (3.4 in the case most favourable to μ₂D). This is not an exclusion of μ₂D: the forms of the systematics are unverified and the noise is assumed Gaussian. `scripts/32_tour10_filtre_amas_v44.py` gives a minimum ξ of 6.0 kau for Cassini in QUMOND and finds that the 8.3–14 kau window over-predicts the velocity dispersions of Palomar 14 (+5.4σ, +0.5σ in the most favourable variant) and NGC 2419 (+3.4σ), while ξ = 40 pc passes both.

## Round 11 — [Note V61](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)

Round 11 leaves SPARC for dark energy: a modified CLASS (`patches/`, `scripts/33_tour11_validation_c2_v44.py` to `scripts/36_tour11_robustesse_c2_v44.py`) bounds the cosmic khronon coupling at c₂ < 5.8 × 10⁻³ (95%, Planck PR4 + lensing + DESI DR2); c₂ > 0 is preferred at 2.8σ, below the 3σ threshold set in advance, and only when DESI is included.

## Round 12 — [Note V62](NOTE_V62_TOUR_12_NEUTRINOS_AL_W0WA.md)

Round 12 (`scripts/37_tour12_entrainement_v44.py` to `scripts/40_tour12_robustesse_v44.py`) frees the neutrino masses (the preference drops to 2.2σ, and the bound on their sum relaxes from 0.069 to 0.175 eV), shows that a phenomenological A_L does as well as c₂ on Planck + ACT + SPT, and finds c₂ and w₀wₐ level without supernovae but w₀wₐ ahead by 7 in χ² with DES-Dovekie.

## Round 13 — [Note V63](NOTE_V63_TOUR_13_TAU_KIDS.md)

Round 13 (`scripts/41_tour13_entrainement_v44.py` to `scripts/43_tour13_tau_v44.py`) removes large-scale CMB polarisation (τ = 0.078 ± 0.015 in ΛCDM; the weak c₂ preference survives with Planck PR4 but not with Planck + ACT + SPT) and tests the 18% lensing decline on isolated KiDS galaxies (1.5σ on spirals: no verdict).

## Round 14 — [Note V64](NOTE_V64_TOUR_14_NAINES_SPHEROIDALES.md)

Round 14 (`scripts/44_tour14_naines_v44.py`, `scripts/45_tour14_kids_concentration_v44.py`) puts six classical dwarf spheroidals in phase φ = 1 with the Milky Way external field: μ₂D fails (χ² = 89.8 for five dwarfs; Draco, Ursa Minor and Sextans are underpredicted), and so does McGaugh's law (74.6). It also records that VCG currently has no operational law for the φ = 0 / φ = 1 boundary, and shows that ΛCDM fits the KiDS profiles once the halo concentration is a nuisance (halved).

## Round 15 — [Note V65](NOTE_V65_TOUR_15_REGLE_DE_PHASE.md)

Round 15 (`scripts/46_tour15_regles_v44.py` to `scripts/48_tour15_controles_v44.py`) calibrates four simple phase rules (two thresholds, no velocities) on 375 objects, then applies them once to 34 Andromeda satellites: none meets the criteria pre-registered on GitHub. The best one (gas-rich and isolated → φ = 1) classifies 99% of the calibration set but sends every satellite to φ = 0, so it is not put to the test. In φ = 1 μ₂D fits these satellites poorly (χ²/N = 5.02); a simple ΛCDM halo without tides does better but is also poor (4.19).

## Round 16 — [Note V66](NOTE_V66_TOUR_16_NAINES_ISOLEES.md)

Round 16 (`scripts/49_tour16_puissance_v44.py` to `scripts/52_tour16_controles_v44.py`) applies that rule, thresholds frozen, to 13 isolated dwarfs after a blind power calculation (98–99%): it beats both pure phases (ln Z +8.9 and +3.6), but only because of Andromeda XVIII, so there is no verdict. μ₂D describes eight of the ten gas-rich isolated dwarfs with no tuning; a cored dark-matter halo (post-hoc control) does as well. Adding published tidal stripping to the ΛCDM halos of the Andromeda satellites lowers χ²/N from 4.19 to 2.07, 44 in ln Z ahead of φ = 1.

## Round 17 — [Note V67](NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md)

Round 17 (`scripts/53_tour17_modeles_v44.py` to `scripts/55_tour17_controles_v44.py`) compares a ΛCDM model with published cores and tides, and no tuning, with μ₂D on eleven Milky Way satellites: ΛCDM wins by 38 in ln Z (χ²/N = 2.09 against 9.57), though its own mocks show that it is not perfect. Applied unchanged to the isolated dwarfs of round 16 (post-hoc control), it also removes the lead of μ₂D on the gas-rich ones. This does not refute VCG, which may place these satellites in φ = 0.

## Round 18 — [Note V68](NOTE_V68_TOUR_18_BINAIRES_GAIA.md)

Round 18 (`scripts/56_tour18_binaires_modele_v44.py` to `scripts/59_tour18_controles_v44.py`) tests wide binary stars with a public Gaia DR4 pair list: gravity follows Newton within 2% between 7 and 20 kau, full MOND is excluded at 14.6σ, and the short-range VCG (ξ = 9.5 kau) is rejected at 5.1σ. A DR3 sample still accepts it and the DR4 pair selection cannot be checked here, so the 8.3–14 kau window is disfavoured, not closed. The main branch (ξ = 40 pc) predicts Newton for these stars and is not tested.

## Round 19 — [Note V69](NOTE_V69_TOUR_19_ROUGES_BLEUES.md)

Round 19 (`scripts/60_tour19_rouges_bleues_v44.py`, `scripts/62_tour19_controles_v44.py`) compares red and blue isolated galaxies of equal baryonic mass in weak lensing, from 50 to 800 kpc: a single MOND-type law beats VCG (blue in φ = 1, red in φ = 0) by 11.5 and a simple two-halo ΛCDM model by 16.8 in ln Z; VCG beats ΛCDM by 5.4. VCG loses on the red galaxies only, which questions the assumption that they are in φ = 0. The lead shrinks to 1.8 and 4.8 when the two points below 50 kpc are kept, and all three models then fit poorly; this is not a refutation of ΛCDM.

## Round 20 — [Note V70](NOTE_V70_TOUR_20_TROUS_NOIRS_COUPLES.md)

Round 20 (`scripts/61_tour20_trous_noirs_couples_v44.py`) tests an idea outside VCG, black holes whose mass grows as a³ as the source of dark energy: the expansion history allows it, but 26 to 56% of the baryons must be converted, and old black holes require k < 0.85 (95%) if none is born below 2.2 solar masses.

## Round 21 — [Note V71](NOTE_V71_TOUR_21_PROFILS_BRUTS.md)

Round 21 (`scripts/63_tour21_profils_bruts_v44.py`, `scripts/64_tour21_controles_v44.py`) repeats the test on raw ΔΣ profiles and the MOND lead is not recovered: MOND and ΛCDM are level on the published red/blue profiles, MOND needs red galaxies about twice as massive as published, and with spectroscopic isolation (DESI, arXiv:2612.18036, not refereed) ΛCDM leads by 5.9 in ln Z, but only by 1.1 in low-density environments. VCG is level with ΛCDM or slightly behind (−2.3), and red galaxies in φ = 0 is again the best choice. With the published covariance (`scripts/65_tour21_covariance_v44.py`) nothing changes, and most of the earlier MOND lead is traced to the deprojection into velocities: the same profiles give 3.4 raw and 8.5 once deprojected.

## Round 22 — [Note V72](NOTE_V72_TOUR_22_TROIS_ENVIRONNEMENTS.md)

Round 22 (`scripts/66_tour22_champ_externe_v44.py`, `scripts/67_tour22_controles_v44.py`) fits low-, medium- and high-density environments jointly with the exact QUMOND external field: ΛCDM leads MOND by 6.0 and VCG by 1.8 in ln Z, and all three describe the data acceptably. The gap comes from the high-density sample and from requiring stronger external fields in denser environments, and it assumes the ΛCDM form for the neighbour term, so it is not a refutation of MOND.

## Round 23 — [Note V73](NOTE_V73_TOUR_23_QUELLE_PARTICULE.md)

Round 23 (`scripts/68_tour23_particules_v44.py`, `scripts/69_tour23_controles_v44.py`) asks which particle dark matter would be, if it is one: within log-uniform boxes, published limits exclude about 63% of the thermal WIMP box but only 11% of the QCD axion box. The axion therefore leads both sets of bets (47% and 37%), mostly because it has been searched for less, and it comes first in only 75% of random draws of the boxes and starting shares: no clear winner. This round tests neither VCG nor MOND.

## Round 24 — [Note V74](NOTE_V74_TOUR_24_HORIZON_2035.md)

Round 24 (`scripts/70_tour24_projections_v44.py`, `scripts/71_tour24_controles_v44.py`) is a projection, not a measurement: with announced sensitivities, realistic dates and hand-estimated chances of success, dark matter has about a 4% chance of being identified by the end of 2035 (10% with Gemini's assumptions), and 11 to 17% even if every project considered delivers on time.

## Round 25 — [Note V75](NOTE_V75_TOUR_25_VCG_REFUTABLE.md)

Round 25 forecasts when the VCG itself could be refuted: around 2035, with a 5% systematic floor, lensing would reject it at only 3.5σ if ΛCDM is true (4.5σ with satellite velocities), mostly because the external field is poorly known; if the VCG is true, MOND would be rejected at 5.5σ but ΛCDM at only 3.6σ.

## Round 26 — [Note V76](NOTE_V76_TOUR_26_BORD_DE_LA_BULLE.md)

Round 26 conserves the dust expelled from the φ = 1 bubble: the lensing signal then shows a bump (×1.49 near 290 kpc) and a hole (×0.51 near 420 kpc). Current data neither show nor exclude it; around 2035 a frozen rule could be rejected at 6.4σ, but only 2.2σ if its four settings stay free.

## Round 27 — [Note V77](NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md)

Round 27 tries to derive the bubble edge from a local energy balance: it fails, mainly on ellipticals (best score 67%, the same as putting every object in φ = 0). It also quantifies an idea of Valentin Richaud, the negative apparent mass known since Milgrom (1986): two isolated neighbouring spirals should weigh only 72 to 77% of their sum, a possible lensing test.

## Round 28 — [Note V78](NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md)

Round 28 turns Valentin Richaud's idea into a lensing test: do two neighbouring spirals weigh as much as the sum of two single ones? In MOND the ratio is 0.74 at 300 kpc (200 kpc apart); with one common ΛCDM halo it is 0.92; the VCG gives rings, partly washed out in a realistic sample. This is a forecast, not a measurement: 0.6σ with present data, 2.1σ with Rubin, because MOND can hide behind the external field. A better comparison, found after the calculation and not yet a test: the pair against one single galaxy twice as heavy (MOND 0.99 whatever the external field, ΛCDM about 0.64).

## Round 29 — [Note V79](NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md)

Round 29 compares a pair of spirals with one single spiral twice as heavy. MOND predicts a ratio of 0.99 at 300 kpc, but the ΛCDM value depends on the adopted stellar-to-halo relation: 0.50, 0.70 or 0.99, so this ratio alone is not a safe test (this corrects the "about 0.64" of round 28). Using three stacks together (pairs, two singles, one heavy galaxy) closes both loopholes. It is a forecast, not a measurement: with Rubin, 2.9σ at best and 2.4σ for a realistic sample; the external field remains the main obstacle.

## Round 30 — [Note V80](NOTE_V80_TOUR_30_REGLE_K141_NAINES.md)

Round 30 applies the energy-balance phase rule of round 27, with k = 141 frozen, to 57 dwarf galaxies. The list of phases was pushed before any comparison with the observed dispersions (which were already known from rounds 15 to 17, so this is not a blind test). The rule fails: it does slightly worse than "dark matter everywhere" (−2.5 in ln Z, +3 was required), mostly because of NGC 147 and IC 1613. Mock samples show that a correct rule would have passed 75% of the time. No value of k works. The mechanism is dropped, and no phase rule is validated to date.

## Round 31 — [Note V81](NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md)

Round 31 asks how lensing grows with baryonic mass. No public table gives raw profiles split by both colour and mass, so the official verdict uses KiDS (Brouwer et al. 2021), and a blind test uses DESI central galaxies (Shao et al. 2026), opened only after the KiDS result was pushed. They disagree. KiDS puts MOND ahead of ΛCDM by 5.6 in ln Z; DESI puts ΛCDM ahead of MOND by 10.2, level with the VCG. Post-hoc checks show why: the DESI verdict comes from the three heaviest mass bins, mostly group centres; at the masses covered by KiDS, DESI does not decide (0.4). The KiDS lead vanishes if haloes may be less concentrated. The DESI centrals were obtained by the authors with a ΛCDM model for satellites. Nothing is settled.

## Round 32 — [Note V82](NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md)

Round 32 replaces the free hot gas of round 31 by the gas measured with eROSITA around central galaxies (Zhang et al. 2024), with its extended profile. On the DESI central galaxies, the gap between ΛCDM and MOND goes from 20.7 (no hot gas) to 12.0 in ln Z, and stays between 8.0 and 12.2 for every gas model tried. The gas is too spread out: only 10 % of the mass within 500 kpc lies within 150 kpc, and MOND would need 3.4 times the measured gas around the heaviest galaxies. The formal failure set by Gemini also required a poor chi-square, which is not met (1.11 per point), because MOND stretches its priors; with the gas fixed exactly at its measured value the chi-square is 1.90 (post-hoc). The result for the heavy galaxies does not depend on the satellite subtraction. The VCG stays level with ΛCDM. The mass deficit of MOND in groups has been known since 2008 (Angus et al.).

## Round 33 — [Note V83](NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md)

Round 33 asks why the same ΛCDM model needs haloes 2.3 times less concentrated on KiDS than on DESI. Three corrections are applied: the leakage of photometric isolation, measured with the redshift-injection test of Li et al. (2026); the gas expelled from haloes; and the environment of a truly isolated sample. With the pre-registered (multiplicative) leakage, the residual falls from −0.355 ± 0.043 to −0.07 ± 0.08 dex: no anomaly. This verdict is fragile: with an additive leakage (planned control) or a free form (post-hoc), −0.20 to −0.21 ± 0.06 dex remains, above 3 sigma. What holds in every form is that the leads of MOND (round 31) and of the VCG (round 32) on KiDS vanish: the VCG is level with ΛCDM, and MOND is 1.3 to 3.2 behind it in ln Z. The unit assumed for the DESI signal in rounds 31 and 32 is confirmed; with the published convention for centrals, MOND is 13.9 behind ΛCDM on DESI instead of 12.0.

## Round 34 — [Note V84](NOTE_V84_TOUR_34_BLEUES_SEULES.md)

Round 34 settles the form of the leakage left open in round 33, then tests the blue galaxies alone, the only place where the VCG differs from ΛCDM. In DESI the satellite signal between 300 and 800 kpc does not depend on the mass of the galaxy (k = −0.02 ± 0.03): the leakage is additive, and the concentration anomaly of ΛCDM on KiDS returns, −0.21 ± 0.06 dex (3.5 sigma). On the blue isolated galaxies of Brouwer et al. (2021), the VCG leads ΛCDM by 2.5 in ln Z and MOND leads it by 2.2, below the threshold of 3 fixed in advance: undecided. None of 40 synthetic ΛCDM universes reaches this lead (post-hoc), but it is the same anomaly seen on the same galaxies, it is not specific to the VCG, and it vanishes if haloes may be less concentrated. Main caveat: Brouwer et al. report that the MICE ΛCDM simulation, selected with the same isolation and the same redshift errors, reproduces their data, so the anomaly may come from the simplified halo model used here.

## Round 35 — [Note V85](NOTE_V85_TOUR_35_UNIVERS_SIMULE.md)

Round 35 applies the KiDS analysis to a simulated ΛCDM universe (MICE2 stacks by R. Monjo, isolated with true and with perturbed redshifts). A check made before reading the profiles shows that the softening and the map pixels of the simulation alone lower the apparent concentration by 0.30 to 0.50 dex between 100 and 800 kpc, so the pre-registered criterion of −0.10 dex could not discriminate. Beyond 200 kpc, where the simulation is reliable, KiDS has the same shape as MICE with true redshifts (post-hoc, p = 0.15, amplitude 1.08 ± 0.05) and the same apparent concentration in our model (−0.15 against −0.14 dex): no ΛCDM anomaly there. MICE with perturbed redshifts leaks more than KiDS does. The leads of a few units in ln Z quoted on KiDS in rounds 31 to 34 depended on the leakage and halo model and should not be cited. No update of the odds; no further round on KiDS without new data.

## Round 36 — [Note V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md)

Round 36 derives the phase rule contained in the V38.3 action itself. For a spherical wall between φ = 1 and φ = 0, the outward force per unit area is W(g_N) = (1/4πG) ∫ [g(y) − y] dy from 0 to g_N, the area between the MOND and Newtonian curves, whatever the interpolating function (checked by direct minimisation to 0.02 %). It must beat the pressure of the dust, which cannot enter φ = 1. In the deep-MOND regime W / P ≈ (4/3) √(g_N/a₀) → 0. With average haloes, a collisionless shell simulation gives W at most 48 % of the pressure: no bubble forms. A constant vacuum term Π sorts spirals, ellipticals and clusters at 97 % at the test radii, which formally meets the frozen criterion, but this is a known false success (round 27): it fails at other radii of the same objects, and the bubble then runs away at 0.17 c into the cosmic dust (post-hoc). The energy released for a Milky Way is 8.0 × 10⁵¹ J, five times less than published in V38.3, and pays 15 to 57 % of the published cost. The action does not even force the dust out: φ can settle at 1 − 10⁻⁵ with the dust in place, and gravity is then 2.9 times too strong at the edge of SPARC galaxies (post-hoc). Both cases fail, so the action has to be changed. The derivation has not been checked independently. Odds unchanged, against the letter of the frozen rule, as explained in the note.

## Round 37 — [Note V87](NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md)

Round 37 tests an idea of Valentin Richaud: the momentum of the Big Bang, or explosions across the Universe, would drive the expansion. On DESI DR2 BAO and the DES-Dovekie supernovae, a universe with momentum and matter but no dark energy is 307 in chi-squared behind flat ΛCDM, and pure coasting 302 to 588 behind. The published form of the idea, the momentum of voids (timescape, Wiltshire 2007), is level with ΛCDM on supernovae alone (+2) but 78 behind once DESI is added; with transverse distances only, which do not rely on our adapted radial formula, it is 12 behind (post-hoc). All supernovae and accreting black holes of cosmic history release about 1.3 × 10⁻⁵ of the dark energy density (2.6 × 10⁻⁵ at most), with a positive pressure that slows the expansion. For dark matter, late explosions come after the CMB already shows it, but a first-order phase transition in the first second remains possible: at 100 GeV, converting 6 × 10⁻¹² of the energy is enough (post-hoc). This is a published route, with a gravitational-wave signature for LISA. Dark energy odds: Λ 62, variable 26, other 11, coupled black holes 1. Dark matter odds unchanged. This round does not test the VCG.

## Round 38 — [Note V88](NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md)

Round 38 weighs an idea of Valentin Richaud: inertia, gravity and black holes would carry much more energy than believed, and inertia would add weight. All black holes (full mass), all motions, supernovae and accretion light together reach 4.3 × 10⁻⁴ of the critical density, 0.16 % of the dark matter, although about 99 % of the proton mass does come from motion and binding. In 173 SPARC galaxies, the weight added by speed is about 10⁻⁷ of what is needed. The serious form of the idea is modified inertia (Milgrom 1994), where a₀ could follow H(z). A joint fit of SPARC, MUSE-DARK III, RC100 (100 galaxies) and KROSS (210 galaxies), with one common mass error per survey, prefers a constant a₀ (Δ = −11.4), so the frozen rule applies (88.0 / 6.0 / 6.0). The verdict is fragile: at z ≈ 0.85 the three surveys give 1.0, 1.5 and 2.2 × 10⁻¹⁰ m/s², and doubling the mass errors reverses the sign (+8.0, post-hoc). Baryonic masses known to 0.06 dex at z = 1 or 0.12 dex at z = 2 would settle it. Milgrom's vacuum formula, a₀ = 2c²√(Λ/3), gives a constant a₀ but nine times too large. This round does not test the VCG.

## Round 39 — [Note V89](NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md)

Round 39 tests whether inertia can come from the vacuum (Milgrom 1999) and whether dark matter can be black holes born in the Big Bang. The response of a detector on a circular orbit is computed exactly in de Sitter space (checked on three known cases): at 200 km/s it reads 1/1433 of what Newton requires, in proportion to the orbital speed, and no energy gap gives a speed-independent reading (best spread 24 %, limit 10 %). With the scale fixed by dark energy, the best law of the family proposed by Gemini fails on 149 SPARC galaxies (Δ = +242 against McGaugh, 95 % interval [+48, +434]); left free, the scale comes out 9.2 times smaller than dark energy (post-hoc). Light has no inertia, yet lensing around isolated galaxies is 10 to 40 times what baryons give. Without the Galactic field, all these laws are rejected by wide binaries (Gaia DR3 and DR4, not blind). With inclination and molecular-gas errors, the round-38 verdict on a₀(z) is lost (Δ = +4.0, undecided). Primordial black holes of 10¹⁷ to 10²² g could still be all the dark matter: about 10⁻¹⁵ of the energy at birth is enough. The induced gravitational waves would give LISA a signal-to-noise ratio above 200 with the frozen recipe, but another common filter lowers it below 10 under 10¹⁸ g (post-hoc). Allowed is not the same as likely. The odds do not change (88.0 / 6.0 / 6.0, the last now split into MOND 3.0, primordial black holes 2.5, other 0.5). This round does not test the VCG.

## Round 40 — [Note V90](NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md)

Round 40 asks whether public data already exclude black holes born in the Big Bang as all the dark matter. Hawking photons are computed with exact grey-body factors (checked against Page's power and the maximal superradiance of light) and compared with the halo-shaped component of INTEGRAL/SPI: masses below 2.7 × 10¹⁷ g are excluded without spin, 9.9 × 10¹⁷ g with spin 0.9 (published limit without spin: 4 × 10¹⁷ g). With source stars of 4 to 15 solar radii and no retained event, Subaru excludes masses above 3.5 × 10²³ g. In simulated decades with all orbits refitted, the median change of the Earth–Mars distance is 0.35 mm for 10²⁰ g, far below the 1 m tracking noise, so nothing is detectable. The published exclusion based on the mass within 50 au (Loeb 2024) is not confirmed: the apparent solar mass loss in the simulation is about 110 times smaller than his estimate, with a simplified three-body model. For a slow first-order phase transition, the older method needs β/H between 3.8 and 8.2 and LISA would see the waves, but that method is disputed (Franciolini et al. 2026). Planck relics, an idea of Gemini, are allowed for initial masses from 0.6 g to 1.1 × 10⁶ g, if evaporation stops. One Hubble study of a single dwarf galaxy disfavours 10¹⁹ g at 3.7σ and is quoted separately. My odds do not change (88.0 / 6.0 / 3.0 / 2.5 / 0.5); Gemini's become 91.0 / 0.7 / 5.0 / 3.3. Surviving is not evidence. This round does not test the VCG.

## Round 41 — [Note V91](NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md)

Round 41 rebuilds, link by link, the Hubble test that disfavours 10¹⁹ g black holes as all the dark matter (Esser et al. 2025, one dwarf galaxy, 3.7σ). The capture of black holes by newborn stars is confirmed: 2.67 per 0.8 M☉ star against 2.34 published, after correcting an omission of mine (the stars move too; the first value was 3.2 times too high). The time needed to destroy the star is disputed by a factor of about 28,000: 250 million years with Bondi accretion, thousands of billions of years with the luminosity-limited scheme of Bellinger et al. (2023). A more detailed 2026 calculation (Cantiello et al.) supports Bondi. The weak link is Triangulum II: its velocity dispersion is only an upper limit, so its dark matter is not measured. The Bayes factor against "all the dark matter" is 538 if it is a dwarf like the others, 9 if nothing is assumed (both frozen in advance). In a ΛCDM cusp the dark matter moves faster than the stars, and the 3.7σ drop to 2.4σ (post-hoc); in a cored halo almost nothing is left. Eight other dwarfs with measured stellar mass functions say nothing; Segue 1 leans the same way as Triangulum II, weakly. The frozen rule gives "weakened": my odds do not change (88.0 / 6.0 / 3.0 / 2.5 / 0.5). If confirmed, the test would close 2 × 10¹⁷ to 2 × 10²⁰ g. Counting the stars of Segue 1, whose dark matter is measured, is the next useful observation. Gemini made no prediction in this round. This round does not test the VCG.

## Round 42 — [Note V92](NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md)

Round 42 follows Gemini's reply. An independent rewrite of the late-blooming bubble calculation agrees with the round-40 script to 5 %, while the published fit (Gouttenoire and Volansky 2023) gives an exponent 1.8 to 2.3 times larger; measuring the horizon in the average region removes most of the gap at β/H = 8 but not at 5 (post-hoc), and the rest is unexplained. A James Webb count of more than 10,000 stars in Boötes I, a galaxy with almost no dense dark matter, is used as a control: with ΛCDM cusps the published slopes of ten dwarfs still set no useful limit (Δχ² = 1.7). A forecast calibrated on the published Triangulum II analysis then asks which dwarf galaxies could settle the question. Counting all stars between 0.2 and 0.8 M☉ in the 20 nearby dwarfs with a measured dispersion would reach 5.6σ with cusps, 7.6σ with the published density and 1.4σ with cores; keeping only the 14 well-measured dispersions gives 3.5σ (post-hoc). The best targets are DELVE 2, Tucana V, Segue 1, Willman 1 and Boötes II. The limit comes from the dark matter of each galaxy, not from the number of stars. Cline (2024) had already refuted the ephemeris exclusion discussed in round 40; this was missed then. Gemini's three independent estimates of the capture agree with round 41. The odds do not change (88.0 / 6.0 / 3.0 / 2.5 / 0.5). This round does not test the VCG.

## Round 43 — [Note V93](NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md)

Round 43 tests three numerical predictions of Gemini. The 5.6σ forecast of round 42 falls to 4.5σ when Tucana V and Willman 1 are removed and Boötes II takes its 2023 dispersion, and also to 4.5σ when each galaxy may be empty of dark matter (2 % or 20 % probability, my judgement); both together give 3.8σ, and 2.4 to 3.2σ if tides halved or cut by a quarter the captures (post-hoc). Tidal stripping to 1 % of the mass lowers the captures by 25 to 56 %, because the halo shrinks to the size of the stars. Above 2 × 10²⁰ g the best probe computed here is X-ray microlensing of the neutron star SMC X-1: 8.4, 3.6 and 1.1 events per year at 2 × 10²⁰, 10²¹ and 10²² g if these black holes are all the dark matter, so 4 to 10 months of continuous exposure would give three events below 10²¹ g. The 11.7 days of RXTE and NICER archives are far too short (0.27 event at most). My calculation with the published cuts is 9 times less sensitive than the published NICER projection, and the reason is unknown. Monitoring white dwarfs of the Large Magellanic Cloud passes the frozen criterion with the ELT but fails once the light of the Cloud is included (post-hoc). No convincing method covers 2 × 10²² to 3.5 × 10²³ g. My odds do not change (88.0 / 6.0 / 3.0 / 2.5 / 0.5); Gemini's are 90.5 / 0.7 / 3.3 / 5.5. This round does not test the VCG.

## Round 44 — [Note V94](NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md)

Round 44 asks whether the weak gamma-ray excess of dwarf galaxies (Circiello et al. 2026, Fermi-LAT, 50 galaxies) follows their dark matter. With the full sample, the bb channel gives TS = 17.2 at 180 GeV and 1.7e-26 cm³/s; shuffled J-factors do as well in 0.9 % of cases, and one common particle is preferred to unrelated ordinary sources by a factor of 53. The frozen rule therefore reads "credible signal". **This is not a discovery:** Willman 1, already listed as doubtful in round 43, carries 10.1 of the 17.2; without it p = 0.053 and the factor is 6.3 (undecided), and without Willman 1 and Carina III nothing is left (post-hoc). The rule is applied as written, with a small shift: particles 88.0 → 91.0, hybrid 4.5, MOND 2.2, primordial black holes 1.9, other 0.4; it is withdrawn if Willman 1 is discarded. The thermal particle is excluded up to 119 GeV (bb), but only 51 GeV if J is halved and galaxies may be empty. The disagreement with the published NICER projection shrinks from 9 to 3.7 (I had misread the minimum duration) and is not explained. Hot subdwarfs of the Small Magellanic Cloud, an idea of Gemini, could reveal black holes of 1e23 to 3.5e23 g in 150 hours of Rubin (8 to 31 events in realistic versions, 1.6 to 3.2 in the most severe one), but see nothing at 2e22 g with the official sensitivity (post-hoc). This round does not test the VCG.

## Round 45 — [Note V95](NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md)

Round 45 checks the hint of round 44. When the dark matter content (J-factor) of every faint dwarf is recomputed with one recipe and the latest stellar dispersions, **the hint does not hold**: shuffled J-factors do as well in 3.7 % of cases (0.85 % before) and the preference for one common particle over unrelated ordinary sources falls from 53 to 3.4. The frozen rule sends my odds back to particles 88.0, hybrid 6.0, MOND 3.0, primordial black holes 2.5, other 0.5. My recipe may be low by 0.35 dex; raised by that amount, the test gives p = 0.015 and 15.8, still outside the rule (post-hoc). The same changes handed out at random keep the verdict of round 44 in only 2.5 % of draws, so that verdict hung on one table of J-factors. No source of 4FGL-DR4 or of the 16-year Fermi list lies within 0.2 degree of Willman 1 or Carina III; the blazar catalogues could not be fully searched. Gamma-ray bursts seen by two satellites 1.5 million km apart (Gemini's proposal, already published) would give 4.2 events for 300 bright bursts at 3e22 g with 5 % calibration, 38 with perfect calibration, and 0.2 if bursts are ten times larger. My validation failed on two of three published numbers (the low-mass edge), so nothing is quoted below 1e21 g. Fermi-GBM with Konus-Wind gives 1.1 event at best; archives of distant probes (1 au) could give 9 to 14 events per 1,000 shared bursts at 3e22 to 1e23 g, or less than one if bursts are ten times larger (post-hoc, number of shared bursts not checked). This round does not test the VCG.

## Round 46 — [Note V96](NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md)

Round 46 corrects round 45: the archives of a distant probe had already been searched. Marani et al. (1999) compared 60 gamma-ray bursts seen by both Ulysses and BATSE and found no suspicious difference. Their figure 2, read by eye, gives a scatter of −20 % to +36 % and a largest departure of a factor of 2.2. With 2026 cosmology and burst sizes, these real data exclude nothing: every limit on primordial black holes lies above 100 % of the dark matter. A forecast for 700 shared bursts (an estimate, not checked) gives at most 71 % at 3e22 g and 46 % at 1e23 g, provided no difference of a factor of 3 is found. That limit disappears if bursts are more than 1.5 to 2.6 times larger than assumed, if they are twice as close, or if 2 % of them show false differences (the first two are post-hoc); a third detector would cure the last point. No known blazar (5BZCAT, CRATES, WIBRaLS2, KDEBLLACS, 4FGL-DR4) lies within 0.2 degree of Willman 1 or Carina III; one flat-spectrum radio source lies 0.27 degree from Carina III, outside the criterion set in advance. Odds unchanged. This round does not test the VCG.

## Round 47 — [Note V97](NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md)

Round 47 replaces the two phases of VCG by a single time field, using the published equation of Blanchet and Skordis (2024, 2025). The phase rule then comes out of the equation: the amount of dust at rest depends only on the depth of the gravity well. Shallow wells (galaxies) keep almost no dust and follow the MOND-type law; in deep wells (clusters) the dust cannot stay at rest and flows like dark matter. Of 435 versions of the authors' DBI function, 3 satisfy both the 175 SPARC galaxies and the growth of structure at k = 0.2 per Mpc (at least 90 % of the cold dark matter amplitude); none passes the four criteria, so the frozen verdict is "narrow window" and the odds do not move. **Post-hoc checks weaken it:** at redshift 1 the best version holds the dust at rest in only 15 % of the galaxies, and no version of a finer grid passes if galaxies must have been quiet since z = 0.5. A hand-made step function solves this but piles dust around galaxies, raising the velocity at 400 kpc by 1.4 to 2.4. The two examples quoted in the paper give a growth 11 and 42 times too small in this simplified two-fluid calculation; the authors left the full comparison with data for later. The result depends on how J_Y is evaluated (with J_Y = 0 the window vanishes). The equation has no filter, and the unfiltered law is excluded by Cassini (Note V45). The wells of the 175 galaxies and 12 clusters differ by a factor of 11 at least, but groups, ellipticals and satellites are not tested, and μ₂D already fails on the Milky Way satellites (Note V67).
