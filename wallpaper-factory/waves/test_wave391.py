import json
from pathlib import Path
HERE = Path.home()/"workspace/instagram-setup/wallpaper-art/factory/2026-12-26-wave391"
def test_quota():
    cells = json.loads((HERE/"cells391.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20, c
    assert c["FB-arch-A"]==7 and c["FB-arch-B"]==5 and c["FB-veg"]==8, c
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped
    prompts = json.loads((HERE/"gen-prompts391.json").read_text())
    assert len(prompts)==20
def test_open_family_and_locks():
    prompts = json.loads((HERE/"gen-prompts391.json").read_text())
    cells = json.loads((HERE/"cells391.json").read_text())
    closed = ["throat", "slot approach", "fin silhouette", "fin-front", "alcove-mouth", "low ceiling", "pillar pair", "slot-top"]
    for i in range(1,21):
        k=f"x391-c{i:02d}"; p=prompts[k]
        assert "NO sunbeams" in p and "NO mirror-like reflection" in p and "NO strong backlight" in p and "NO glowing light under" in p, k
        assert "LIGHT LEVER" in p and cells[k]["light"], k
        assert "mist" not in cells[k]["light"].lower(), k
        assert "scale contrast" not in p.lower(), k
        assert "terraced" not in p.lower() and "rain pool" not in p.lower(), k
    for i in range(9,21):
        k=f"x391-c{i:02d}"
        assert "TENSION LEVER" in prompts[k] and cells[k]["tension"], k
        assert "open" in cells[k]["tension"].lower() or "wide" in cells[k]["tension"].lower() or "elevated" in cells[k]["tension"].lower(), k
        for bad in closed:
            assert bad not in cells[k]["tension"].lower(), (k,bad)
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave391.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x391-c04","x391-c06","x391-c07","x391-c08","x391-c09","x391-c11","x391-c12","x391-c13","x391-c17","x391-c19"], elig
    pv = json.loads((HERE/"panel-validity-wave391.json").read_text())
    assert pv["valid"] is True and pv["cal_median"]==9.2
    assert sum(1 for x in v.values() if x["subject_gate"])==20
    assert sum(1 for x in v.values() if x["sem_double"])==17
    assert sum(1 for x in v.values() if x["ai_gate"])==11
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave391.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave391.json").read_text())
    assert bv["valid"] is True and bv["per_head_median"]=={"H1":7.2,"H2":9.3,"H3":9.2,"H4":9.1}
    v = json.loads((HERE/"blind391/verdict391.json").read_text())
    dp = [k for k,x in v.items() if k.endswith("::double_pass") and x]
    assert dp==[], dp
    assert v["r1/x391-c17"]["margin"]==0.06 and v["r1/x391-c17"]["votes"]==3
    assert v["r1/x391-c19"]["margin"]==-0.09
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==7, finals  # +0 this wave, pool stays 7/10
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
