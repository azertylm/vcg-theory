"""Note V44: Claude's bets, calculations 1 (LambdaCDM haloes on SPARC) and 2 (anthropic Lambda).

The predictions (sections 1 and 2 of the note) were committed before the calculations (e412c4c); their SHA-256
is frozen here so that they cannot be edited afterwards.
"""
import hashlib
import importlib.util
import json
import math
import os
import re

import numpy as np
import pytest
import yaml
from numeric_close import assert_close

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("notes_tours", os.path.join(BASE, "scripts", "notes_tours.py"))
NOTES = importlib.util.module_from_spec(_spec)                       # the 27 frozen notes V51 to V77, put back together
_spec.loader.exec_module(NOTES)
PREDICTIONS_SHA256 = "24dd2c63a224888ad183a93d6a51271bee309c7bdba7f144593329bdb9803f85"
ROUND1_RESULTS_SHA256 = "322c75a945a229ab5209df644977181306bcf004122739afafbf3f06bae57a1c"   # section 3, commit 7e14232
ROUND2_PREDICTIONS_SHA256 = "7ca5c6b5517b3d7d16bb757f2280991caafa05e9e52a3a3a8d436e8f4f50b9fc"  # section 4, commit 6731ea4
ROUND2_JSON = os.path.join(BASE, "results", "tour2_dc14_v44.json")
ROUND2_RESULTS_SHA256 = "db891836c68aa2d6bfdde909eed2d685dfaf458fc407fecad427f1d18c73fa1b"   # section 5, commit 6dd9f68
ROUND3_PREDICTIONS_SHA256 = "fc4d47aef3f207ee667d8f47805a9271318a483e29f46254d848597c429c8b7e"  # section 6, commit 7e9f71f
ROUND3_RESULTS_SHA256 = "bb6c06e57687f316b6a741393583e3f3c2f4f8ab73e358883739b5ebb2282461"  # section 7, commit ccc7ae5
ROUND4_PREDICTIONS_SHA256 = "e172e93fb6e127a2408b45bc90c3a190554528f138df051c041c00e94aa149ae"  # section 8, commit c259186
ROUND4_RESULTS_SHA256 = "873218345ff04068e5deee5e7a8fc688bf668da033fcf34d52bc98990dc26eef"  # section 9, commit 6d04cda
ROUND5_PREDICTIONS_SHA256 = "4b06b026f96c98fd1e61109eb8fab4d0c55eee5ef70bdcbffe228f7dd4d567b5"  # section 10, commit 8ded14b
ROUND5_RESULTS_SHA256 = "22f197db7617528ea48b1ecb658fbca31ee6a479e42de9807f908e3ce5c1c622"  # section 11, commit dee6b7d
ROUND6_PREDICTIONS_SHA256 = "5fe77c0f68a71200f27ba8eba816ec2b749625f1c92447ed37ef89fdaccc8362"  # section 12, commit 4e7dca5
ROUND6_RESULTS_SHA256 = "5aa0b96a91604e6a232c519031c2cd9fd90ed288355d7bd03b742011cb1a99f1"  # section 13, commit 51644d8
ROUND7_PREDICTIONS_SHA256 = "f79e0b7b08944a9cd24f4794c92b0c36b1c48a75b30919a76b65af034a8fedad"  # section 14, commit ecdeb19
ROUND7_RESULTS_SHA256 = "a4b563b7f853d03cc26d8897a415a4123fdfa58f198c5fdc65acf1a5e9159e3b"  # section 15, commit b5d5129
ROUND8_PREDICTIONS_SHA256 = "cfabd74abcca6304196ff662a8b3689a703dd3eb11d818465b7736637c2ddf08"  # section 16, commit 3f1177a
ROUND8_RESULTS_SHA256 = "4c41b2e399d89a1b6c44ff10583bb7c7bd1265ffde8edf7270ba0d5ed575bff2"  # section 17, commit 5276f98
ROUND9_PREDICTIONS_SHA256 = "74e3f511ae64ff0276fa4cbb08d9432cb47a6816f363cbc156ad58f326d10851"  # section 18, commit 05b978b
ROUND9_RESULTS_SHA256 = "69cc032fa9d7eae7365b2975a60a6af4e3c49658a045803362f92f207d8aa96b"  # section 19, commit 2d80a1a
ROUND10_PREDICTIONS_SHA256 = "ad6b5865e3c5e1981f6c20245c2cc480dd7dc486ccdddc8bca61522d53f53b77"  # section 20, commit 7429f6c
ROUND10_RESULTS_SHA256 = "742a644ee945e0f8a79c34954c1ec71a9187272a25c9a513c4734555292ad465"  # section 21, commit da76d6b
ROUND11_PREDICTIONS_SHA256 = "229eaf2da4ec6bc4777b1bf64bd960ed2c3c97f9694ecae3c2937a3a29919416"  # section 22, commit f4f3c61
ROUND11_RESULTS_SHA256 = "24a5cf155e6e7e8aca7de8a873e913c3f76aee2124ec9cf9e7233be008667471"  # section 23, commit 8371d73
ROUND12_PREDICTIONS_SHA256 = "3f905c73a69b66bf58791bdf80ae8a6aa8644c3cb09b16fe3e83718bf1194d89"  # section 24, commit e70fe5a
ROUND12_RESULTS_SHA256 = "5274a725d6107cce5a8ddbdec06bb0b90fd3db25ac9cc1e132a6974162398165"  # section 25, commit 7d52815
ROUND13_PREDICTIONS_SHA256 = "5d9229f6274305778db53f8a50f0f4ea8d50ae01d92be5b5b8f4eb54843e59ad"  # section 26, commit a453acd
ROUND13_RESULTS_SHA256 = "7c5079aeb47df1d57d15c0a819df8607c7844cd6b1d58e20ea2748debc4dbbca"  # section 27, commit f41e148
ROUND14_PREDICTIONS_SHA256 = "6d8b5b793c71019628875d16771cb4d144a09fbba5a29a04b99971d14b66264a"  # section 28, commit 08a9d9d
ROUND14_RESULTS_SHA256 = "8808424da86371af5cdffa9e2d5e9968e79f206795f0c9528790471e51121fb7"  # section 29, commit 93972eb
ROUND15_PREDICTIONS_SHA256 = "23b550f445e568c0a7e2ace3558caabca5ad74551e659e8ed97f8dda5b2eac83"  # section 30, commit 6f52fbc
ROUND15_RESULTS_SHA256 = "02f374b9b10bfbadaf4bdfa96695573df9fcc0f43c119fe0e1e1e44dd8e02540"  # section 31, commit 68b6713
ROUND16_PREDICTIONS_SHA256 = "e4840448c5caa31d554e95842df5aa922b261f65198b26b60f4e4e7c89da7040"  # section 32, commit ff3cd5f
ROUND16_RESULTS_SHA256 = "34e775f662874ece2e5350db626d189e9a4b52f756c68539db4889b0763cb49e"  # section 33, commit 60525e7
ROUND17_PREDICTIONS_SHA256 = "37e65e9f11cd84be6fcd2403b3f489cb05ffdae9481920b45731bd66b5889f26"  # section 34, commit a66fd7f
ROUND17_RESULTS_SHA256 = "1950a4971bbabaef4c3f5c8031536c2abf18e7a8882827b880e3ffdb997231e6"  # section 35, commit 7db2e44
ROUND18_PREDICTIONS_SHA256 = "2481baf07863ebad6c7f92f2bed16b01dde926cdcf2f4ad1143b0f120ed4bae7"  # section 36, commit 073ddf8
ROUND18_RESULTS_SHA256 = "35db9b920dc203a5bd7c0a1a873566849a77c637a05de749ac13e32695faba39"  # section 37, commit 1890c08
ROUND19_PREDICTIONS_SHA256 = "51348590ddd5e94aa4ad687eecbdfeb2af3ed234add937b2a14715ba95b87204"  # section 38, commit db795ad
ROUND20_PREDICTIONS_SHA256 = "c6155aed113507ef5d1480aa5e4fcf6453be94491b06ab16e3a0c76f89a7e34c"  # section 39, commit 3a2c8ba
ROUND19_RESULTS_SHA256 = "7f4b5484650aa75fba201355d85131b9e43ab8379719dbf1fc5dcd25898f0ce3"  # section 40
ROUND20_RESULTS_SHA256 = "c8246a4d1564f6376583d14dec0b6aa2d6778f342def8ebe8f2fc7d5ad662fbb"  # section 41, commit a1f56ba
ROUND21_PREDICTIONS_SHA256 = "2da9519889af1dc2f59064cfabf3ab6d93191495d8975e8a9d5d3334d8e79f05"  # section 42, commit d6dd0ed
ROUND21_RESULTS_SHA256 = "67cfabac6dec44a40d0e50f1de1ae96358018939f0dc8140fcad6cd01a1da91d"  # section 43, commit ac16b3c
ROUND21B_PREDICTIONS_SHA256 = "93d4ee40e0169508f38b391f83a4034e740b24ba98107598ec961022cb706aec"  # section 44, commit cce780d
ROUND21B_RESULTS_SHA256 = "1e5a06bc1fc0e457e394bc8a183489696d56898b21b379273a192dc91b6f8351"  # section 45, commit fe5c992
ROUND22_PREDICTIONS_SHA256 = "c3442a5fcf8e2460d4c876b0e18a3e8f43d7d7346042cfa3e02887e8e39a8f74"  # section 46, commit 4f416da
ROUND22_RESULTS_SHA256 = "e418fa8c07e2f5f65ec271a44e41047d63decc334db0c5e3ec749ba381c515cf"  # section 47, commit 01e58ae
ROUND23_PREDICTIONS_SHA256 = "f2185863e2b0554655791b71792808ed71647cd1e7748620491f95f45690a44a"  # section 48, commit 9336d5a
ROUND23_RESULTS_SHA256 = "25e37760285d6113009eeea710c22242d517a9a6936f3015b0dddaca43a01edf"  # section 49, commit 15d4fc5
ROUND24_PREDICTIONS_SHA256 = "6e0af2f76f760caeb1b06f661ba211d2132fb51e6aece4e776fb50ccbef19dc0"  # section 50, commit eb88b09
ROUND24_RESULTS_SHA256 = "1009da454f6bf09ea1beb49e120cba01ea530ccd64c7da92c8510b6b727db98b"  # section 51, commit ea51b4f
ROUND25_PREDICTIONS_SHA256 = "56a95f898807e5f2217974bf09bf7430108d3553e0ee831b0455722b6f32bc8b"  # section 52, commit edcedcf
ROUND25_RESULTS_SHA256 = "c63cbd1c98b3e508a95b5cdf7969f194305cc158d436d3f6e2b67316dc9e77b9"  # section 53, commit 77e2937
ROUND26_PREDICTIONS_SHA256 = "609cdbd520016e2cf00bc2c0410c42f7f82b38d3d397bc26d3fdb2b93c42b4c3"  # section 54, commit 15da862
ROUND26_RESULTS_SHA256 = "5b075bb07eb9ed78650c4c15e98d07a62683027de1a55e8740cc4b20e4abda61"  # section 55, commit 36e6a47
ROUND27_PREDICTIONS_SHA256 = "8dfd1dee3c5699ac6aa5011c00a4584e61a65475291ff9c79febc4ba4a75fcd3"  # section 56, commit e983c45
YAML_ROUND11 = os.path.join(BASE, "data", "literature", "paris_v44.yaml")
ROUND3_JSON = os.path.join(BASE, "results", "tour3_audit_v44.json")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def halos():
    return _module("halos_v44", "16_lcdm_halos_sparc_v44.py").run()


@pytest.fixture(scope="module")
def anthropic():
    return _module("lambda_v44", "17_lambda_anthropique_v44.py").run()


