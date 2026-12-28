import json
from pathlib import Path
HERE = Path.home()/"workspace/instagram-setup/wallpaper-art/factory/2026-12-26-wave392"
BAN = ["NO sunbeams", "NO god rays", "NO Tyndall light shafts",
       "NO mirror-like reflection", "NO strong backlight",
       "NO silhouettes against the sun", "NO glowing light under"]
def test_quota():
    cells = json.loads((HERE/"cells392.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20, c
    assert c["FB-arch-A"]==7 and c["FB-arch-B"]==5 and c["FB-veg"]==8, c
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped
    prompts = json.loads((HERE/"gen-prompts392.json").read_text())
    assert len(prompts)==20
def test_tod_light_per_image():
    prompts = json.loads((HERE/"gen-prompts392.json").read_text())
    cells = json.loads((HERE/"cells392.json").read_text())
    from collections import Counter
    tods = Counter(v["tod"] for v in cells.values())
    assert tods=={"dawn":10,"dusk":10}, tods
    for i in range(1,21):
        k=f"x392-c{i:02d}"; p=prompts[k]
        assert "TIME-OF-DAY LIGHT CLAUSE" in p, k
        for b in BAN:
            assert b in p, (k,b)  # forbidden list verbatim in every prompt
        assert cells[k]["tod"] in ("dawn","dusk") and cells[k]["light_direction"], k
        assert cells[k]["tod"] in p.lower(), k
        assert "mist" not in cells[k]["light"].lower(), k
        assert "scale contrast" not in p.lower(), k
        assert "terraced" not in p.lower() and "rain pool" not in p.lower(), k
    closed = ["throat", "slot approach", "fin silhouette", "fin-front", "alcove-mouth", "low ceiling", "pillar pair", "slot-top"]
    for i in range(9,21):
        k=f"x392-c{i:02d}"
        assert "TENSION LEVER" in prompts[k] and cells[k]["tension"], k
        assert "view" in cells[k]["tension"].lower(), k  # named simple-open-family viewpoint per image
        for bad in closed:
            assert bad not in cells[k]["tension"].lower(), (k,bad)
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave392.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x392-c03","x392-c05","x392-c07","x392-c09","x392-c13","x392-c15","x392-c17","x392-c18"], elig
    pv = json.loads((HERE/"panel-validity-wave392.json").read_text())
    assert pv["valid"] is True and pv["cal_median"]==9.2
    assert sum(1 for x in v.values() if x["subject_gate"])==20
    assert sum(1 for x in v.values() if x["sem_double"])==20
    assert sum(1 for x in v.values() if x["ai_gate"])==8
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave392.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave392.json").read_text())
    assert bv["valid"] is True and bv["per_head_median"]=={"H1":7.8,"H2":9.3,"H3":9.2,"H4":9.1}
    v = json.loads((HERE/"blind392/verdict392.json").read_text())
    dp = sorted(k.split("::")[0] for k,x in v.items() if k.endswith("::double_pass") and x)
    assert dp==["x392-c03","x392-c09"], dp
    assert v["r1/x392-c03"]["margin"]==0.51 and v["r1/x392-c03"]["cand"]["light"]==8.8
    assert v["r1/x392-c09"]["margin"]==0.51 and v["r1/x392-c09"]["votes"]==3
    lights=[v[f"r1/x392-c{i:02d}"]["cand"]["light"] for i in (3,5,7,9,13,15,17,18)]
    assert min(lights)>=8.37 and max(lights)<=8.87, lights  # vs 391-review 6.20-6.73
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==9, finals  # +2 this wave, pool 9/10; stop-loss NOT triggered
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
