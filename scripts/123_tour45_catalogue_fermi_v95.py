#!/usr/bin/env python3
"""Round 45 (note V95), part B: known gamma-ray sources around Willman 1 and Carina III.

The catalogues (4FGL-DR4, gll_psc_v35.fit ; 16-year list, gll_psc_v41.fit) come from the package fermipy 1.5.0 on PyPI and are not in the repository.
Usage: python3 scripts/123_tour45_catalogue_fermi_v95.py gll_psc_v35.fit gll_psc_v41.fit
"""
import hashlib, json, math, os, sys
import numpy as np, yaml
from astropy.io import fits
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round45"]["blazars"]
PLACES = {"Willman_1": (162.34, 51.05), "Carina_III": (114.63, -57.90)}

if __name__ == "__main__":
    area = math.pi * B["radius_deg"] ** 2
    out = {"expected_by_chance_in_one_circle": sum(B["counts"].values()) / 41253 * area, "catalogues": {}}
    for f in sys.argv[1:]:
        t = fits.open(f)[1].data; ra, de = np.radians(t["RAJ2000"]), np.radians(t["DEJ2000"])
        r = {"sha256": hashlib.sha256(open(f, "rb").read()).hexdigest(), "sources": len(t)}
        for n, (a, d) in PLACES.items():
            a, d = math.radians(a), math.radians(d)
            s = np.degrees(np.arccos(np.clip(np.sin(d) * np.sin(de) + np.cos(d) * np.cos(de) * np.cos(ra - a), -1, 1))); i = int(np.argmin(s))
            r[n] = {"nearest": str(t["Source_Name"][i]), "degrees": float(s[i]), "association": str(t["ASSOC1"][i]).strip(), "inside_the_circle": int(np.sum(s < B["radius_deg"]))}
        out["catalogues"][os.path.basename(f)] = r
    out["not_checked"] = ["5BZCAT, CRATES and WIBRaLS2 between 0.1 and 0.2 degree", "KDEBLLACS"]
    json.dump(out, open(os.path.join(ROOT, "results", "tour45_catalogue_fermi_v95.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