def test_notes_are_the_original_text():
    """One note per round, V51 to V77: together they give back the Note V44 of commit df657df, byte for byte, and its table of contents lists them all."""
    assert hashlib.sha256(NOTES.text().encode()).hexdigest() == NOTES.SHA256
    assert list(NOTES.files()) == list(range(51, 78)) and list(NOTES.sections()) == list(range(58))
    with open(os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md"), encoding="utf-8") as f:
        index = f.read()
    for n, p in NOTES.files().items():
        assert f"| [V{n}]({os.path.basename(p)}) | {n - 50} |" in index and os.path.getsize(p) < 30000
        assert all(re.match(rf"## \d+\. (Tour {n - 50}\b)?", x) for k, (m, x) in NOTES.sections().items() if m == n and k)


def test_predictions_were_not_edited():
    t = NOTES.text()
    assert hashlib.sha256(t[: t.index("## 3. Résultats")].encode()).hexdigest() == PREDICTIONS_SHA256


def test_rounds_are_frozen():
    t = NOTES.text()
    i3, i4, i5 = t.index("## 3. Résultats"), t.index("## 4. Tour 2"), t.index("## 5. Tour 2")
    h = lambda x: hashlib.sha256(x.rstrip("\n").encode()).hexdigest()
    assert h(t[i3:i4]) == ROUND1_RESULTS_SHA256
    assert h(t[i4:i5]) == ROUND2_PREDICTIONS_SHA256
    i6, i7 = t.index("## 6. Tour 3"), t.index("## 7. Tour 3")
    assert h(t[i5:i6]) == ROUND2_RESULTS_SHA256
    assert h(t[i6:i7]) == ROUND3_PREDICTIONS_SHA256
    i8, i9, i10, i11 = t.index("## 8. Tour 4"), t.index("## 9. Tour 4"), t.index("## 10. Tour 5"), t.index("## 11. Tour 5")
    i12, i13 = t.index("## 12. Tour 6"), t.index("## 13. Tour 6")
    assert h(t[i7:i8]) == ROUND3_RESULTS_SHA256
    assert h(t[i8:i9]) == ROUND4_PREDICTIONS_SHA256
    assert h(t[i9:i10]) == ROUND4_RESULTS_SHA256
    assert h(t[i10:i11]) == ROUND5_PREDICTIONS_SHA256
    assert h(t[i11:i12]) == ROUND5_RESULTS_SHA256
    assert h(t[i12:i13]) == ROUND6_PREDICTIONS_SHA256
    i14, i15 = t.index("## 14. Tour 7"), t.index("## 15. Tour 7")
    assert h(t[i13:i14]) == ROUND6_RESULTS_SHA256
    assert h(t[i14:i15]) == ROUND7_PREDICTIONS_SHA256
    i16 = t.index("## 16. Tour 8")
    assert h(t[i15:i16]) == ROUND7_RESULTS_SHA256
    i17 = t.index("## 17. Tour 8")
    assert h(t[i16:i17]) == ROUND8_PREDICTIONS_SHA256
    i18 = t.index("## 18. Tour 9")
    assert h(t[i17:i18]) == ROUND8_RESULTS_SHA256
    i19 = t.index("## 19. Tour 9")
    assert h(t[i18:i19]) == ROUND9_PREDICTIONS_SHA256
    i20 = t.index("## 20. Tour 10")
    assert h(t[i19:i20]) == ROUND9_RESULTS_SHA256
    i21 = t.index("## 21. Tour 10")
    assert h(t[i20:i21]) == ROUND10_PREDICTIONS_SHA256
    i22 = t.index("## 22. Tour 11")
    assert h(t[i21:i22]) == ROUND10_RESULTS_SHA256
    i23 = t.index("## 23. Tour 11")
    assert h(t[i22:i23]) == ROUND11_PREDICTIONS_SHA256
    i24 = t.index("## 24. Tour 12")
    assert h(t[i23:i24]) == ROUND11_RESULTS_SHA256
    i25 = t.index("## 25. Tour 12")
    assert h(t[i24:i25]) == ROUND12_PREDICTIONS_SHA256
    i26 = t.index("## 26. Tour 13")
    assert h(t[i25:i26]) == ROUND12_RESULTS_SHA256
    i27 = t.index("## 27. Tour 13")
    assert h(t[i26:i27]) == ROUND13_PREDICTIONS_SHA256
    i28 = t.index("## 28. Tour 14")
    assert h(t[i27:i28]) == ROUND13_RESULTS_SHA256
    i29 = t.index("## 29. Tour 14")
    assert h(t[i28:i29]) == ROUND14_PREDICTIONS_SHA256
    i30 = t.index("## 30. Tour 15")
    assert h(t[i29:i30]) == ROUND14_RESULTS_SHA256
    i31, i32 = t.index("## 31. Tour 15"), t.index("## 32. Tour 16")
    assert h(t[i30:i31]) == ROUND15_PREDICTIONS_SHA256
    assert h(t[i31:i32]) == ROUND15_RESULTS_SHA256
    i33, i34 = t.index("## 33. Tour 16"), t.index("## 34. Tour 17")
    assert h(t[i32:i33]) == ROUND16_PREDICTIONS_SHA256
    assert h(t[i33:i34]) == ROUND16_RESULTS_SHA256
    i35, i36 = t.index("## 35. Tour 17"), t.index("## 36. Tour 18")
    assert h(t[i34:i35]) == ROUND17_PREDICTIONS_SHA256
    assert h(t[i35:i36]) == ROUND17_RESULTS_SHA256
    i37, i38 = t.index("## 37. Tour 18"), t.index("## 38. Tour 19")
    assert h(t[i36:i37]) == ROUND18_PREDICTIONS_SHA256
    assert h(t[i37:i38]) == ROUND18_RESULTS_SHA256
    i39, i40, i41 = t.index("## 39. Tour 20"), t.index("## 40. Tour 19"), t.index("## 41. Tour 20")
    assert h(t[i38:i39]) == ROUND19_PREDICTIONS_SHA256
    assert h(t[i39:i40]) == ROUND20_PREDICTIONS_SHA256
    assert h(t[i40:i41]) == ROUND19_RESULTS_SHA256
    i42 = t.index("## 42. Tour 21")
    assert h(t[i41:i42]) == ROUND20_RESULTS_SHA256
    assert h(t[i42:t.index("## 43. Tour 21")]) == ROUND21_PREDICTIONS_SHA256
    assert h(t[t.index("## 43. Tour 21"):t.index("## 44. Tour 21")]) == ROUND21_RESULTS_SHA256
    assert h(t[t.index("## 44. Tour 21"):t.index("## 45. Tour 21")]) == ROUND21B_PREDICTIONS_SHA256
    assert h(t[t.index("## 45. Tour 21"):t.index("## 46. Tour 22")]) == ROUND21B_RESULTS_SHA256
    assert h(t[t.index("## 46. Tour 22"):t.index("## 47. Tour 22")]) == ROUND22_PREDICTIONS_SHA256
    assert h(t[t.index("## 47. Tour 22"):t.index("## 48. Tour 23")]) == ROUND22_RESULTS_SHA256
    assert h(t[t.index("## 48. Tour 23"):t.index("## 49. Tour 23")]) == ROUND23_PREDICTIONS_SHA256
    assert h(t[t.index("## 49. Tour 23"):t.index("## 50. Tour 24")]) == ROUND23_RESULTS_SHA256
    assert h(t[t.index("## 50. Tour 24"):t.index("## 51. Tour 24")]) == ROUND24_PREDICTIONS_SHA256
    assert h(t[t.index("## 51. Tour 24"):t.index("## 52. Tour 25")]) == ROUND24_RESULTS_SHA256
    assert h(t[t.index("## 52. Tour 25"):t.index("## 53. Tour 25")]) == ROUND25_PREDICTIONS_SHA256
    assert h(t[t.index("## 53. Tour 25"):t.index("## 54. Tour 26")]) == ROUND25_RESULTS_SHA256
    assert h(t[t.index("## 54. Tour 26"):t.index("## 55. Tour 26")]) == ROUND26_PREDICTIONS_SHA256
    assert h(t[t.index("## 55. Tour 26"):t.index("## 56. Tour 27")]) == ROUND26_RESULTS_SHA256
    assert h(t[t.index("## 56. Tour 27"):t.index("## 57. Tour 27")]) == ROUND27_PREDICTIONS_SHA256


def test_json_on_disk_is_current(halos, anthropic):
    for out, name in ((halos, "lcdm_halos_sparc_v44.json"), (anthropic, "lambda_anthropique_v44.json")):
        with open(os.path.join(BASE, "results", name), encoding="utf-8") as f:
            assert_close(json.load(f), json.loads(json.dumps(out)), name)


def test_likelihood_reproduces_frozen_control(halos):
    for rule in ("M1", "M2a"):
        assert abs(halos[rule]["check_mcgaugh_vs_frozen_control"]) < 1e-6


def test_halo_relations(halos):
    m = _module("halos_v44b", "16_lcdm_halos_sparc_v44.py")
    for lm in (10.5, 11.5, 12.5):
        ms = m.mstar_over_mhalo(lm) * 10 ** lm
        assert abs(m.log_m200_from_mstar(ms) - lm) < 1e-8
    assert abs(m.c200(12.0 - __import__("math").log10(m.H)) - 10 ** 0.905) < 1e-9
    r200 = (3 * 1e12 / (4 * 3.141592653589793 * 200 * m.RHO_C)) ** (1 / 3)
    assert abs(m.v2_nfw(r200, 12.0) - m.G_KPC * 1e12 / r200) < 1e-6 * m.G_KPC * 1e12 / r200


def test_verdicts_as_reported(halos, anthropic):
    v = halos["verdicts"]
    assert v["P1_L0_worse_than_McGaugh_by_100_both_rules"] and v["P2_L0_rms_at_least_0.16_M1"]
    assert not v["P3_inner_low_mass_residual_below_minus_0.1_M1"]
    assert not v["P4_L1_raw_worse_than_McGaugh_M1"] and not v["P5_L1_with_BIC_worse_than_McGaugh_M1"]
    assert not anthropic["P6_between_3_and_25_percent_1e11_to_1e13"]
    assert 0.029 < anthropic["P6_range"][0] < 0.03


def test_fair_comparison_favours_mond_type_laws(halos):
    for rule in ("M1", "M2a"):
        fc = halos[rule]["fair_comparison"]
        assert all(fc[k] > 400 for k in fc if k != "sign")


def test_growth_and_normalisation(anthropic):
    g = anthropic["growth"]
    assert abs(g["D_inf"] - g["D_inf_analytic"]) < 1e-5
    c = anthropic["cosmology"]
    assert abs(c["sigma8_check"] / c["sigma8_input"] - 1) < 0.005
    for r in anthropic["by_mass_msun"].values():
        assert abs(r["delta_c_1.686"]["check_norm"] - 1) < 1e-4
    ps = [anthropic["by_mass_msun"][k]["delta_c_1.686"]["p_rho_le_obs"] for k in ("1e+10", "1e+11", "1e+12", "1e+13")]
    assert ps == sorted(ps)


def test_desi_scaling(anthropic):
    d = anthropic["desi_scaling"]
    assert abs(d["if_real_final_bao_cmb_sigma"] - 3.1 * (5 / 3) ** 0.5) < 1e-3
    assert abs(d["if_fluctuation_median_sigma_2dof"] - 0.6745) < 1e-3


def test_note_quotes_the_scripts():
    t = NOTES.text()
    for s in ("+977", "+1 340", "−985,7", "−3 313,8", "−3 777,4", "+464", "+561", "+695", "+808", "0,176", "−0,087",
              "2,98 %", "6,6 %", "16 %", "4,0σ", "0,67σ", "70 %", "20 %", "e412c4c"):
        assert s in t, s


# ----------------------------------------------------------------------- round 2 (script 18, about 3 min: checked on disk)
@pytest.fixture(scope="module")
def t2():
    return _module("tour2_v44", "18_tour2_dc14_v44.py")


@pytest.fixture(scope="module")
def r2():
    with open(ROUND2_JSON, encoding="utf-8") as f:
        return json.load(f)


def test_dc14_profile(t2):
    from scipy.integrate import quad
    assert t2.dc14_shape(-5.0) == (1.0, 3.0, 1.0)
    a, b, g = t2.dc14_shape(-2.7)
    assert abs(a - 2.5165) < 1e-3 and abs(b - 2.5074) < 1e-3 and abs(g - 0.2344) < 1e-3
    for (a, b, g) in ((1.0, 3.0, 1.0), (a, b, g), t2.dc14_shape(-1.3)):
        for y in (0.3, 3.0, 30.0):
            num = quad(lambda x: x ** (2 - g) * (1 + x ** a) ** (-(b - g) / a), 0, y, limit=400)[0]
            assert abs(t2.enclosed(y, a, b, g) / num - 1) < 1e-6
    assert 0.03 < t2.m200_to_mvir(11.0) - 11.0 < 0.1
    assert 100 < t2.DELTA_VIR < 106


def test_round2_likelihood_matches_round1_at_prior_centres(t2):
    import math
    import numpy as np
    err = t2.read_errors()
    g = t2.E11.sparc_control()[0]
    gx = t2.Galaxy(g, err[g["name"]], "M1")
    th = [math.log10(gx.yd0), 1.0, gx.inc]
    d2 = gx.m2lnp(th, "McGaugh_1.062", 0.05)[2]
    d1 = t2.E11.residuals(g, "M1", "McGaugh_1.062")[0]
    assert np.allclose(d1, d2, atol=1e-12)


def test_round2_verdicts_and_numbers(r2):
    v = r2["verdicts"]
    assert v["R1_DC14_beats_NFW_by_200_m2lnP_M1"] and v["R5_p_below_2pct_logQ_1e12"] and v["rule_r5_p_below_1pct"]
    assert not (v["R2_mu2D_beats_DC14_by_10_m2lnZ_M1"] or v["R3_share_prefer_mu2D_40_70_M1"] or v["R4_NFW_behind_McGaugh_by_100_ci_above_0_M1"])
    for rule in ("M1", "M2a"):
        c = r2["A_sparc"][rule]["comparisons"]
        assert c["DC14_vs_mu2D"]["delta_m2lnZ"] < -900 and c["DC14_vs_mu2D"]["boot_95"][1] < 0
        assert c["mu2D_vs_McGaugh"]["boot_95"][0] < 0 < c["mu2D_vs_McGaugh"]["boot_95"][1]
        assert c["NFW_vs_McGaugh"]["boot_95"][0] < 0 < c["NFW_vs_McGaugh"]["boot_95"][1]
    for v_ in r2["A_sparc"]["sensitivity_common_sigma_M1_exploratory"].values():
        assert v_["DC14_vs_mu2D"]["boot_95"][1] < 0
    q = r2["B_lambda_Q"]["1e+12"]
    assert q["uniform"]["p_rho_le_obs"] < q["log_uniform"]["p_rho_le_obs"] < q["Q_fixed"]["p_rho_le_obs"] < q["power_minus_4"]["p_rho_le_obs"]


def test_note_quotes_round2():
    t = NOTES.text()
    for s in ("−1 005,6", "[−1 549 ; −541]", "11 sur 62", "−297,3", "+21,0", "0,46 %", "47 %", "78 %", "12 %",
              "4 prédictions justes sur 11", "6731ea4", "790", "1 390"):
        assert s in t, s


# ----------------------------------------------------------------------- round 3 (script 19, 10-30 min: checked on disk)
def test_round3_audit(r2):
    with open(ROUND3_JSON, encoding="utf-8") as f:
        r3 = json.load(f)
    a = r3["A_concentration"]
    assert abs(a["delta_total"] - r2["A_sparc"]["M1"]["comparisons"]["DC14_vs_mu2D"]["delta_m2lnZ"]) < 0.5
    assert abs(a["delta_total"] - sum(x["delta"] for x in a["top5"]) - a["delta_without_top5"]) < 0.5
    c = r3["C_nested"]
    assert abs(c["delta_laplace_sum"] - sum(g["delta_laplace"] for g in c["galaxies"])) < 0.05
    assert c["relative_difference"] < 0.02 and c["same_sign_count"] == 10
    assert not any(g[m]["hit_maxcall"] for g in c["galaxies"] for m in ("DC14", "mu2D_0.77"))
    for k in ("k_1_Rd", "k_2_Rd"):
        d = r3["D_correlated"][k]
        assert d["delta_vs_mu2D"] < 0 and d["boot_95"][1] < 0
        assert all(m["hessian_pd"] == 62 for m in d["models"].values())
    v = r3["verdicts"]
    assert v["S1_top5_share_30_70"] and v["S2_nested_confirms_laplace"] and v["S3_corr_k1_halves_delta"]
    assert v["S4_corr_negative_ci_below_0_k1_k2"] and not v["S5_out_of_domain_3_15"] and not v["S6_nfw_above_changes_lt_100"]
    assert v["rule"] == "round 2 holds: keep 78 / 12"


def test_note_quotes_round3():
    t = NOTES.text()
    for s in ("−429,1", "−330,9", "[−579 ; −97]", "−558,4", "−561,6", "0,6 %", "−822,9", "50 %", "−502",
              "9 prédictions justes sur 17", "7e9f71f", "d66df59", "+18,6", "+20,1", "−986,9", "[−1 523 ; −529]", "+13,6",
              "−1 033,6", "[−1 575 ; −582]", "0,04 %", "−5 092,6"):
        assert s in t, s


# ----------------------------------------------------------------------- round 3, section B redone (script 20, about 20 min)
def test_round3_domain_redone():
    with open(os.path.join(BASE, "results", "tour3_domaine_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(ROUND3_JSON, encoding="utf-8") as f:
        r3 = json.load(f)
    assert d["variant_likelihood_matches_script19"]
    a = d["script19_variant_audit"]
    assert a["failures"] == ["NGC5985", "NGC6674", "UGC03205", "UGC09133"] and a["n_variant_hessian_not_pd"] == 4
    n = d["nested"]
    rows = n["per_galaxy"]
    assert len(rows) == 62 and not n["any_hit_maxcall"]
    assert abs(sum(r["change"] for r in rows) - n["change_variant_minus_round2"]) < 0.05
    assert abs(n["delta_round2_vs_mu2D"] - r3["A_concentration"]["delta_total"]) < 0.5
    assert abs(n["delta_variant_vs_mu2D"] - n["delta_round2_vs_mu2D"] - n["change_variant_minus_round2"]) < 0.05
    assert n["boot_95"][1] < 0 and n["refined"] == ["NGC2955", "NGC5371", "NGC6674", "UGC02885", "UGC05721"]
    assert all("first_pass" in r for r in rows if r["refined"])
    assert d["S6_nfw_above_changes_lt_100_corrected"]
    assert abs(n["change_variant_minus_round2"]) < 100 and abs(n["change_shared_region_estimate"]) < 100


# ----------------------------------------------------------------------- round 3, mu_2D by nested sampling (script 21, about 25 min)
def test_round3_full_nested():
    with open(os.path.join(BASE, "results", "tour3_nested_complet_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour3_domaine_v44.json"), encoding="utf-8") as f:
        dom = {r["name"]: r for r in json.load(f)["nested"]["per_galaxy"]}
    rows = d["per_galaxy"]
    assert len(rows) == 62 and not d["any_hit_maxcall"]
    assert all(r["DC14_nested"] == dom[r["name"]]["m2lnZ_round2_nested"] for r in rows)
    assert abs(sum(r["delta_nested"] for r in rows) - d["delta_DC14_vs_mu2D_nested"]) < 0.05
    assert abs(d["delta_DC14_vs_mu2D_laplace"] + 1005.55) < 0.5
    assert d["boot_95_nested"][1] < 0 and d["mu2D_laplace_vs_nested_max_abs"] < 5


# ----------------------------------------------------------------------- round 4 (script 22, about 15 min: checked on disk)
def test_round4():
    with open(os.path.join(BASE, "results", "tour4_efe_corenfw_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    assert d["code_checks_pass"] and d["n_galaxies"] == 62 and d["n_with_bulge"] == 18
    m, c = d["models"], d["comparisons"]
    assert abs(m["mu2D_base"]["m2lnZ"] + 5322.97) < 1 and abs(m["DC14_base"]["m2lnZ"] + 5653.86) < 1   # round 3, k = 2 R_d
    assert all(v["n_hessian_pd"] == 62 and v["n_at_bound"] == 0 for v in m.values())
    pairs = {"DC14_vs_mu2D": ("DC14_bulge", "mu2D_full"), "coreNFW_vs_mu2D": ("coreNFW_bulge", "mu2D_full"),
             "NFW_vs_mu2D": ("NFW_bulge", "mu2D_full"), "McGaugh_vs_mu2D": ("McGaugh_full", "mu2D_full"),
             "coreNFW_vs_DC14": ("coreNFW_bulge", "DC14_bulge"), "base_DC14_vs_mu2D": ("DC14_base", "mu2D_base"),
             "bulge_DC14_vs_mu2D": ("DC14_bulge", "mu2D_bulge"), "a0_DC14_vs_mu2D": ("DC14_bulge", "mu2D_bulge_a0")}
    for k, (a, b) in pairs.items():
        assert abs(c[k]["delta"] - (m[a]["m2lnZ"] - m[b]["m2lnZ"])) < 0.05, k
    L, S = d["ladder"], d["ladder_steps"]
    assert abs(S["bulge"] + S["a0"] + S["efe"] - (L["after_efe"] - L["baseline_round3"])) < 0.01
    for k in ("mu2D_bulge_a0", "mu2D_full", "McGaugh_full"):
        assert m[k]["m2lnP_profile_min"] <= m[k]["m2lnP_after_3_passes"] + 1e-6
    best = d["best_mond_law"]
    assert best == min(("mu2D_full", "McGaugh_full"), key=lambda k: m[k]["m2lnZ"])
    v = d["verdicts"]
    dd, ci, ng = c["DC14_vs_mu2D"]["delta"], c["DC14_vs_mu2D"]["boot_95"], c["DC14_vs_mu2D"]["n_gal_prefer_b"]
    assert v["T1_delta_-380_-160_and_17_23_gal"] == (-380 <= dd <= -160 and 17 <= ng <= 23)
    assert v["T2_ci_below_0"] == (ci[1] < 0)
    assert v["T4_mcgaugh_mu2d_within_30"] == (abs(c["McGaugh_vs_mu2D"]["delta"]) < 30)
    assert v["T6_controls_ci_below_0"] == all(x["DC14_vs_mu2D"]["boot_95"][1] < 0 for x in d["controls"].values())
    n = d["nested_check"]
    assert v["T8_nested"] == (all(x["relative_difference"] < 0.02 for x in n["sums"].values()) and n["same_sign_coreNFW_vs_mu2D"] >= 9)
    assert not any(x["hit_maxcall"] for g in n["galaxies"].values() for x in g.values())
    assert [k for k, x in v.items() if x is False] == ["T3_steps"]
    five = sum(x["delta_after_efe"] for x in d["extreme_galaxies"].values())
    assert abs(five + 211.4) < 0.05 and abs(c["DC14_vs_mu2D"]["delta"] - five + 107.2) < 0.05
    assert d["update_mine"] == "no change (78 / 12)" and d["gemini"]["rule"] == "no change (an interval crosses 0)"
    with open(os.path.join(BASE, "results", "tour4_premier_passage_a0_non_converge.json"), encoding="utf-8") as f:
        first = json.load(f)                       # first run, a0 after the 3 alternating passes only (section 9)
    assert abs(first["ladder_steps"]["efe"] + 30.918) < 0.01 and abs(first["comparisons"]["McGaugh_vs_mu2D"]["delta"] + 23.119) < 0.01
    assert {k: x for k, x in first["verdicts"].items() if k != "T7_n_recovered"} == {k: x for k, x in v.items() if k != "T7_n_recovered"}


def test_note_quotes_round4():
    t = NOTES.text()
    for s in ("c259186", "−318,7", "[−592 ; −72]", "−307,6", "−22,2", "[−305 ; +194]", "+11,0", "−11,1", "+296,5",
              "−293,3", "−618,8", "+11,5", "+5,5", "−4,7", "0,89", "1,22", "1,71", "0,09 %", "0,14 %",
              "16 prédictions justes sur 25", "30,9", "−23,1", "−211,4", "−107,2"):
        assert s in t, s


# ----------------------------------------------------------------------- round 5 (scripts 23 and 24, 35 min and 2 h: checked on disk)
def test_round5():
    with open(os.path.join(BASE, "results", "tour5_sidm_cein_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour5_sidm_importance_v44.json"), encoding="utf-8") as f:
        s = json.load(f)
    assert all(d["round4_reproduced"].values()) and d["n_galaxies"] == 62 and d["best_mond_law"] == "McGaugh_full"
    assert d["subset_sizes"] == {"all": 62, "without_5_extreme": 57, "inc_below_85": 61, "inc_below_80": 57, "without_5_extreme_inc_below_80": 53}
    m, c = d["models"], d["comparisons"]["all"]
    assert abs(c["cEin_bulge_vs_mu2D"]["delta"] - (m["cEin_bulge"]["m2lnZ"] - m["mu2D_full"]["m2lnZ"])) < 0.05
    assert m["SIDM_bulge"]["n_hessian_pd"] == 50 and d["sidm"]["n_map_without_solution"] == 0
    assert d["sidm"]["fail_fraction"] > 0.05 and d["sidm"]["n_map_two_or_more_solutions"] == 31
    e = d["efe_prior_own_a0"]
    assert abs(e["mu2D_full_eown"]["a0"] / e["mu2D_full_eown"]["a0_physical_prior"] - 1) < 0.10
    n = d["nested_check_cein"]
    assert n["relative_difference"] < 0.02 and n["same_sign_vs_mu2D"] == 10
    # importance sampling: checked on NFW, then SIDM
    assert s["check_nfw"]["max_abs_difference"] < 1.0 and abs(s["check_nfw"]["sum_laplace"] - m["NFW_bulge"]["m2lnZ"]) < 0.5
    pg = s["per_galaxy"]
    assert len(pg) == 62
    assert abs(sum(v["SIDM"]["importance"] for v in pg.values()) - s["sidm"]["sum_importance"]) < 0.5
    sv = s["comparisons"]["all"]["SIDM_vs_mu2D"]
    assert abs(sv["delta"] - sum(v["SIDM"]["importance"] - v["mu2D_full"] for v in pg.values())) < 0.05
    assert sv["boot_95"][0] < 0 < sv["boot_95"][1] and s["verdicts_redone"] == {"V1_sidm_-300_+20": True, "V2_sidm_ci_contains_0": True}
    three = sum(pg[g]["SIDM"]["importance"] - pg[g]["mu2D_full"] for g in ("F571-8", "D631-7", "UGC00731"))
    assert abs(three + 167.1) < 0.1
    assert sum(v["SIDM"]["ess"] < 200 for v in pg.values()) == 13
    v = d["verdicts"]
    assert not v["V3_cein_-350_-50_ci_below_0"] and v["V4_dc14_without_5_ci_contains_0"] and v["V5_dc14_inc_below_85_ci_below_0"]
    assert v["V6_eown_a0_within_10pc_delta_within_10"] and not v["V7_sidm_all_maps_and_fail_below_5pc"] and v["V8_cein_nested"]
    # rules (section 10), with the SIDM evidence of script 24
    sb = s["comparisons"]["all"]["SIDM_vs_best_mond"]
    cb = d["comparisons"]["all"]["cEin_bulge_vs_best_mond"]
    d5 = d["comparisons"]["without_5_extreme"]["DC14_bulge_vs_best_mond"]
    inside = lambda x: x["boot_95"][0] <= 0 <= x["boot_95"][1]
    assert inside(sb) and inside(cb) and inside(d5)          # my rule: hybrid 12 -> 15
    assert inside(sv) and inside(d["comparisons"]["all"]["cEin_bulge_vs_mu2D"])   # Gemini's rule: hybrid 14 -> 16


def test_note_quotes_round5():
    t = NOTES.text()
    for s in ("8ded14b", "−186,1", "[−471 ; +64]", "−175,0", "−123,5", "[−396 ; +98]", "−5 529,1", "−5 154,0", "−107,2",
              "−151,7", "−167,1", "1,26", "1,91", "−320,4", "0,09 %", "13 %", "de 12 à 15 %", "22 prédictions justes sur 33"):
        assert s in t, s


# ----------------------------------------------------------------------- round 6 (scripts 25 and 26, 20 and 10 min: checked on disk)
def test_round6():
    with open(os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour6_controle_tau_v44.json"), encoding="utf-8") as f:
        c = json.load(f)
    assert d["subset_sizes"] == {"all": 62, "clean_53": 53, "without_5_extreme": 57, "inc_below_85": 61}
    assert not d["checks"]["any_hit_maxcall"] and not c["any_hit_maxcall"]
    pg = d["per_galaxy"]
    assert len(pg) == 62 and abs(sum(v["gNFW"] for v in pg.values()) - d["totals"]["gNFW"]) < 0.5
    assert abs(d["totals"]["mu2D"] + 5342.95) < 0.5 and abs(d["totals"]["SIDM_zero_weight"] + 5529.06) < 0.5
    A, C = d["comparisons"]["all"], d["comparisons"]["clean_53"]
    clean = [n for n, v in pg.items() if n not in ("F571-8", "NGC5985", "D631-7", "NGC5371", "UGC00731") and v["inclination"] < 80]
    assert len(clean) == 53 and abs(C["gNFW_vs_mu2D"]["delta"] - sum(pg[n]["gNFW"] - pg[n]["mu2D"] for n in clean)) < 0.05
    assert A["gNFW_vs_mu2D"]["boot_95"][1] < 0 and C["gNFW_vs_mu2D"]["boot_95"][1] < 0       # rule towards the particle
    assert A["DC14free_vs_DC14"]["delta"] < 0 and d["checks"]["DC14_nested_vs_laplace"]["relative_difference"] < 0.01
    v = d["verdicts"]
    assert [k for k, x in v.items() if x] == ["W5_dc14_nested_laplace_within_1pc", "W6_sidm_renormalisation_gain_20_100",
                                              "W7_sidm_renormalised_ci_contains_0"]
    assert d["update_mine"] == "particle 75 -> 77, hybrid 15 -> 13" and d["gemini"]["rule"] == "hybrid 16 -> 13"
    assert all(d["gemini"][k] for k in ("G1_gnfw_53_-160_+80", "G2_gnfw_vs_dc14_53_+20_+220", "G3_dc14free_53_-210_+20"))
    # tau control (added after the results): all 62 still below 0, the 53 clean ones not
    assert c["gNFW_vs_mu2D_all"]["boot_95"][1] < 0 and c["gNFW_vs_mu2D_clean_53"]["boot_95"][0] < 0 < c["gNFW_vs_mu2D_clean_53"]["boot_95"][1]


def test_note_quotes_round6():
    t = NOTES.text()
    for s in ("4e7dca5", "−282,7", "[−524 ; −85]", "−141,3", "[−240 ; −37]", "+41,6", "−35,1", "−389,4", "−197,2", "−5 697,2",
              "0,63 %", "34,3", "−220,4", "−267,1", "−47,6", "[−129 ; +37]", "de 75 à 77 %", "25 prédictions justes sur 40"):
        assert s in t, s


def test_round7():
    with open(os.path.join(BASE, "results", "tour7_yang_diversite_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour6_gnfw_dc14libre_v44.json"), encoding="utf-8") as f:
        r6 = json.load(f)
    with open(os.path.join(BASE, "results", "tour6_controle_tau_v44.json"), encoding="utf-8") as f:
        c6 = json.load(f)
    assert d["subset_sizes"] == {"all": 62, "clean_53": 53}
    assert not d["checks"]["any_hit_maxcall"] and d["checks"]["n_nested"] == 434
    assert d["checks"]["gNFW_rerun_reproduces_round6"]["max_abs_difference"] < 1.0
    pg = d["per_galaxy"]
    clean = [n for n, v in pg.items() if n not in ("F571-8", "NGC5985", "D631-7", "NGC5371", "UGC00731") and v["inclination"] < 80]
    A, C = d["comparisons"]["all"], d["comparisons"]["clean_53"]
    assert len(clean) == 53 and abs(C["SIDMY_muTau_vs_mu2D"]["delta"] - sum(pg[n]["SIDMY_muTau"] - pg[n]["mu2D"] for n in clean)) < 0.05
    assert abs(d["totals"]["mu2D"] + 5342.95) < 0.5
    # tau control: at the (sigma, tau) of mu_2D every halo keeps an interval below 0 on the 62, none on the 53
    for p in ("DC14_muTau_vs_mu2D", "DC14free_muTau_vs_mu2D", "gNFW_muTau_vs_mu2D", "SIDMY_muTau_vs_mu2D"):
        assert A[p]["boot_95"][1] < 0 and C[p]["boot_95"][0] < 0 < C[p]["boot_95"][1], p
    assert A["SIDMY_own_vs_mu2D"]["boot_95"][1] < 0 and C["SIDMY_own_vs_mu2D"]["boot_95"][1] < 0
    assert abs(d["checks"]["SIDMY_laplace_total"] - d["totals"]["SIDMY_own"]) / abs(d["totals"]["SIDMY_own"]) < 0.01
    D = d["diversity"]["all"]
    assert 0.20 < D["rho_gamma_SBdisk"]["value"] < 0.22 and D["mock0_rho_gamma_SBdisk"]["value"] > 0
    assert D["data_minus_mock0"]["boot_95"][0] < 0 < D["data_minus_mock0"]["boot_95"][1]
    v = d["verdicts"]
    assert [k for k, x in v.items() if x] == ["Y3_dc14_and_dc14free_62_muTau_ci_below_0", "Y5_sidmy_53_muTau_ci_contains_0",
                                              "Y7_mock_reproduces_correlation"]
    g = d["gemini"]
    assert [k for k, x in g.items() if k[0] == "G" and x] == ["G3_sidmy_62_own_-460_+10", "G4_sidmy_62_muTau_-390_+40",
                                                              "G5_sidmy_53_muTau_-130_+80"]
    assert d["update_mine"] == "hybrid 13 -> 16, particle 77 -> 74" and g["rule"] == "particles 79 -> 76, hybrid 13 -> 16"
    # added control (not pre-registered): on the mu_2D mocks, mu_2D wins; the swings quoted in the note
    m = d["mock_gnfw_vs_mu2D_added_control"]
    assert all(m[f"mock{r}"][s]["boot_95"][0] > 0 for r in (0, 1) for s in ("all", "clean_53"))
    data = {("all", 0): r6["comparisons"]["all"]["gNFW_vs_mu2D"]["delta"], ("clean_53", 0): r6["comparisons"]["clean_53"]["gNFW_vs_mu2D"]["delta"],
            ("all", 1): c6["gNFW_vs_mu2D_all"]["delta"], ("clean_53", 1): c6["gNFW_vs_mu2D_clean_53"]["delta"]}
    sw = [data[(s, t)] - m[f"mock{r}"][s]["delta"] for s in ("all", "clean_53") for t in (0, 1) for r in (0, 1)]
    assert round(-max(sw)) == 199 and round(-min(sw)) == 488


def test_note_quotes_round7():
    t = NOTES.text()
    for s in ("ecdeb19", "−311,9", "−68,7", "[−163 ; +25]", "−66,5", "−331,0", "−162,8", "[−277 ; −33]", "−296,1", "−59,3",
              "[−149 ; +33]", "−5 674,0", "+0,21 [−0,04 ; +0,46]", "+0,23", "+205,1", "+176,8", "+151,3", "de 199 à 488",
              "de 77 à 74 %", "28 prédictions justes sur 49"):
        assert s in t, s


def test_round8():
    with open(os.path.join(BASE, "results", "tour8_calibration_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    assert d["n_mocks"] == {"pure": 10, "syst": 10, "halo": 6} and d["nlive"] == 150
    c = d["checks"]
    assert not c["any_hit_maxcall"] and c["n_nested"] == 62 * 27
    assert abs(c["data_gNFW_reweighted_total"] - c["data_gNFW_direct_round6_total"]) < 2
    assert abs(c["syst0_tau_recovered_by_mu2D"] - 0.0416) < 0.001
    cal = d["calibration"]
    mu_true = [v for f in ("pure", "syst") for s in cal[f].values() for q in ("gNFW_own", "gNFW_mu") for v in s[q]["values"]]
    assert len(mu_true) == 80 and min(mu_true) > 120                      # gNFW always loses when mu_2D is true
    for s in ("all", "clean_53"):
        for q in ("gNFW_own", "gNFW_mu"):
            st = cal["syst"][s][q]
            assert st["n_mocks_below_obs"] == 0 and st["obs"] < st["p5"]
    assert cal["halo"]["clean_53"]["gNFW_mu"]["ci95"][0] < d["observed"]["clean_53"]["gNFW_mu"] < cal["halo"]["clean_53"]["gNFW_mu"]["ci95"][1]
    t = d["tau_mean_per_family"]
    assert t["pure"]["gNFW"] > t["pure"]["mu2D"] and t["halo"]["gNFW"] < t["halo"]["mu2D"]
    assert d["sigma_over_m_grid"]["best_cm2_g"] == 10.0 and abs(d["k_audit"]["all"]["delta_k_below_1"] + 27.24) < 0.05
    v = d["verdicts"]
    assert [k for k, x in v.items() if not x] == ["Z1_pure_mean_62_+170_+230"]
    g = d["gemini"]
    assert [k for k, x in g.items() if k[0] == "G" and x] == ["GC_pure_mean_53_+135_+195"] and g["rule"] == "no change (76 / 16)"
    assert d["update_mine"] == "particle 74 -> 78, hybrid 16 -> 12"


def test_note_quotes_round8():
    t = NOTES.text()
    for s in ("3f1177a", "−286,1", "+231,6 ± 29,5", "+209,2 ± 23,4", "+171,6 ± 23,4", "−229,1 ± 22,4", "−63,6 ± 15,8",
              "−5 610,7", "τ_base = 0,0420", "−27,2", "−5 669,7", "de 74 à 78 %", "35 prédictions justes sur 57"):
        assert s in t, s


def test_round9():
    with open(os.path.join(BASE, "results", "tour9_systematiques_dc14_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour9_filtre_xi_v44.json"), encoding="utf-8") as f:
        b = json.load(f)
    assert d["n_mocks"] == {"strong": 10, "dc14": 6} and d["checks"]["n_nested"] == 62 * 16 and not d["checks"]["any_hit_maxcall"]
    assert d["checks"]["tune"]["tau_base"] < 0.002 and d["checks"]["strong0_tau_recovered_by_mu2D"] > 0.1   # tuning impossible
    z = d["z_sys_gNFW"]
    assert z["all_own"] < -10 and -2 < z["clean_53_mu"] < -1.8
    st = d["calibration"]["strong"]
    assert abs(st["all"]["gNFW_own"]["mean"] - 4.7) < 0.1 and abs(st["clean_53"]["gNFW_mu"]["mean"] + 13.4) < 0.1
    t = d["tau_mean_per_family"]
    assert t["strong"]["mu2D"] > 2.5 * d["tau_data"]["mu2D"] and t["strong"]["gNFW"] < t["strong"]["mu2D"]
    assert [k for k, x in d["verdicts"].items() if x] == ["Q1_dc14_mean_62_-330_-150", "Q4_z_62_own_at_most_-3"]
    assert d["update_mine"] == "hybrid 12 -> 15, particle 78 -> 75" and d["gemini"]["rule"] == "particles 76 -> 79, hybrid 16 -> 13"
    assert sum(v for k, v in d["gemini"].items() if k != "rule") == 3
    assert abs(b["local_check_no_filter_Q2"] / 3.642e-26 - 1) < 1e-3 and abs(b["alpha_check_reference_law"] - 1) < 1e-3
    op = b["operator_filter_v38_3"]["g_1.917e-10_xi_8.3"]
    assert abs(op["AQUAL_grid"] / 1.314e-27 - 1) < 0.01 and abs(op["QUMOND_grid"] / op["QUMOND_kernels"] - 1) < 0.01
    assert all(b["verdicts"].values()) and all(b["gemini"].values()) and b["rule_gemini"]["window_survives_F1"]
    best = b["rule_gemini"]["best_alpha_F1_compatible"]
    assert abs(best["p2"]["xi0_kau"] - 11.84) < 0.01 and abs(best["p4"]["xi0_kau"] - 8.14) < 0.01


def test_note_quotes_round9():
    t = NOTES.text()
    for s in ("05b978b", "+4,7 ± 23,4", "−13,4 ± 18,0", "−12,4", "−1,9", "−195,1 ± 38,7", "0,115", "2,03 × 10⁻²⁷", "3,642 × 10⁻²⁶",
              "11,8 kau", "8,1 kau", "de 12 à 15 %", "39 prédictions justes sur 65"):
        assert s in t, s


def test_round10():
    with open(os.path.join(BASE, "results", "tour10_recalibre_coupe_v44.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(BASE, "results", "tour10_filtre_amas_v44.json"), encoding="utf-8") as f:
        b = json.load(f)
    c = d["checks"]
    assert c["n_nested"] == 62 * 16 and not c["any_hit_maxcall"] and c["lambda_1_against_round9_max_rel_diff"] == 0
    for fam, n in (("cal", 10), ("max", 6)):
        o = d["families"][fam]
        assert o["admissible"] and 0.034 <= o["tau_mu2D"]["mean"] <= 0.050 and len(o["r_tau"]["values"]) == n
        assert all(v["z_sys"] <= -3 and min(v["values"]) >= 19.5 for v in o["delta"].values())   # gNFW always loses on the mocks
        assert o["r_tau_obs_below_p5"] and d["r_tau_obs"] < o["r_tau"]["min"]
    cut = d["radial_cut_53"]
    z = {k: (cut["map"][k]["delta"] - cut["map_on_cal_mocks"][k]["mean"]) / cut["map_on_cal_mocks"][k]["sd"] for k in ("inner", "outer")}
    assert abs(z["inner"]) < 1 and -7.5 < z["outer"] < -6.5
    assert cut["evidence"]["outer"]["boot_95"][0] < 0 < cut["evidence"]["outer"]["delta"]
    assert all(d["verdicts"].values()) and all(b["verdicts"].values()) and len(d["verdicts"]) + len(b["verdicts"]) == 10
    assert sum(d["gemini"].values()) + sum(b["gemini"].values()) == 8 and len(d["gemini"]) + len(b["gemini"]) == 11
    r = d["rule_conditions"]
    assert r["gemini_up"] and r["mine_up"] and not r["mine_down"] and not r["gemini_down_mock"]
    assert b["rule_conditions"]["gemini_window_xi"] == [] and b["rule_conditions"]["my_window_xi"][0] == 9.0
    k = b["checks"]
    assert abs(k["newton_virial"] - 1) < 1e-6 and abs(k["deep_mond_isolated"] - 1) < 0.01 and k["point_mass_limit_max_rel_diff"] < 0.005
    assert abs(k["external_field_dominated"] - 1) < 1e-4 and abs(k["algebraic_isolated_ngc2419"] - 1) < 1e-4
    x = b["xi_min_kau"]
    assert abs(x["1.917e-10"]["QUMOND"] - 6.01) < 0.01 and abs(x["2.32e-10"]["QUMOND"] - 5.74) < 0.01
    assert all(abs(v["Q2_kernels_at_min"] / b["Q2_2sigma_bound"] - 1) < 0.005 for v in x.values())
    p = b["clusters"]["Pal14"]
    assert p["reference"]["xi_9.5_kau"]["pull"] > 5 and abs(p["reference"]["xi_40_pc"]["pull"]) < 2
    assert b["clusters"]["NGC2419"]["reference"]["xi_9.5_kau"]["pull"] > 3


def test_note_quotes_round10():
    t = NOTES.text()
    for s in ("7429f6c", "+166,2 ± 19,3", "+134,2 ± 17,5", "+74,3 ± 35,5", "0,995 ± 0,065", "−144,8", "+79,2 ± 18,9", "+12,7",
              "6,01 kau", "5,74 kau", "0,176", "15,8 kau", "1,03 (+5,4σ)", "5,76 (+3,4σ)", "de 75 à 79 %", "49 prédictions justes sur 75"):
        assert s in t, s


def _round11(name):
    with open(os.path.join(BASE, "results", f"tour11_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round11_validation():
    v, k = _round11("validation_c2"), _round11("vraisemblances")
    assert v["test1_c2_zero"]["pass"] and v["test3_growth"]["pass"] and v["test4_two_gauges"]["pass"]
    z = v["test2_zeta"]
    assert not z["literal_pass"] and z["k2_scaling_pass"]                                       # reported as such in section 23
    r = z["runs"]["c2_0.05_k1e-05"]
    assert 0.5 < r["drift_z0"] / (0.05 * r["k_over_aH_today"] ** 2) < 2                         # physical drift, c2 (k/aH)^2
    assert abs(v["test3_growth"]["p_exact"] - (-0.5 + 6.7 ** 0.5) / 2) < 1e-9                   # 1.04422, not 1.04400
    for n in ("camspec", "act", "low_tt", "plik_lite"):
        assert abs(k[n]["lnL"] - k[n]["reference"]) < 1e-6
    assert k["spt_against_candl_max_relative"] < 1e-10 and abs(k["lensing_pr4"]["chi2"] - 8.705) < 0.05
    assert abs(k["low_ee_sroll2"]["lnL"] - k["low_ee_sroll2"]["reference"]) < 0.02
    with open(os.path.join(BASE, "patches", "class_v3.4.5_c2_khronon.patch"), encoding="utf-8") as f:
        p = f.read()
    assert "khr_F = 1.-4.5*pba->c2_khronon*khr_g" in p and "rho_tot/(1.+1.5*pba->c2_khronon)" in p


def test_round11_constraints():
    d, r = _round11("contraintes_c2"), _round11("robustesse_c2")
    c = {k: v["c2"] for k, v in d["combos"].items()}
    planned = [k for k, v in d["combos"].items() if v["planned"]]
    assert planned == ["P", "P-L", "P-B", "S", "S-L", "A-L"]
    # 2e-3 lies inside every 95 % interval; the bound on P is above the V43 corridor
    assert all(c[k]["q2.5"] < 2e-3 < c[k]["q97.5"] for k in planned)
    assert 4.5e-3 < c["P"]["upper95_c2_positive"] < 6.8e-3 and c["P"]["upper95_c2_positive"] > 2.9e-3
    # rule of section 22: a "3 sigma" needs mean/sigma >= 3 and delta chi2 >= 9
    three = {k: c[k]["mean_over_sigma"] >= 3 and c[k]["delta_chi2_best"] >= 9 for k in planned}
    assert not any(three.values()) and 2 <= c["P"]["mean_over_sigma"] < 3 <= c["S"]["mean_over_sigma"]
    assert all(v["delta_chi2"] < 9 for v in r["A_exact_delta_chi2"]["S"].values())
    assert c["P-B"]["mean_over_sigma"] < 2                                                     # the preference comes from DESI
    for x in d["exact_reweighting"].values():
        assert x["delta_lnL_std"] < 0.03 and abs(x["c2_shift_first_order"]) < 1e-5
    with open(YAML_ROUND11, encoding="utf-8") as f:
        y = yaml.safe_load(f)["round11"]
    w = -2 / 3 * y["wen2026"]["cmb_bao_cs2_1000"][0]
    assert abs(c["S-L"]["mean"] - w) < 1e-3
    h, e = y["lcdm_controls"]["pr4_camspec_tttee_lowl"]["h"]
    assert abs(d["combos"]["PR4 seul"]["lcdm"]["h"][0] - h) < 0.5 * e
    p = d["combos"]["P"]
    assert 0.003 < p["free_c2"]["S8"][0] - p["lcdm"]["S8"][0] < 0.025
    q = d["responses"]
    assert 5.5 < q["dlnsigma8_dc2_fixed_h"] < 9.5 and abs(q["dlnsigma8_dc2_fixed_h"] / 7.3 - 1) < 0.2
    assert abs(q["dlnCphiphi_dc2_fixed_h_L100_400"]["mean"] / 14.6 - 1) < 0.2 and abs(d["Yp"]["c2_shift_in_sigma"]) < 0.15
    assert abs(r["B_supernovae"]["DES-Dovekie seul"]["Omega_m"] - 0.330) < 0.005


def test_note_quotes_round11():
    t = NOTES.text()
    t = t[t.index("## 23. Tour 11"):t.index("## 24. Tour 12")]
    fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")
    d = _round11("contraintes_c2")["combos"]
    for k in ("P", "P-L", "P-B", "S", "S-L", "A-L"):
        c = d[k]["c2"]
        for s in (f"{fr(1e3 * c['mean'], 2)} ± {fr(1e3 * c['sigma'], 2)}", fr(c["delta_chi2_best"], 1), fr(1e3 * c["upper95_c2_positive"], 1)):
            assert s in t, (k, s)
    for s in ("f4f3c61", "67,32 ± 0,48", "67,45 ± 0,34", "de 0,809 à 0,822", "321 calculs exacts", "61 prédictions justes sur 87", "28 sur 44"):
        assert s in t, s


def _round12(name):
    with open(os.path.join(BASE, "results", f"tour12_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round12_controls():
    d, g, r = _round12("duel"), _round12("croissance")["chains"], _round12("robustesse")
    for e in d["A_emulators"].values():
        assert all(v["median_chi2_of_error"] < 1e-3 for v in e.values() if isinstance(v, dict))
    with open(YAML_ROUND11, encoding="utf-8") as f:
        y = yaml.safe_load(f)["round12"]["published_controls"]
    c = d["C_chains"]["P"]["libre"]
    assert abs(c["LCDM"]["mnu_95"] - y["mnu_lcdm_95"]) < 0.01
    for k in ("w0", "wa", "Omega_m"):
        m, s = y["w0wa_desi_cmb"][k]
        assert abs(c["w0wa"][k][0] - m) < 0.25 * s
    # growth likelihood: followed without Lyman-alpha, above the threshold of 2 with it; both versions are therefore published
    assert g["ShapeFit seul (w0wa)"]["residual_std"] < 1.3
    a = [g[k] for k in ("tout DESI (LCDM)", "tout DESI (w0wa)")]
    assert max(x["residual_std_without_lya"] for x in a) < 2 < min(x["residual_std_with_lya"] for x in a)
    # exact recomputation of the decisive fits (the m_nu = 0 edge of LCDM moves by 0.3)
    for x in d["D_exact"].values():
        for v in x.values():
            for m, z in v.items():
                if isinstance(z, dict) and "exact" in z:
                    assert abs(z["exact"] - z["emulator"]) < (0.4 if m == "LCDM" else 0.15)
    f = r["A_fsigma8"]
    i = [f["z"].index(z) for z in (0.3, 0.4, 0.5, 0.8, 1.0, 1.5)]
    for j in i:
        assert f["ratio_minus_1"]["class"][j] > 0.03 and abs(f["ratio_minus_1"]["class"][j] - f["ratio_minus_1"]["ode"][j]) < 0.005


def test_round12_verdicts_and_rules():
    d = _round12("duel")
    B, C, X = d["B_best_fits"], d["C_chains"], d["D_exact"]
    p = C["P"]["libre"]["c2"]
    assert 1.5 < p["c2"]["mean_over_sigma"] < 2.5 and 1.5 < B["P"]["libre"]["c2"]["gain_over_lcdm"] < 5.5                # N2, N3
    assert 2.4 < p["oscillations"]["mean_over_sigma"] < 3.2 and p["mnu_95_c2_positive"] > 0.16                             # N4, N5 (false)
    g, s = X["P"]["fixe"]["exact_gain_over_lcdm"], X["S"]["fixe"]["exact_gain_over_lcdm"]
    assert g["c2"] > max(g["AL_a"], g["AL_b"]) + 2 and abs(s["c2"] - s["AL_a"]) < 0.05 and s["c2"] < s["AL_a"]             # N7, N8 (false)
    assert all(C["P"]["fixe"][k]["c2"]["mean_over_sigma"] < 2.5 for k in ("c2+AL_a", "c2+AL_b"))                           # N9
    duel = {k: X[k]["libre"]["exact_delta_c2_minus_w0wa"] for k in ("P", "P+G", "P+Gs", "P+G+W")}
    assert 1.5 < duel["P+G"] < 1.6 and 0.6 < duel["P+Gs"] < 1.5 and abs(duel["P+G+W"]) < 1                                 # N10 (false with SDSS), N11
    assert max(abs(duel["P"] - duel[k]) for k in ("P+G", "P+Gs")) < 1.5                                                    # N12
    assert 0.003 < d["F_alpha"]["f1_for_half_sigma"] < 0.02                                                                # N15
    # rules: mine moves 3 points inside dark energy, Gemini's stays neutral
    assert max(duel["P+G"], duel["P+Gs"]) <= 2 and g["c2"] > max(g["AL_a"], g["AL_b"]) + 0.5
    assert C["P+G"]["libre"]["c2"]["c2"]["mean_over_sigma"] < 2.5 and B["P+G"]["libre"]["c2"]["gain_over_lcdm"] < 6.25
    assert B["P+G+SN"]["libre"]["delta_c2_minus_w0wa"] > 6
    e = d["E_claims"]["P"]
    assert 0.84 < e["S8"]["w0wa"] < 0.86 and min(e["delta_mu_anchored_at_0.05"]) > 0.045 and max(e["delta_mu_anchored_at_0.05"]) < 0.125


def test_note_quotes_round12():
    t = NOTES.text()
    t = t[t.index("## 25. Tour 12"):]
    fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")
    C = _round12("duel")["C_chains"]
    for c in (C["P"]["fixe"]["c2"]["c2"], C["P"]["libre"]["c2"]["c2"], C["P"]["libre"]["c2"]["oscillations"], C["S"]["libre"]["c2"]["c2"],
              C["S"]["libre"]["c2"]["oscillations"]):
        assert f"{fr(1e3 * c['mean'], 2)} ± {fr(1e3 * c['sigma'], 2)} | {fr(c['mean_over_sigma'], 2)}" in t
        assert f"{fr(1e3 * c['upper95_c2_positive'], 1)} |" in t
    for s in ("e70fe5a", "0,175 eV avec c₂ ≥ 0 libre", "| +1,5** |".replace("| +", "**+"), "+7,1", "71 prédictions justes sur 102", "35 sur 51"):
        assert s in t, s


@pytest.fixture(scope="module")
def kids():
    return json.loads(json.dumps(_module("kids_v44", "42_tour13_kids_v44.py").main()))


def _round13(name):
    with open(os.path.join(BASE, "results", f"tour13_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round13_kids_json_is_current(kids):
    assert_close(_round13("kids"), kids, "tour13_kids_v44.json")


def test_round13_kids_controls(kids):
    m = _module("kids_v44b", "42_tour13_kids_v44.py")
    assert abs(m.fade(800.0, 1.0) - 0.82**2) < 1e-12 and m.fade(200.0, 1.0) == 1  # definition of D1 (factor on V^2)
    r = 300.0                                                                   # the closed law is solved: mu(x) x = g_N / a0
    x = m.v2_mu2d(np.array([r]), 5e10)[0] / r / m.A0
    assert abs(x * (1 - (1 + np.sqrt(2 * x)) * np.exp(-np.sqrt(2 * x))) - m.G * 5e10 / r**2 / m.A0) < 1e-9
    R = np.geomspace(30, 60000, 160)                                            # deprojecting DS_2h gives back the 3D mass
    v = 4 * m.G * R * (m.deprojection(R) @ (m.dsigma_2halo(R) * 1e6))
    assert abs(np.interp(800, R, v) / m.v2_2halo(800.0)[0] - 1) < 0.01
    lo, hi = kids["two_halo_dsigma_b1"]["Msun_pc2"]
    assert abs(lo - 0.12) < 0.02 and abs(hi - 0.22) < 0.02                      # Gemini's values


def test_round13_verdicts_and_rules(kids):
    s = {k: kids["samples"][k]["R<800"] for k in ("LTG", "All", "ETG")}
    T = lambda k, a, b: -s[k][a][b]["D1"]["tension_sigma"]  # noqa: E731
    mine, his = T("LTG", "amplitude_libre", "b_par_tranche_0_1.5"), T("LTG", "decalage_commun_0.10", "b_commun_0_1.5")
    assert 1.5 < mine < 1.6 and 1.0 < his < 1.1                                 # neutral for both rules
    assert all(x["chi2_D1_minus_flat"] > 1 for a in s["LTG"].values() for x in a.values())
    assert s["LTG"]["amplitude_libre"]["b_par_tranche_0_1.5"]["sigma_s"] > 1 / 3  # the test could not reach 3 sigma
    assert T("All", "amplitude_libre", "b_par_tranche_0_1.5") > 4 and T("ETG", "amplitude_libre", "b_par_tranche_0_1.5") > 4
    assert kids["samples"]["All"]["halos_R<800"]["LCDM"]["b_par_tranche_0_1.5"]["p_value"] < 0.0027  # symmetric rule: triggered
    p = kids["samples"]["All"]["apres_coup_R<800"]
    assert p["R>50"]["b_par_tranche_0_1.5"]["flat"]["p_value"] > 0.1 > 0.0027 > p["R>0"]["b_par_tranche_0_1.5"]["flat"]["p_value"]
    c = p["LCDM_concentration"]
    assert c["50-800"]["LCDM_minus_flat"]["1.0"] > 35 and c["50-800"]["LCDM_minus_flat"]["0.5"] < 5 and c["0-800"]["LCDM_minus_flat"]["0.7"] < 0
    b = {x["m200"]: x for x in kids["bulle_D3_spirale_6.5e10"]}
    assert 220 < b[1.5e12]["edge_kpc"] < 230 and abs(b[2.0e12]["decline"] + 0.18) < 0.01


def test_round13_tau():
    d, o = _round13("tau"), _round12("duel")["B_best_fits"]["P"]["libre"]
    B, C, X = d["B_best_fits"], d["C_chains"], d["D_exact"]
    for m in ("c2", "w0wa"):
        assert abs(B["P"]["libre"][m]["gain_over_lcdm"] - o[m]["gain_over_lcdm"]) < 0.1                         # O11
    with open(YAML_ROUND11, encoding="utf-8") as f:
        t, e = yaml.safe_load(f)["round13"]["published_tau_no_lowE"]["desi_dr2_lya"]
    assert abs(C["P'J"]["fixe"]["LCDM"]["tau"][0] - t) < 0.3 * e
    p = C["P'"]["libre"]
    assert p["LCDM"]["tau"][0] < 0.082 and 0.045 < p["c2"]["tau_c2_positive"][0] < 0.078                        # O1 (false), O2
    assert 2.1 < p["c2"]["c2_positive"]["mean_over_sigma"] < 2.2                                                # O3 (false)
    g = X["P' libre"]["exact_gain_over_lcdm"]
    assert 1.5 < g["c2"] < 3 and 2.5 < g["w0wa"] < 5.5 and g["AL_a"] < 1.5                                      # O4 (false), O5, O6 ; both rules neutral
    assert -5 < p["c2"]["slope_dtau_dc2"] < -2 and C["P'"]["fixe"]["c2"]["slope_dtau_dc2"] < -6                 # O7 (false)
    assert 9 < X["P'+SN libre"]["exact_gain_over_lcdm"]["w0wa"] < 10 and 0.10 < p["LCDM"]["mnu_95"] < 0.18      # O8, O10
    assert abs(p["c2"]["c2_positive"]["mean_over_sigma"] - p["c2"]["floor_0.04"]["mean_over_sigma"]) < 0.1      # O9
    assert 1.4 < d["E_synthetic_c2_zero"]["c2_positive"]["mean_over_sigma"] < 1.55                              # O12
    assert B["S'"]["libre"]["c2"]["gain_over_lcdm"] < 1
    for x in X.values():
        for z in x.values():
            assert "exact" not in z or abs(z["exact"] - z["emulator"]) < 0.25


def test_note_quotes_round13(kids):
    t = NOTES.text()
    t = t[t.index("## 27. Tour 13"):]
    fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")  # noqa: E731
    s = kids["samples"]["LTG"]["R<800"]
    for b in ("b=0", "b=1", "b_commun_0_1.5", "b_par_tranche_0_1.5", "b_Mistele"):
        x, y = (fr(-s[a][b]["D1"]["tension_sigma"], 1) + "σ" for a in ("amplitude_libre", "decalage_commun_0.10"))
        assert f"| {x} | {y} |" in t.replace("**", ""), (b, x, y)
    C = _round13("tau")["C_chains"]
    for a, nu in (("P", "libre"), ("P'", "libre"), ("P'", "fixe"), ("S'", "libre")):
        c = C[a][nu]["c2"]["c2_positive"]
        assert f"{fr(1e3 * c['mean'], 2)} ± {fr(1e3 * c['sigma'], 2)}" in t and fr(c["mean_over_sigma"], 2) in t
    for q in ("a453acd", "79 prédictions justes sur 114", "41 sur 58", "**76 %**", "**13 %**"):
        assert q in t, q


def _round14(name):
    with open(os.path.join(BASE, "results", f"tour14_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round14_dwarfs_json_is_current():
    """Recomputes the nominal dispersions and the no-field case; the full script takes 30 s and is compared through them."""
    m = _module("naines_v44", "44_tour14_naines_v44.py")
    d = _round14("naines")
    W = m.dwarfs()
    for k, w in W.items():
        x = d["scores"]["mu2D_0.77"]["dwarfs"][k]["sigma_nominal"]
        assert abs(m.sigma(2 * w["L"], w["a"], m.g_ext(175, w["d"])) / x - 1) < 1e-3
        n = m.sigma(2 * w["L"], w["a"], 1e-15, newton=True) * 1e3                                 # Newtonian virial limit
        assert abs(n / np.sqrt(np.pi * 2 * w["L"] * m.F.GMSUN / (32 * w["a"])) - 1) < 1e-3
    y = 0.03                                                                                      # McGaugh external field solved
    g = y * float(m.nu_mcgaugh(y)) * 1.2e-10
    assert abs(m.external(m.nu_mcgaugh)(g, 1.2e-10)[0] / y - 1) < 1e-9
    assert m.AU.nu2d is m.NU2D                                                                    # the law is restored after each call


def test_round14_verdicts_and_rules():
    d = _round14("naines")
    s = d["scores"]["mu2D_0.77"]
    T = {k: v["tension"] for k, v in s["dwarfs"].items()}
    assert T["fornax_1"] < 1.5 and 1.2 < T["sculptor_1"] < 2.6 and 3 < T["sextans_1"] < 5 and 1.8 < T["crater_2"] < 3.8  # R1, R2, R5, R6
    assert min(T["draco_1"], T["ursa_minor_1"]) > 5.6 and s["five"]["chi2"] > 78 and s["six"]["chi2"] < 90                # R3, R4, R7 (false for both)
    assert s["five"]["V_MW"] <= 162 and d["scores"]["McGaugh_1.20"]["five"]["chi2"] > 26                                  # R8, R9
    assert -0.08 < d["filter"]["draco_1"]["change_40_pc"] < -0.01 and abs(d["filter"]["draco_1"]["change_9.5_kau"]) < 1e-4  # R10
    assert d["rules"] == {"refuted": True, "survives": False, "mcgaugh_refuted": True, "phi0_halos_outside_1e8_1e11": 0}  # R11
    assert d["scores"]["mu2D_0.77_sigma_V30.4"]["five"]["chi2"] > 26 and d["no_external_field"]["mu2D_0.77"]["chi2_five"] > 26
    k = _round14("kids")
    a, b = (k["results"]["All"]["50-800"][x] for x in ("single", "mass_mixing"))
    assert 6 < a["prior_0.11"]["delta_chi2"] < 19 and 3.5 < a["prior_0.15"]["delta_chi2"] < 15 and 1.5 < b["prior_0.15"]["delta_chi2"] < 10
    assert abs(a["prior_0.15"]["c_ratio"] - b["prior_0.15"]["c_ratio"]) < 0.02
    old = _round13("kids")["samples"]["All"]["apres_coup_R<800"]["LCDM_concentration"]["50-800"]["LCDM_minus_flat"]["1.0"]
    assert abs(a["standard_concentration"] - old) < 0.05                                                                  # same control as in round 13
    assert k["rules"]["mine_repair_below_10"] and not k["rules"]["gemini_tension"]


def test_round14_kids_one_bin():
    m = _module("kids45", "45_tour14_kids_concentration_v44.py")
    r = np.array([60.0, 300.0])
    assert np.allclose(m.mass(r, 12.0, 0.0, 0, 0), m.K.m_nfw(r, 12.0))
    assert abs(m.mass(np.array([5000.0]), 12.0, 0.0, 0.2, 0)[0] / m.K.m_nfw(5000.0, 12.0) - 1) < 0.15   # mean of a 0.2 dex lognormal: +11 %


def test_note_quotes_round14():
    t = NOTES.text()
    t = t[t.index("## 29. Tour 14"):]
    fr = lambda x, n: f"{x:.{n}f}".replace(".", ",")  # noqa: E731
    d, k = _round14("naines"), _round14("kids")["results"]
    for q, v in d["scores"]["mu2D_0.77"]["dwarfs"].items():
        g = d["scores"]["McGaugh_1.20"]["dwarfs"][q]["tension"]
        assert f"| {fr(v['sigma_nominal'], 1)} | {fr(v['tension'], 1)}σ | {fr(g, 1)}σ |" in t.replace("**", ""), q
    for q in ("five", "six"):
        assert f"{fr(d['scores']['mu2D_0.77'][q]['chi2'], 1)}" in t and f"{fr(d['scores']['McGaugh_1.20'][q]['chi2'], 1)}" in t
    for s in ("All", "LTG"):
        for m in ("single", "mass_mixing"):
            x = k[s]["50-800"][m]
            row = f"| {fr(x['standard_concentration'], 1)} | {fr(x['prior_0.15']['delta_chi2'], 1)} (c × {fr(x['prior_0.15']['c_ratio'], 2)}) | {fr(x['prior_0.11']['delta_chi2'], 1)} (c × {fr(x['prior_0.11']['c_ratio'], 2)}) |"
            assert row in t.replace("**", ""), row
    for q in ("08a9d9d", "87 prédictions justes sur 125", "49 sur 69"):
        assert q in t, q


def _round15(name):
    with open(os.path.join(BASE, "results", f"tour15_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round15_calibration_json_is_current():
    """Accuracy at the frozen thresholds is recomputed (the threshold search itself is not redone)."""
    m = _module("regles46", "46_tour15_regles_v44.py")
    d = _round15("calage")
    objs = m.calibration()
    assert d["counts"] == {"sparc": 175, "dsph": 5, "tdg": 6, "elliptical": 22, "cluster": 12, "globular": 155}
    for r in m.RULES:
        a = m.accuracy(m.apply(r, d["rules"][r]["thresholds"], objs), objs)
        assert a == pytest.approx(d["rules"][r]["calibrated"])
    assert [d["rules"][r]["passes_calibration"] for r in ("R1", "R2", "R3", "R4")] == [True, False, False, False]
    t = [o for o in objs if o["class"] == "tdg"]
    assert max(o["ratio"] for o in t) < 0.5 and sum(o["ratio_newtonian_published"] >= 0.5 for o in t) == 5
    assert all(-0.05 < o["mbar"] / o["mbar_published"] - 1 < 0.26 for o in t)   # helium counted here, molecular gas left out


def test_round15_andromeda_json_is_current():
    import sys
    m = _module("andromede47", "47_tour15_andromede_v44.py")
    sys.modules["andromede47"] = m
    d = _round15("andromede")
    W, n = m.satellites()
    assert (n, len(W)) == (43, 34) == (d["rows"], d["n"])
    for k, w in W.items():
        s = d["satellites"][k]
        if s["name"] in ("Andromeda V", "Cassiopeia III"):
            assert m.N.sigma(2 * w["L"], w["a"], s["g_ext"]) == pytest.approx(s["sigma_phi1"], rel=2e-3)
            assert m.phase0(w, "published")["sigma_nominal"] == pytest.approx(s["sigma_phi0"], rel=1e-3)


def test_round15_verdicts_and_rules():
    d, x = _round15("andromede"), _round15("controles")
    a = d["all_phi1"]["mu2D_0.77"]
    assert 3.8 < a["all"]["per_n"] < 9.0 and 1.2 < a["bright"]["per_n"] < 4.2 and 3.5 < a["faint"]["per_n"] < 10.5   # S1 false, Gemini right
    assert a["faint"]["per_n"] > a["bright"]["per_n"]                                                                   # S2
    r = d["rules"]
    assert [r[q]["n1"] for q in ("R1", "R2", "R3", "R4")] == [0, 3, 4, 4] and r["R2"]["chi2_n1"] > 3.0                   # S3, S6, S7 (false)
    assert not any(v["useful"] or v["start_thresholds"]["useful"] or v.get("newtonian_ratio", {}).get("useful") for v in r.values())   # S10
    e = d["evidence"]["all_phi1_minus_all_phi0"]["mu2D_0.77"]
    assert min(e.values()) >= 10 and d["below_phi0_3sigma"]["published"] < 34 / 4                                       # S8, S9 false; update rule
    assert all(20 < a[q]["V_M31"] < 340 for q in ("all", "bright", "faint"))                                            # not on the edge of the grid
    w = x["calibration_without_globulars"]
    assert w["R1"]["raw"] > 0.98 and 0.68 < w["R2"]["raw"] < 0.86
    assert x["mocks"]["phi1_true"]["max"] < x["mocks"]["data"] < x["mocks"]["phi0_true"]["min"]


def test_note_quotes_round15():
    t = NOTES.text()
    t = t[t.index("## 31. Tour 15"):].replace("**", "")
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    c, d, x = (_round15(n) for n in ("calage", "andromede", "controles"))
    for r, v in c["rules"].items():
        assert f"| {fr(100 * v['calibrated']['raw'])} % | {fr(100 * v['calibrated']['balanced'])} % | {v['calibrated']['tdg_errors']} | {d['rules'][r]['n1']} |" in t, r
    for o in c["tidal_dwarfs"]:
        assert f"| {fr(o['ratio'], 3)} | {fr(o['ratio_newtonian_published'], 2)} |" in t, o["name"]
    for k in ("all", "bright", "faint"):
        assert f"| {fr(d['all_phi1']['mu2D_0.77'][k]['per_n'], 2)} | {fr(d['all_phi1']['McGaugh_1.20'][k]['per_n'], 2)} |" in t
    m = x["mocks"]
    for q in (f"{fr(m['phi1_true']['mean'], 0)} ± {fr(m['phi1_true']['std'], 0)}", f"+{fr(m['phi0_true']['mean'], 0)} ± {fr(m['phi0_true']['std'], 0)}", "6f52fbc", "89d31fd", "106b5a4",
              "93 prédictions justes sur 135", "55 sur 77"):
        assert q in t, q


def _round16(name):
    with open(os.path.join(BASE, "results", f"tour16_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def _mod16(name, file):
    import sys
    m = _module(name, file)
    sys.modules[name] = m
    return m


def test_round16_blind_file_and_power():
    m = _mod16("puissance49", "49_tour16_puissance_v44.py")
    W, d = m.dwarfs(m.I16["blind_file"]), _round16("puissance")
    assert not any("s" in w for w in W.values()) and list(W) == list(d["dwarfs"])
    F = m.dwarfs(m.I16["file"])
    for k, w in W.items():
        assert w["phase"] == d["dwarfs"][k]["phase_R1"] == int(w["gas"]) and all(F[k][x] == w[x] for x in ("L", "a", "e", "g", "mhi"))
    c = m.checks(W)
    assert max(abs(v) for v in c.values()) < 1e-5
    p = d["power"]["published"]["main"]
    assert d["go"] and min(p["r1"], p["gas"], p["no_gas"]) > 0.98 and max(p["false_positive_phi0_true"], p["false_positive_phi1_true"]) <= 0.01     # T1, T4 true; T2, T3 false
    s = float(np.median([m.sigma1([(2 * W["Cetus"]["L"], W["Cetus"]["a"])], W["Cetus"]["a"], W["Cetus"]["g"])]))
    assert s == pytest.approx(d["dwarfs"]["Cetus"]["sigma_phi1"], rel=2e-3)


def test_round16_isolated_verdicts():
    d, c = _round16("naines_isolees"), _round16("controles")
    x = d["results"]["published"]["main"]
    assert x["verdict"] == "no update" and x["jackknife_worst"] == "Andromeda XVIII" and x["jackknife_min"] < 0 < min(x["R1_minus_all_phi0"], x["R1_minus_all_phi1"])   # T9
    assert 0 < x["R1_minus_all_phi0"] < 18 and -1 < x["R1_minus_all_phi1"] < 9 and 1.8 < x["chi2_per_n"]["phi1"]["phi1_branch"] < 4.2     # T5, T6, T7
    q = {k: v["published"]["delta_lnZ_phi1_minus_phi0"] for k, v in d["dwarfs"].items()}
    assert q["Cetus"] + q["Tucana"] > 0 and sum(q[k] > 0 for k, v in d["dwarfs"].items() if v["gas"] and k != "Antlia B") == 9                # T8
    assert x["R1_minus_all_phi0"] == pytest.approx(sum(q[k] for k, v in d["dwarfs"].items() if v["gas"] and k != "Antlia B"))
    e = d["results"]["published"]["extended"]
    assert e["jackknife_min"] > 2 and 2.5 < e["chi2_per_n"]["phi1"]["phi1_branch"] < 2.6
    assert c["core_halo_sums"]["gas_phi1_minus_core"] < 0 < c["core_halo_sums"]["no_gas_core_minus_phi1"]


def test_round16_tides():
    m = _mod16("marees51", "51_tour16_marees_v44.py")
    d = _round16("marees")
    assert abs(m.CUSP5[0] * (2 / 3 + 7**0.5 / 3) - 1) < 1e-3 and m.track(1.0, [0.4, 0.3]) == 1.0
    W, _ = m.T.satellites()
    k = next(k for k, w in W.items() if w["name"] == "Andromeda XXV")
    s = m.score(W[k], float(m.R["m31_m200"]))
    assert s["tension"] == pytest.approx(d["satellites"]["Andromeda XXV"]["tension"], rel=1e-3) and s["sigma_nominal"] == pytest.approx(d["satellites"]["Andromeda XXV"]["sigma_nominal"], rel=1e-3)
    v = d["variants"]["main"]
    assert 1.8 < v["chi2_per_n"] < 3.0 and 18 <= v["n_overestimated"] <= 23 and 35 < v["gain_vs_bare"] < 38 and 18 < v["minus_phi1"] < 55 and v["n_above_3sigma"] == 0   # T10, T11 true, T12 false


def test_note_quotes_round16():
    t = NOTES.text()
    t = t[t.index("## 33. Tour 16"):].replace("**", "")
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v, n=1: ("+" if v >= 0 else "") + fr(v, n)  # noqa: E731
    p, d, m, c = (_round16(n) for n in ("puissance", "naines_isolees", "marees", "controles"))
    for k, v in d["dwarfs"].items():
        a, q = p["dwarfs"][k], v["published"]
        assert f"| {fr(v['sigma_obs'])} | {fr(a['sigma_phi1'])} | {fr(q['tension_phi1'])}σ | {fr(a['sigma_phi0'])} | {fr(q['tension_phi0'])}σ | {sg(q['delta_lnZ_phi1_minus_phi0'])} |" in t, k
    for md, s in (("published", "main"), ("0.4dex", "main"), ("McGaugh_1.20", "main"), ("published", "extended"), ("published", "never_seen")):
        x = d["results"][md][s]
        assert f"| {sg(x['R1_minus_all_phi0'])} | {sg(x['R1_minus_all_phi1'])} | {sg(x['jackknife_min'])} |" in t
    for v in m["variants"].values():
        assert f"| {fr(v['chi2_per_n'], 2)} | {v['n_overestimated']} | {sg(v['gain_vs_bare'])} | {sg(v['minus_phi1'])} |" in t
    for q in (sg(c["core_halo_sums"]["gas_phi1_minus_core"]), "ff3cd5f", "850caa6", "102 prédictions justes sur 147", "64 sur 92"):
        assert q in t, q


def _round17(name):
    with open(os.path.join(BASE, "results", f"tour17_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round17_models_and_blind_file():
    m = _mod16("modeles53", "53_tour17_modeles_v44.py")
    d, R = _round17("temoins"), m.R17
    W, F = m.satellites(R["blind_file"], 4.0), m.satellites(R["file"], 4.0)
    assert len(W) == 11 and list(W) == list(d["satellites"]) == list(F) and not any("s" in w for w in W.values())
    assert all(F[k][x] == W[k][x] for k in W for x in ("L", "a", "d", "e"))
    c = m.checks(W)
    assert abs(c["nfw_tides_mean_dispersion_vs_script_51"]) < 1e-3 and abs(c["nfw_no_tides_vs_script_47"]) < 1e-3
    assert m.dc14_shape(-4.1) == (1.0, 3.0, 1.0) and abs(m.dc14_shape(-4.09)[2] - 1) < 0.03
    n = m.grid_a(F["Leo I"], float(R["mw_m200"]))[3]
    assert n["sigma"] == pytest.approx(d["satellites"]["Leo I"]["A"]["sigma"], rel=1e-6) and n["gamma"] < 0.5
    a, b = d["mocks"]["A_true"]["A_minus_B"], d["mocks"]["B_true"]["A_minus_B"]
    assert b["max"] < 0 < a["min"]


def test_round17_verdicts():
    d, c = _round17("duel"), _round17("controles")
    a, m = d["main"], d["models"]
    assert a["verdict"] == "A strong" and a["unexplained_above_4sigma"] == [] and min(a["leave_one_out"].values()) > 25          # U4
    assert 0.8 < a["chi2_per_n_A"] < 2.5 and 3.5 < a["chi2_per_n_B"] < 12 and 10 < a["A_minus_B"] < 60 and -0.5 < a["dc14_gain"] < 6   # U1, U5 true ; U2, U3 false
    assert m["dc14_tides"]["n_overestimated"] == 8 and m["mu2D_0.77"]["n_underestimated"] == 10 and m["dc14_tides"]["n_above_3sigma"] == 0   # U6, U7
    s = d["satellites"]
    assert max(s, key=lambda k: s[k]["A"]["tension"]) == "Hercules" and max(s, key=lambda k: s[k]["mu2D_0.77"]["tension"]) == "Bootes I"       # U8 false, U9 true
    assert d["pericentre"]["n"] == 10 and d["pericentre"]["p"] > 0.05 and 99 < d["extended"]["binaries"]["A_minus_B"] < 100                    # U10 true, U11 false
    assert a["fraction_of_A_mocks_below_data"] >= 0.01                                                                                           # U12
    i = c["model_A_isolated"]
    assert i["gas_phi1_minus_A"] < 0 < i["gas_phi1_minus_A_without_IC1613_Phoenix"] and i["A_minus_R1"] > 0
    assert c["model_A_m31"]["nfw_tides_chi2_per_n"] == pytest.approx(c["model_A_m31"]["nfw_tides_chi2_per_n_script_51"], rel=1e-3)


def test_note_quotes_round17():
    t = NOTES.text()
    t = t[t.index("## 35. Tour 17"):].replace("**", "")
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v, n=1: ("+" if v >= 0 else "") + fr(v, n)  # noqa: E731
    d, c = _round17("duel"), _round17("controles")
    for k, v in d["satellites"].items():
        assert f"| {fr(v['sigma_obs'], 2)} | {fr(v['A']['sigma'])} | {fr(v['A']['tension'])}σ | {fr(v['mu2D_0.77']['sigma'])} | {fr(v['mu2D_0.77']['tension'])}σ | {sg(v['delta_lnZ_A_minus_B'])} |" in t, k
    for k in ("dc14_tides", "nfw_tides", "dc14_no_tides", "mw_0.7e12", "mw_1.5e12", "0.4dex"):
        v = d["models"][k]
        assert f"| {fr(v['chi2_per_n'], 2)} | {v['n_overestimated']} | {sg(v['minus_B'])} |" in t, k
    for q in (sg(d["extended"]["binaries"]["A_minus_B"]), sg(d["extended"]["binaries_and_limits"]["A_minus_B"]), fr(c["model_A_isolated"]["A_minus_R1"]), "a66fd7f", "f11efc5",
              "110 prédictions justes sur 159", "73 sur 101"):
        assert q in t, q


def _round18(name):
    with open(os.path.join(BASE, "results", f"tour18_{name}_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round18_data_and_light_checks():
    """Pair lists, and the C orbit code against a direct integration (needs gcc). The fits are not redone."""
    import hashlib as _h
    import shutil
    lit = os.path.join(BASE, "data", "literature")
    with open(os.path.join(lit, "kadlec2026_gaia_dr4_pairs.npz"), "rb") as f:
        assert _h.sha256(f.read()).hexdigest() == "112d2635c16c27b5c20ee61f064a0444b2f71b3a4c0ade1bc72a3fb99abf241c"
    q = _round18("catalogue_dr3")
    z = np.load(os.path.join(lit, "elbadry2021_dr3_pairs.npz"))
    assert len(z["s_kAU"]) == q["cut_flow"]["velocity_error"] and int(((z["s_kAU"] >= 5) & (z["s_kAU"] < 20)).sum()) == q["n_5_20"]
    if shutil.which("gcc") is None:
        pytest.skip("gcc not available")
    m = _mod16("binaires56", "56_tour18_binaires_modele_v44.py")
    c = m.leapfrog_check()
    assert c["energy_drift"] < 1e-5 and c["mean_r"][0] == pytest.approx(c["mean_r"][1], rel=1e-4) and c["mean_v2r"][0] == pytest.approx(c["mean_v2r"][1], rel=1e-4)
    d = m.select(m.load_dr4(), m.OFFICIAL)
    assert "v" not in d and len(d["s"]) == _round18("temoins")["n_pairs"] == 17293
    h = m._template((np.ones((1, len(m.LR)))[0], 0.0, 60000, 1))                        # Kepler: u = v sqrt(s / GM) never exceeds sqrt(2)
    assert h[..., int(2**0.5 / m.DU) + 1:].sum() < 1e-9


def test_round18_verdicts():
    m, d, c = _round18("temoins"), _round18("binaires"), _round18("controles")
    F = d["fits"]
    a, v = F["dr4_simple"], F["dr4_9.5"]
    assert abs(m["mocks"]["newton"]["simple"]["A_mean"]) < 0.05 and abs(m["mocks"]["simple"]["simple"]["A_mean"] - 1) < 0.05 and m["mocks"]["9.5"]["9.5"]["rejects_1_at_3sigma"] == 0
    assert a["m2dlnL_at_0"] > 4 and a["m2dlnL_at_1"] > 25 and v["m2dlnL_at_1"] > 9                                       # no line of the update rules applies ; V4 false, V5 true
    assert a["A"] < -0.10 and 0.04 < a["sigma"] < 0.10 and v["A"] < -0.7                                                 # V1, V3 false ; V2 true
    assert (F["dr3_simple"]["A"] - a["A"]) / np.hypot(F["dr3_simple"]["sigma"], a["sigma"]) > 2                            # V6 false
    assert 0.05 < c["fits"]["mcmc_dr4_simple"]["f_triple"][2] < 0.35 and F["dr4_rigid_simple"]["sigma"] > 0.75 * a["sigma"]    # V7 true, V8 false
    assert all(x["m2dlnL_theory"] > 4 for x in d["xi_scan"].values()) and -0.015 < F["excess_7_20"]["A"] < 0.035          # V9 false, V10 true
    assert abs(d["catalogue_comparison"]["all"]["median_dr4_minus_dr3"]) < 0.02 and c["literature"]["gap_chae_banik_sigma"] > 5   # V11, V12
    assert 1 < c["fits"]["mcmc_dr4_9.5"]["lnZ_newton_minus_theory"] < 22 and abs(d["drift"]["dr4"]["z"]) < 3
    assert c["goodness"]["5_20"]["fraction_of_mocks_worse"] == 0 and F["dr3_9.5"]["m2dlnL_at_1"] < 1 and c["fits"]["plain_common_dr3_9.5"]["m2dlnL_at_1"] < 9
    assert all(abs(c["literature"][k]["sigma_to_vcg_9.5"]) < 2 and c["literature"][k]["sigma_to_mond"] > 5 for k in ("kupferberg2026", "devine2026", "eckert2026"))


def test_note_quotes_round18():
    t = NOTES.text()
    t = t[t.index("## 37. Tour 18"):].replace("**", "")
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v, n=2: ("+" if v >= 0 else "") + fr(v, n)  # noqa: E731
    s = lambda x: fr(max(x, 0) ** 0.5)  # noqa: E731
    F, C = _round18("binaires")["fits"], _round18("controles")["fits"]
    for src, keys in ((F, ("dr4", "dr4_full", "dr4_200pc", "dr4_perspective", "dr3", "dr3_full")), (C, ("window_dr4", "plain_common_dr4", "plain_common_dr3"))):
        for k in keys:
            a, b = src[k + "_simple"], src[k + "_9.5"]
            assert f"| {sg(a['A'])} ± {fr(a['sigma'], 2)} | {s(a['m2dlnL_at_0'])}σ | {s(a['m2dlnL_at_1'])}σ | {sg(b['A'])} ± {fr(b['sigma'], 2)} | {s(b['m2dlnL_at_0'])}σ | {s(b['m2dlnL_at_1'])}σ |" in t, k
    for k in ("2_5", "5_7", "7_10", "10_14", "14_20", "20_30", "7_20"):
        assert f"{sg(100 * F['excess_' + k]['A'], 1)} ± {fr(100 * F['excess_' + k]['sigma'], 1)} %" in t, k
    for q in ("073ddf8", "7662644", "116 prédictions justes sur 171", "78 sur 107"):
        assert q in t, q


def _result(name):
    with open(os.path.join(BASE, "results", name + "_v44.json"), encoding="utf-8") as f:
        return json.load(f)


def test_round19_models_and_verdicts():
    """The importance-sampling evidences are recomputed (about 5 s); mocks and controls are read."""
    m = _mod16("rb60t", "60_tour19_rouges_bleues_v44.py")
    d, r, k = m.Data(), _result("tour19_rouges_bleues"), _result("tour19_temoins")
    assert d.n == r["n_points"] == 54
    z = {n: m.Model(n, d).fit(6000) for n in m.NAMES}
    for n in m.NAMES:
        x = r["official"]["fits"][n]
        assert z[n]["lnZ"] == pytest.approx(x["lnZ"], abs=0.08) and z[n]["chi2"] == pytest.approx(x["chi2"], abs=0.3)
        assert r["nested_check"][n]["lnZ"] == pytest.approx(x["lnZ"], abs=0.4)
    o, f = r["official"], r["official"]["fits"]
    assert o["order"] == ["MOND", "VCG", "LCDM"] and r["50-300"]["order"][0] == "MOND" and o["lead"] > 5 and f["MOND"]["p_value"] > 0.001    # case E (mine), 5b (Gemini)
    assert 0.95 < f["MOND"]["chi2_per_n"] < 1.35 and f["LCDM"]["chi2_per_n"] > 1.45 and 1.0 < f["VCG"]["chi2_per_n"] < 1.6                    # X1 true, X2 false, X3 true
    assert o["VCG-LCDM"] > 2 and o["VCG-MOND"] < -10 and o["LCDM-MOND"] < -8 and -30 < r["one_halo"]["LCDM-MOND"] < -4                       # X4-X6 false, X7 true
    assert f["LCDM"]["c_ratio"][0] < 0.45 and k["predictions"]["LCDM"]["b=0"]["radial_change_ln"] > 0.03 > k["predictions"]["VCG"]["b=0"]["radial_change_ln"]    # X8 false, X9, X10 true
    assert k["truth"]["VCG"]["lead_over_LCDM"]["median"] > 5 and k["truth"]["LCDM"]["lead_over_MOND"]["fraction_below_-3"] == 0                 # X11 false
    c = _result("tour19_controles")
    assert c["all_three_relaxed"]["LCDM-MOND"] < -10 and c["blue_only"]["VCG-MOND"] > -3 and c["red_only"]["VCG-MOND"] < -8 and c["with_points_under_50"]["VCG-MOND"] > -3


def test_round20_black_holes():
    """Budget and birth masses recomputed; the DESI fits are read (their data are outside the repository)."""
    m = _mod16("bh61t", "61_tour20_trous_noirs_couples_v44.py")
    r = _result("tour20_trous_noirs")
    H = r["ccbh"]
    q = H["S1_madau_dickinson"]["params"]
    hl, _, b, d = m.background(m.s1, q)
    assert hl[0] == pytest.approx(H["S1_madau_dickinson"]["H0"], rel=1e-4) and 1 - b[0] / q[0] == pytest.approx(H["S1_madau_dickinson"]["baryons_converted"], rel=1e-4)
    assert m.ccbh(m.s1, q[0], q[1] - q[0], q[2])[1][0] == pytest.approx(d[0]) and np.all(np.diff(d) <= 1e-12)       # the density only grows towards today
    lz = np.linspace(0, math.log(21), 40000)
    zz, om = np.expm1(lz), 0.315
    lb = np.r_[0, np.cumsum(977.7922 / 67.4 / np.sqrt(om * np.exp(3 * lz) + 1 - om))[:-1] * (lz[1] - lz[0])]
    o = m.old_holes(["gaia_bh1", "gaia_bh2", "gaia_bh3", "ngc3201_12560", "ngc3201_21859"], lambda t: np.interp(t, lb, zz), n=20000)
    assert o["limits"]["2.2"]["k95"] == pytest.approx(r["old_holes"]["limits"]["2.2"]["k95"], abs=0.06)
    assert abs(r["w0wa"]["delta_chi2"] - r["w0wa"]["published"]) < 1                                                            # Z1, the validation
    D = {k: x["minus_LCDM"] for k, x in H.items()}
    assert D["S1_madau_dickinson"] < 2 and abs(D["S3_haute"]) < 2.5 and 0.5 < H["S2_madau_fragos"]["baryons_converted"] < 0.65     # Z2 false, Z3, Z4 true
    assert r["S3_over_JWST"]["12"] > 15 and 69.0 < H["S3_haute"]["H0"] < 70.2                                                  # Z5 false, Z12 true
    L = r["old_holes"]["limits"]
    assert 0.6 < L["2.2"]["k95"] < 1.4 and min(L["2.2"]["k95_single"], key=L["2.2"]["k95_single"].get) == "ngc3201_12560" and 2.3 < L["0.1"]["k95"] < 3.3 and L["2.2"]["probability_k3"] < 1e-3
    assert r["criteria"]["A_passes"] is False and r["criteria"]["C_passes"] is False and r["criteria"]["B_zone"] == "neutral"       # case 4b


def test_note_quotes_rounds_19_20():
    t = NOTES.text()
    a, b = t[t.index("## 40. Tour 19"):t.index("## 41. Tour 20")], t[t.index("## 41. Tour 20"):t.index("## 42. Tour 21")]
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v, n=1: ("+" if v >= 0 else "") + fr(v, n)  # noqa: E731
    r, h = _result("tour19_rouges_bleues"), _result("tour20_trous_noirs")
    for k in ("official", "one_halo", "50-300", "50-1000", "gemini_ratios", "fixed_concentration", "baryons_0.20_dex"):
        x, q = r[k], r[k]["fits"]
        assert f"| {fr(q['MOND']['chi2_per_n'], 2)} | {fr(q['VCG']['chi2_per_n'], 2)} | {fr(q['LCDM']['chi2_per_n'], 2)} | {sg(x['VCG-MOND'])} | {sg(x['LCDM-MOND'])} | {sg(x['VCG-LCDM'])} |" in a, k
    for k, x in h["ccbh"].items():
        assert f"| {fr(x['eta'], 2)} | {fr(100 * x['baryons_converted'], 0)} % | {fr(x['H0'])} | {sg(x['minus_LCDM'])} | {sg(x['minus_w0wa'])} |" in b, k
    for q in ("122 prédictions justes sur 183", "84 sur 115"):
        assert q in a
    for q in ("132 prédictions justes sur 195", "92 sur 123", fr(h["old_holes"]["limits"]["2.2"]["k95"], 2)):
        assert q in b


def test_round21_projection_and_verdicts():
    """Projection against the analytic flat curve and NFW, main evidences recomputed (about 20 s); mocks and controls are read."""
    m = _mod16("pb63t", "63_tour21_profils_bruts_v44.py")
    R = np.array([50.0, 200.0, 800.0])
    A = m.operator(R)
    assert A @ (200.0**2 * m.RG / m.G) == pytest.approx(200.0**2 / (4 * m.G * R) / 1e6, rel=1e-3)
    r2, c = (3 * 10**12.5 / (800 * math.pi * m.RHOC)) ** (1 / 3), 8.0
    mu = lambda x: np.log1p(x) - x / (1 + x)  # noqa: E731
    x, rs = R / (r2 / c), r2 / c
    F = np.where(x < 1, np.arccosh(1 / np.minimum(x, 1)), np.arccos(1 / np.maximum(x, 1))) / np.sqrt(np.abs(1 - x * x))
    k = 10**12.5 / (4 * math.pi * rs**3 * mu(c)) * rs
    assert A @ (10**12.5 * mu(m.RG / rs) / mu(c)) == pytest.approx((4 * k * (np.log(x / 2) + F) / x**2 - 2 * k * (1 - F) / (x * x - 1)) / 1e6, rel=1e-3)
    r, q, w = _result("tour21_profils_bruts"), _result("tour21_controles"), _result("tour21_temoins")
    O, B = r["A"]["official"], r["B"]["samples"]
    for d, ref in ((m.data_a(), O), (m.data_b("clean1"), B["clean1"])):
        for n in ("LCDM", "MOND"):
            f = m.Model(n, d).fit(6000)
            assert f["lnZ"] == pytest.approx(ref["fits"][n]["lnZ"], abs=0.25) and f["chi2"] == pytest.approx(ref["fits"][n]["chi2"], abs=0.5)
    for s, y in q["nested"].items():
        for n, v in y.items():
            assert v["lnZ"] == pytest.approx((O if s == "A" else B[s])["fits"][n]["lnZ"], abs=0.6), (s, n)
    f = O["fits"]
    assert O["lead"] < 2 and O["fits"][O["order"][0]]["chi2_per_n"] <= 3 and set(O["order"][:2]) == {"MOND", "LCDM"}                       # Gemini, case 2b
    assert B["clean1"]["LCDM-MONDmix"] >= 3 > B["low30"]["LCDM-MONDmix"] > -3                                                              # mine, case C
    assert 0 < B["clean1"]["LCDM-MOND"] < 14 and 0 < B["low30"]["LCDM-MOND"] < 16 and -8 < B["high30"]["LCDM-MOND"] < 4                     # U1-U3 true
    assert B["clean1"]["EFE-MOND"] < 1 and -10 < B["kids_photometric"]["LCDM-MOND"] < 0 and 0.9 < f["MOND"]["chi2_per_n"] < 3.5            # U4 false, U5, U6 true
    assert O["LCDM-MOND"] < 0 and -4 < O["VCG-LCDM"] < 5 and f["MOND"]["posterior"]["baryon_red_dex"][0] > 0.20                             # U7 false, U8, U9 true
    assert -5 < B["clean1"]["VCG-LCDM"] < 2 and w["samples"]["clean1"]["MOND"]["LCDM-MOND"]["median"] < -3 and B["low30"]["fits"]["LCDM"]["environment"][0] > 0.5    # U10, U11 true, U12 false
    assert 0 < f["LCDM"]["lnZ"] - r["A"]["simple_NFW"]["lnZ"] < 0.5                                                                       # Gemini's only miss
    for s in ("low30", "middle40", "high30", "clean1"):                                                                                     # published table = V^2 fit without the Hartlap factor
        x = q["table1"][s]
        assert x["V2_R<1Mpc"]["delta"] / x["published"] == pytest.approx(49 / 63, abs=0.02) and abs(x["DS_R<1Mpc"]["delta"]) < 0.5 * abs(x["published"])
    assert q["A_vs_red_mass"]["0.0"]["LCDM-MOND"] > 30 and q["A_vs_red_mass"]["0.35"]["LCDM-MOND"] < 0 and q["round19_vs_red_mass"]["0.35"]["LCDM-MOND"] < -5


def test_note_quotes_round21():
    t = NOTES.text()
    t = t[t.index("## 43. Tour 21"):t.index("## 44. Tour 21")]
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v: ("+" if v >= 0 else "") + fr(v, 2 if abs(v) < 1 else 1)  # noqa: E731
    r = _result("tour21_profils_bruts")
    for k in ("official", "sersic", "50-300", "with_inner_points", "correlated_errors"):
        x, q = r["A"][k], r["A"][k]["fits"]
        assert f"| {fr(q['LCDM']['chi2_per_n'], 2)} | {fr(q['VCG']['chi2_per_n'], 2)} | {fr(q['MOND']['chi2_per_n'], 2)} | {sg(x['LCDM-MOND'])} | {sg(x['VCG-LCDM'])} |" in t, k
    for k in ("clean1", "low30", "clean2", "middle40", "high30", "kids_photometric", "injection_spec", "injection_noisy"):
        x = r["B"]["samples"][k]
        assert f"| {sg(x['LCDM-MOND'])} | {sg(x['EFE-MOND'])} | {sg(x['VCG-LCDM'])} |" in t, k
    for q in ("d6dd0ed", "0142473", "141 prédictions justes sur 207", "100 sur 132"):
        assert q in t, q


def test_round21_complement_covariance():
    """Joint likelihood with the published covariance: back to script 63 when it is diagonal, main evidences recomputed (about 20 s)."""
    m = _mod16("cov65t", "65_tour21_covariance_v44.py")
    r, old = _result("tour21_covariance"), _result("tour21_profils_bruts")["A"]["official"]["fits"]
    z63, z65 = np.load(os.path.join(BASE, "data", "literature", "brouwer2021_types.npz")), np.load(m.FC)
    for s in ("color", "sersic"):
        for i in (0, 1):
            assert np.allclose(z63[f"{s}{i + 1}"], z65[s][i])                                            # same profiles in both copies
        assert r["type_difference"][s]["chi2"] == pytest.approx(m.type_difference(s)["chi2"])
    assert r["type_difference"]["sersic"]["chi2"] == pytest.approx(67.8, rel=0.05) and r["type_difference"]["color"]["largest_correlation_between_types"] < 0.06
    d = m.types()
    f = {n: m.Joint(n, d).fit(6000) for n in ("LCDM", "MOND")}
    O, G = r["A"]["official"], r["origin"]
    for n in f:
        assert f[n]["lnZ"] == pytest.approx(O["fits"][n]["lnZ"], abs=0.25) and r["A"]["nested"][n]["lnZ"] == pytest.approx(O["fits"][n]["lnZ"], abs=0.5)
    e = dict(d, P=np.diag(1 / np.diag(d["C"])))
    assert m.Joint("MOND", e).fit(6000)["lnZ"] == pytest.approx(old["MOND"]["lnZ"], abs=0.1)
    assert m.V.OP @ (200.0**2 * m.V.RG / m.V.G) == pytest.approx(200.0**2, rel=1e-3)
    assert m.case_gemini(O) == r["A"]["case_gemini"] == "2b" and abs(O["LCDM-MOND"]) < 3 and r["A"]["masses_brouwer"]["LCDM-MOND"] > 20
    lead = {k: -x["LCDM-MOND"] for k, x in G.items()}
    assert lead["mistele_all"] - lead["brouwer_all"] > 3 and lead["brouwer_all_deprojected"] - lead["brouwer_all"] > 0.5 * (lead["mistele_all"] - lead["brouwer_all"])
    assert lead["brouwer_all_4_bins"] > 2 * lead["brouwer_all_4_bins_moster"]
    t = NOTES.text()
    t = t[t.index("## 45. Tour 21"):t.index("## 46. Tour 22")]
    for k in ("mistele_types", "mistele_all", "brouwer_all_deprojected", "brouwer_all", "brouwer_types"):
        assert f"**{lead[k]:.1f}**".replace(".", ",") in t, k


def test_round22_external_field():
    """Exact QUMOND external field (limits), ordered environment integral against Monte Carlo, main evidences recomputed (about 25 s)."""
    m = _mod16("efe66t", "66_tour22_champ_externe_v44.py")
    r, w, c = _result("tour22_champ_externe"), _result("tour22_temoins"), _result("tour22_controles")
    for law, x in m.checks().items():
        assert x["weak_field_ratio"] == pytest.approx(x["expected_1_plus_slope_over_3"], abs=1e-4) and x["deep_limit_5_6"] == pytest.approx(5 / 6, abs=2e-3), law
        assert x["no_field_max_error"] < 1e-6 and x["newton_ratio_y100"] == pytest.approx(1, abs=1e-3)
    d = m.data()
    j = m.Joint("LCDM", d)
    u = np.zeros((1, j.dim))
    p = j.parts(u)
    b = np.sort(np.random.default_rng(1).uniform(-1, 3, (200000, 3)), 1)
    L = sum(-0.5 * (p[i][2] - 2 * b[:, i] * p[i][1] + b[:, i] ** 2 * p[i][0]) for i in range(3))
    assert float(j.loglike(u)[0]) == pytest.approx(float(np.log(np.mean(np.exp(L - L.max()))) + L.max()), abs=0.02)
    O = r["official"]
    for n in ("LCDM", "MOND"):
        assert m.Joint(n, d).fit(8000)["lnZ"] == pytest.approx(O["fits"][n]["lnZ"], abs=0.25) and r["nested"][n]["lnZ"] == pytest.approx(O["fits"][n]["lnZ"], abs=0.5)
    assert m.case_gemini(O) == r["case_gemini"] == "2b" and m.case_mine(r) == r["case_mine"] == "B"
    assert O["order"] == ["LCDM", "VCG", "MOND"] and all(f["p_value"] > 0.05 for n, f in O["fits"].items() if n in m.NAMES)
    assert c["without"]["high30"]["LCDM-MOND"] < 1 and c["environment"]["-1_6"]["LCDM-MOND"] < 5 and c["order_cost"]["LCDM_minus_unordered"] < 2
    assert w["truth"]["LCDM"]["LCDM-MOND"]["median"] > 5 and w["truth"]["MOND"]["LCDM-MOND"]["median"] < -5
    t = NOTES.text()
    t = t[t.index("## 47. Tour 22"):t.index("## 48. Tour 23")]
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",").replace("-", "−")  # noqa: E731
    sg = lambda v: ("+" if v >= 0 else "") + fr(v, 2 if abs(v) < 1 else 1)  # noqa: E731
    for x in (O, r["efe_chae2021"], r["env_unordered"], c["environment"]["-1_6"], c["without"]["high30"]):
        assert f"| {sg(x['LCDM-MOND'])} | {sg(x['VCG-LCDM'])} | {sg(x['VCG-MOND'])} |" in t
    for s, x in c["round21_exact"].items():
        assert f"| {sg(x['LCDM-1D'])} | **{sg(x['LCDM-exact'])}** |" in t, s


def test_round23_particles():
    """Excluded share of each family: closed forms recovered, public haloscope compilation matched, every number of the note recomputed (about 5 s)."""
    m = _mod16("pa68t", "68_tour23_particules_v44.py")
    r, c = _result("tour23_particules"), _result("tour23_controles")
    L = m.Limits()
    assert m.above(np.array([-np.inf, 0.0, 0.5, np.inf]), 0, 1) == pytest.approx([1, 1, 0.5, 0])
    assert L.ultralight(which=0) == pytest.approx(np.log10(2e-20 / 1e-23) / 5) and L.ultralight(which=1) == pytest.approx(np.log10(3e-19 / 1e-23) / 5)
    assert L.dark("claude", part="e2") == pytest.approx((1 - np.log10(0.13)) / 4)
    assert L.axion(halo=False, cast=False) == pytest.approx(np.log10(0.1 / 0.015) / 10, abs=1e-4)
    k = m.checks(L)
    assert k["haloscope_share_from_files"] == pytest.approx(k["haloscope_share_from_published_combination"], rel=0.05) and k["lz_at_40gev"] == pytest.approx(2.2e-48, rel=0.01)
    assert k["gemini_formula"]["with_his_fractions"][:2] == pytest.approx([27, 36], abs=0.5)                      # his formula, lost in the paste, gives back his own bets
    for v in ("gemini", "claude"):
        q = r["versions"][v]
        f = L.fractions(v)
        assert list(q["fractions"].values()) == pytest.approx(f) and list(q["posterior"].values()) == pytest.approx(m.update(m.R["prior"][v], m.R["kappa"][v], f))
        assert sum(q["posterior"].values()) == pytest.approx(100) and max(q["posterior"], key=q["posterior"].get) == "axion"
    assert r["random"]["claude_boxes_and_prior"]["first"]["axion"] < 0.8 < r["random"]["claude_boxes_only"]["first"]["axion"]                # "no clear winner" rule of section 48
    assert max(c["axion_as_tested_as_wimp"], key=c["axion_as_tested_as_wimp"].get) == "dark_sector"
    t = NOTES.text()
    t = t[t.index("## 49. Tour 23"):t.index("## 50. Tour 24")]
    for i, n in enumerate(m.FAM):
        a, b = r["versions"]["gemini"], r["versions"]["claude"]
        assert (f"| {100 * a['fractions'][n]:.0f} % | {m.R['prior']['gemini'][i]} → **{a['posterior'][n]:.0f}** | {100 * b['fractions'][n]:.0f} % | "
                f"{m.R['prior']['claude'][i]} → **{b['posterior'][n]:.0f}** |") in t, n


def test_round24_projections():
    """Chance of identifying dark matter by 2035: open box, formulas on simple cases, every table recomputed without the random draws (about 5 s)."""
    m = _mod16("pj70t", "70_tour24_projections_v44.py")
    r, c, r23 = _result("tour24_projections"), _result("tour24_controles"), _result("tour23_particules")
    o = m.Open()
    for a, b in zip(o.open_share, r23["versions"]["claude"]["fractions"].values()):
        assert a == pytest.approx(1 - b, abs=5e-4)                                                                                    # the open box is what round 23 left open
    C = o.curves("gemini")
    only = {"elt": C["elt"], "sidm": C["sidm"]}
    D = m.identify(o, only, {"elt": 0.5, "sidm": 1.0}, "gemini", "gemini")
    assert D[2] == pytest.approx(0.5 * 0.25) and D[0] == D[1] == D[3] == 0
    assert D[4] == pytest.approx(0.25 * 0.5 * np.log10(1.3) / 4 / o.open_share[4], rel=0.01)
    pair = {k: C[k] for k in ("xlzd", "ctao")}
    a, b = (m.identify(o, pair, {"xlzd": 1.0, "ctao": 1.0}, "gemini", x)[0] for x in ("gemini", "product"))
    both = float(o.w[0] @ (o.covered("xlzd", C["xlzd"]) & o.covered("ctao", C["ctao"])))
    assert b - a == pytest.approx(both * 0.35 * 0.25)                                                                                 # 1 - 0.35 * 0.75 against 0.65 where both apply
    for v, rule in (("gemini", "gemini"), ("claude", "product")):
        q = r["versions"][v]
        s = m.summary(m.identify(o, o.curves(v), m.R["p_reach"][v], v, rule), m.SHARE[v], v)
        assert s["D_part"] == pytest.approx(q["D_part"]) and s["D_glob"] == pytest.approx(q["D_glob"]) and q["finer_grid"] == pytest.approx(q["D_part"], rel=0.01)
        assert list(q["coverage"].values()) == pytest.approx(m.coverage(o, o.curves(v)))
    G, M = r["versions"]["gemini"], r["versions"]["claude"]
    assert max(G["share_of_discoveries"], key=G["share_of_discoveries"].get) == "wimp" and max(M["share_of_discoveries"], key=M["share_of_discoveries"].get) == "axion"
    assert M["D_glob"] < 0.05 < G["D_glob"] < M["ceiling"]["D_glob"] < 0.2 and c["readings"]["g_c_without_elt"] == 0
    t = NOTES.text()
    t = t[t.index("## 51. Tour 24"):t.index("## 52. Tour 25")]
    fr = lambda x, n: f"{100 * x:.{n}f}".replace(".", ",")  # noqa: E731
    for f in m.FAM:
        assert (f"| {fr(G['coverage'][f], 0)} % | {fr(G['D_family'][f], 0)} % | {fr(G['share_of_discoveries'][f], 0)} % | {fr(M['coverage'][f], 0)} % | {fr(M['D_family'][f], 1)} % | "
                f"{fr(M['share_of_discoveries'][f], 0)} % |") in t, f
    for q in (G, M, G["ceiling"], M["ceiling"], c["all_projects_any_date"]):
        assert f"| {fr(q['D_part'], 1)} % | {fr(q['D_glob'], 1)} % |" in t


def test_round25_power():
    """When could the VCG be refuted: closed forms of the Jeans solver, official lensing numbers recomputed, tables of the note (about 15 s)."""
    m = _mod16("pw72t", "72_tour25_puissance_v44.py")
    r, k, c = _result("tour25_puissance"), _result("tour25_controles_apres_coup"), _result("tour25_controles")
    for x in ("jeans_flat_ratio", "jeans_kepler_ratio", "jeans_flat_anisotropic_ratio"):
        assert c[x] == pytest.approx([1, 1], abs=2e-3), x
    assert max(c["self_fit_Z"].values()) < 1e-6 and c["table_error_MOND"] < 0.01 and c["table_error_VCG"] < 0.01
    assert m.source_gain() == pytest.approx(r["source_gain"]) and m.isolation() == pytest.approx(r["isolation"])
    for s, a, b in (("1", "VCG", "MOND"), ("1", "LCDM", "VCG"), ("2", "VCG", "MOND"), ("2", "LCDM", "VCG")):
        z = r["lensing"][s]["official"][f"{a}_true_{b}_rejected"]["Z"]
        assert m.Lensing(m.SIG[s]).power(a, b) == pytest.approx(z, abs=0.02)
        assert k["what_hides_it"]["official"][f"{s}/{a}_true_{b}_rejected"] == pytest.approx(z, abs=0.02)
        assert r["noisy_check"][f"{s}/{a}/{b}"]["sqrt_mean"] == pytest.approx(z, rel=0.12)                                        # noisy mocks agree with the noiseless forecast
    B, P = m.binaries(), r["binaries"]
    assert B["official"]["9.5"] == pytest.approx(P["official"]["9.5"]) and B["official"]["14"]["DR5"] > 2.0 > B["floor_0.08"]["14"]["DR5"]
    Z = lambda s, v, a, b: r["lensing"][s][v][f"{a}_true_{b}_rejected"]["Z"]  # noqa: E731
    assert Z("2", "official", "LCDM", "VCG") < 5 < Z("2", "official", "VCG", "MOND") and Z("2", "floor_0", "LCDM", "VCG") < 5
    h = k["what_hides_it"]
    assert h["e_known_0.1"]["2/LCDM_true_VCG_rejected"] > 5 > h["floor_2"]["2/LCDM_true_VCG_rejected"]                                 # the external field hides the VCG more than the floor
    v = k["velocity_drop_250_800"]
    assert v["-4.0"]["VCG"] < v["-4.0"]["LCDM"] < v["-1.5"]["VCG"]
    t = NOTES.text()
    t = t[t.index("## 53. Tour 25"):t.index("## 54. Tour 26")]
    fr = lambda x: f"{x:.1f}".replace(".", ",") + "σ"  # noqa: E731
    for s, n in (("1", "1. Déclin, bleues seules"), ("2", "2. Bleues et rouges")):
        assert f"| {n} | " + " | ".join(fr(Z(s, "official", a, b)) for a, b in (("VCG", "MOND"), ("VCG", "LCDM"), ("LCDM", "VCG"), ("MOND", "VCG"))) + " |" in t
    for x in ("8.3", "9.5", "14"):
        assert f"| {x.replace('.', ',')} kau | {fr(P['official'][x]['DR4'])} | {fr(P['official'][x]['DR5'])} |" in t
    for v in m.CONTROLS:
        assert " | ".join(fr(Z(s, v, a, b)) for s in "12" for a, b in (("VCG", "MOND"), ("LCDM", "VCG"))) in t, v


def test_round26_bubble():
    """Edge of the phi = 1 bubble with conserved dust: closed forms, reference galaxy and official fits recomputed, tables of the note (about 30 s)."""
    m = _mod16("bu74t", "74_tour26_bulle_v44.py")
    r, k, c = _result("tour26_bulle"), _result("tour26_controles_apres_coup"), _result("tour26_controles")
    assert c["rb_kpc_a0_1.2e-10"] == pytest.approx(290, abs=1) and c["rb_kpc_a0_vcg"] == pytest.approx(259.6, abs=0.1)
    assert c["mass_error_beyond_envelope"] < 1e-9 and all(c["dust_never_decreases"].values()) and c["infinite_bubble_vs_mu2D_table"] < 5e-3 and c["rule_B_vs_LCDM_beyond_edge"] < 1e-3
    assert c["shell_formula_ratio"] == pytest.approx([1] * 5, abs=0.01)
    ref = m.reference_results()
    for a in m.RULES:
        for e in ("0.001", "0.01"):
            assert ref["rules"][a][e]["drop"] == pytest.approx(r["reference"]["rules"][a][e]["drop"], rel=1e-6)
    assert ref["decline_criterion"] == {"rules_that_pass": [], "abandoned": True} and ref["mass"] == pytest.approx(r["reference"]["mass"])
    A = r["reference"]["rules"]["A"]
    assert not any(0.15 <= A[e]["drop"] <= 0.21 for e in A) and 80 < k["threshold_giving_18_percent"] < 95                              # 18 % only by tuning the threshold
    mb, _, lm = m.reference()                                                                                                           # bump and hole, projected without the tables
    q, ml = m.bubble(mb, lm, 0.0, 0.01), mb + m.halo(lm, 0.0)[0]
    x = np.array([k["profile"]["0.0"]["bump_radius_kpc"], k["profile"]["0.0"]["hole_radius_kpc"]])
    O = m.S.operator(x)
    assert (O @ q) / (O @ ml) == pytest.approx([k["profile"]["0.0"]["bump"], k["profile"]["0.0"]["hole"]], rel=0.03)
    for d in ("color", "li"):
        z = {n: m.Fit(d).fit("LCDM" if n == "LCDM" else m.shape(n), seed=5, starts=8, polish=2)["total"] for n in ("LCDM", "A")}
        assert z["A"] - z["LCDM"] == pytest.approx(r["data"][d]["A"]["delta_chi2"], abs=0.1)
    P = {a: v["Z"] for a, v in r["power"].items()}
    assert m.Power(("blue",)).z("LCDM", m.shape("A"), seed=5, starts=8, polish=2)["Z"] == pytest.approx(P["1/official/LCDM/A"], abs=0.05)
    assert P["1/official/LCDM/soft"] < 3 < 5 < P["1/official/LCDM/A"] and k["one_free_parameter"]["threshold"]["Z"] == min(v["Z"] for v in k["one_free_parameter"].values())
    assert max(abs(r["data"][d][n]["delta_chi2"]) for d in r["data"] for n in r["data"][d]) < 9                                         # case 3: no update
    t = NOTES.text()
    t = t[t.index("## 55. Tour 26"):t.index("## 56. Tour 27")]
    fr = lambda v, n=1: f"{v:.{n}f}".replace(".", ",")  # noqa: E731
    sg = lambda v: ("+" if v >= 0 else "−") + fr(abs(v))  # noqa: E731
    for n in list(m.RULES) + ["soft"]:
        assert f"| {sg(r['data']['color'][n]['delta_chi2'])} | {sg(r['data']['sersic'][n]['delta_chi2'])} | {sg(r['data']['li'][n]['delta_chi2'])} |" in t, n
    for a, b in (("LCDM/A", "ΛCDM vrai : règle A rejetée"), ("A/LCDM", "Règle A vraie : ΛCDM rejeté"), ("LCDM/soft", "ΛCDM vrai : règle A souple rejetée")):
        assert f"| {b} | {fr(P['1/official/' + a])}σ | {fr(P['1/floor_10/' + a])}σ |" in t
    for v in k["one_free_parameter"].values():
        assert f"| {fr(v['Z'])}σ |" in t


def _same(a, b, path=""):
    """Same structure and same numbers to 1e-9: the last digits depend on the processor."""
    if isinstance(b, dict):
        assert isinstance(a, dict) and {str(k) for k in a} == {str(k) for k in b}, path
        a = {str(k): v for k, v in a.items()}
        for k in b:
            _same(a[str(k)], b[k], f"{path}/{k}")
    elif isinstance(b, (list, tuple)):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            _same(x, y, f"{path}/{i}")
    elif isinstance(b, float) and not isinstance(a, bool):
        assert a == pytest.approx(b, rel=1e-9, abs=1e-12, nan_ok=True), path
    else:
        assert a == b, path


def test_round27_energy_and_negative_mass():
    """Energy balance of the bubble and negative apparent mass: closed forms, conservation, every score recomputed, tables of the note (about 15 s)."""
    m = _mod16("en76t", "76_tour27_energie_bulle_v44.py")
    r, k, c = _result("tour27_energie_bulle"), _result("tour27_controles_apres_coup"), _result("tour27_controles")
    n = m.checks()
    assert n["hydrostatic_equation"] == pytest.approx([1] * 4, abs=1e-4) and n["counts"] == {"sparc": 175, "ellipticals": 22, "clusters": 12}
    for x in ("density_vs_finite_differences", "negative_disc_edge_over_expected", "point_mass_phantom_ratio", "sun_net_mass_over_flux", "pair_net_mass_over_flux", "pair_convergence"):
        assert n[x] == pytest.approx(1, abs=2e-3) and c[x] == pytest.approx(n[x]), x
    A, a = r["A"], m.part_a()
    for x in ("official", "critical_k", "constant_epsilon", "controls", "sparc_vs_clusters", "case", "k_for_90_percent_sparc"):
        _same(a[x], A[x], x)
    assert A["case"] == 3 and A["official"]["trivial"] and A["official"]["score"] == pytest.approx(2 / 3)                                # the best score is the one of "everything in phi = 0"
    b = m.pair(500.0)
    assert b["negative"] == pytest.approx(r["B"]["pairs"]["500.0"]["isolated"]["negative"]) and -0.1 < b["negative"] < -0.07
    assert m.pair(500.0)["negative"] / m.pair(250.0)["negative"] == pytest.approx(2, rel=0.03)                                          # deep limit: proportional to the separation
    M2 = (6e10, 6e10)
    q = m.flux_mass(3e4, M2, ((0, 0, -50.0), (0, 0, 50.0)), (0, 0, 0)) / (2 * m.flux_mass(3e4, (6e10,), ((0, 0, 0),), (0, 0, 0)))
    assert q == pytest.approx(1 / np.sqrt(2), abs=0.01)                                                                                 # one and one make 1.41
    one = k["one_plus_one"]
    assert all(0.70 < one[d]["isolated"]["mass_ratio"]["3"] < 0.74 for d in one) and k["rule_at_test_radius"]["sparc_vs_clusters"]["score"] > 0.95
    t = NOTES.text()
    t = t[t.index("## 57. Tour 27"):]
    pc = lambda v: f"{100 * v:.0f}"  # noqa: E731
    fr = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")  # noqa: E731
    for x in (A["official"], A["at_k"]["gemini_18"], A["at_k"]["sparc_90"]):
        assert f"| {pc(x['sparc_phi1'])} % | {pc(x['elliptical_phi0'])} % | {pc(x['cluster_phi0'])} % | {pc(x['score'])} % |" in t
    for d in one:
        assert f"| {d} kpc | " + " | ".join(fr(one[d][e]["mass_ratio"]["3"]) for e in ("isolated", "field_0.01", "field_0.03")) + " |" in t
    assert f"+{fr(r['B']['sun_without_filter']['positive_msun_1pc'])} M☉" in t and "Milgrom" in NOTES.text()
