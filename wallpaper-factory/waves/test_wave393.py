import json
from pathlib import Path
HERE = Path.home()/"workspace/instagram-setup/wallpaper-art/factory/2026-12-26-wave393"
BAN = ["NO sunbeams", "NO god rays", "NO Tyndall light shafts",
       "NO mirror-like reflection", "NO strong backlight",
       "NO silhouettes against the sun", "NO glowing light under"]
def test_quota():
    cells = json.loads((HERE/"cells393.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20, c
    assert c["FB-arch-A"]==7 and c["FB-arch-B"]==5 and c["FB-veg"]==8, c
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped
    prompts = json.loads((HERE/"gen-prompts393.json").read_text())
    assert len(prompts)==20
def test_dawn_tilt():
    prompts = json.loads((HERE/"gen-prompts393.json").read_text())
    cells = json.loads((HERE/"cells393.json").read_text())
    from collections import Counter
    tods = Counter(v["tod"] for v in cells.values())
    assert tods["dawn"]>=15 and tods["dusk"]<=5, tods  # parent ruling: dawn >=75%
    assert tods=={"dawn":15,"dusk":5}, tods
    for i in range(1,21):
        k=f"x393-c{i:02d}"; p=prompts[k]
        assert "TIME-OF-DAY LIGHT CLAUSE" in p, k
        for b in BAN:
            assert b in p, (k,b)  # forbidden list verbatim in every prompt
        assert cells[k]["tod"] in ("dawn","dusk") and cells[k]["light_direction"], k
        assert cells[k]["tod"] in p.lower(), k
        assert "mist" not in cells[k]["light"].lower(), k
        assert "scale contrast" not in p.lower(), k
    closed = ["throat", "slot approach", "fin silhouette", "fin-front", "alcove-mouth", "low ceiling", "pillar pair", "slot-top"]
    for i in range(9,21):
        k=f"x393-c{i:02d}"
        assert "TENSION LEVER" in prompts[k] and cells[k]["tension"], k
        assert "view" in cells[k]["tension"].lower(), k
        for bad in closed:
            assert bad not in cells[k]["tension"].lower(), (k,bad)
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave393.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x393-c08","x393-c13","x393-c16","x393-c19"], elig
    pv = json.loads((HERE/"panel-validity-wave393.json").read_text())
    assert pv["valid"] is True and pv["cal_median"]==9.15
    assert sum(1 for x in v.values() if x["subject_gate"])==20
    assert sum(1 for x in v.values() if x["sem_double"])==19
    assert sum(1 for x in v.values() if x["ai_gate"])==5
    cells = json.loads((HERE/"cells393.json").read_text())
    assert all(cells[k]["tod"]=="dawn" for k in elig)  # dusk control: 0 eligible
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave393.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave393.json").read_text())
    assert bv["valid"] is True and bv["per_head_median"]=={"H1":7.3,"H2":9.2,"H3":9.2,"H4":9.1}
    v = json.loads((HERE/"blind393/verdict393.json").read_text())
    dp = sorted(k.split("::")[0] for k,x in v.items() if k.endswith("::double_pass") and x)
    assert dp==["x393-c08","x393-c19"], dp
    assert v["r1/x393-c08"]["margin"]==0.68 and v["r1/x393-c08"]["cand"]["light"]==8.67
    assert v["r1/x393-c19"]["margin"]==0.6 and v["r1/x393-c19"]["votes"]==3
    assert v["r1/x393-c13"]["margin"]==0.49  # near miss by 0.01
    lights=[v[f"r1/x393-c{i:02d}"]["cand"]["light"] for i in (8,13,16,19)]
    assert min(lights)>=8.67 and max(lights)<=8.93, lights
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==11, finals  # 9 + 2 this wave; pool full 10/10, holdout picks the pack 10
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
