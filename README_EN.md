# VCG — Gravitational Coherence Vacuum

**What if dark matter and the gravity of galaxies were two faces of one field?** This repository explores the idea in public, mistakes included.

[Version française](README.md) · [The project in 15 images](docs/GALLERY_EN.md) · [One-page summary](SUMMARY_EN.md) · [Round-by-round summary](docs/TOURS_EN.md) · [Technical details](docs/DETAILS_TECHNIQUES.md) · [Interactive app](https://azertylm.github.io/VCG-l-enqu-te/)

> **Before you read:** amateur research by Valentin Richaud, with AI-assisted calculations (Claude, challenged by Gemini). Nothing here is peer-reviewed. No discovery is claimed.

![Diagram of VCG: one time field that flows like dark matter in clusters and strengthens gravity in quiet galaxies](docs/img/vcg_idee_en.svg)

## In two minutes

**The problem.** Stars at the edge of galaxies orbit too fast for the matter we see. Either there is invisible matter, or gravity changes when it becomes very weak. The first idea works better in clusters and in the young Universe. The second sums up galaxies surprisingly well.

**The VCG idea.** Do not choose. A single field tied to time would do both: it flows like dust in clusters, and it strengthens gravity in quiet galaxies.

**Where we are.** The gravity law describes galaxies well. But the equation meant to switch from one behaviour to the other does not work, as we showed ourselves. **VCG is being rebuilt** with one field instead of two. The rule that comes with it, the depth of the gravity well, failed on galaxy groups and ellipticals. And when its dust is followed since the Big Bang, it stays too agitated: galaxies get only 41% of the gravity they need ([note V102](docs/NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md), in French). That version is now closed too ([note V104](docs/NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md), in French). A published two-field theory probably does not save it either ([note V105](docs/NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md), in French).

## VCG today

| | Question | Current answer |
| :-: | :--- | :--- |
| ✅ | Does it describe how galaxies rotate? | Yes, almost as well as the best known law, on 145 galaxies. Some dark-matter haloes still do better. |
| ✅ | Does it respect the Solar System? | Yes, thanks to a filter. Without it, the Cassini probe rules it out. |
| 🟡 | Is it compatible with the young Universe? | Yes so far, with dark energy put in by hand. |
| ❌ | Does it know when to switch behaviour? | Not yet. The new version's rule failed on 32 galaxy groups and ellipticals. |
| 🔧 | What now? | The one-field version is closed: of six conditions, it met one, and three only partly. A cause that calms the field is missing. A field that condenses, like a superfluid, has one, and its core forms in our simulation. But the same repulsion would stop small galaxies from being born in the young Universe: something must switch it on late ([note V110](docs/NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md), in French). |

![Measured gravity in 145 galaxies compared with the VCG law and with Newton](docs/img/sparc_loi_en.png)

*Each point is a real measurement in a galaxy (SPARC data). The dashed line is Newtonian gravity with visible matter only. The orange curve is the VCG law, with one fitted number.*

## Has this advanced human knowledge?

Not in the sense of a discovery. Perhaps a little, as an open worksite: dead ends closed with their calculations, checks of published results, and a method where each prediction is written before the result. Experts would have to judge. Claude's current bet is 92.5% for one or several particles and 1.5% for hybrid theories, VCG included.

The full review is in French: [docs/BILAN.md](docs/BILAN.md).

## Reproduce

```bash
git clone https://github.com/azertylm/vcg-theory.git
cd vcg-theory
pip install -r requirements.txt
python run_all.py        # about 3 minutes
```

The tests check the calculations, not the physical validity of the theory.

Contact: Valentin Richaud, `contact@alphabette.fr`. [MIT licence](LICENSE).
