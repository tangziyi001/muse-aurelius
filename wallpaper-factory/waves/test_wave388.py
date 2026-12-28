import json
from pathlib import Path
HERE = Path(__file__).parent
def test_quota():
    cells = json.loads((HERE/"cells388.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20 and max(c.values())<=8, c  # single sub-cell <=40%
    assert c["FB-veg"]==8 and c["FB-arch-A"]==8 and c["FB-arch-B"]==4
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped, quota 0
    prompts = json.loads((HERE/"gen-prompts388.json").read_text())
    assert len(prompts)==20
def test_arch_neutral_and_tension():
    prompts = json.loads((HERE/"gen-prompts388.json").read_text())
    cells = json.loads((HERE/"cells388.json").read_text())
    for i in range(9,21):
        p = prompts[f"x388-c{i:02d}"]
        assert "NO sunbeams" in p and "NO mirror-like reflection" in p and "NO strong backlight" in p, i
        assert "TENSION LEVER" in p and cells[f"x388-c{i:02d}"]["tension"], i
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave388.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x388-c01","x388-c03","x388-c04","x388-c14","x388-c17","x388-c18","x388-c19"], elig
    pv = json.loads((HERE/"panel-validity-wave388.json").read_text())
    assert pv["valid"] is True
    assert all(x["arbitration"]["triggered"] is False for x in v.values())
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave388.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave388.json").read_text())
    assert bv["valid"] is True
    v = json.loads((HERE/"blind388/verdict388.json").read_text())
    dp = [k for k,x in v.items() if k.endswith("::double_pass") and x]
    assert dp==[], dp  # wave388: zero double PASS, all 7 die margin only
    assert v["r1/x388-c01"]["margin"]==0.42 and v["r1/x388-c01"]["votes"]==2
    assert all(v[f"r1/{c}"]["votes"]==2 for c in ("x388-c01","x388-c03","x388-c04","x388-c14","x388-c17","x388-c18","x388-c19"))
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==7, finals  # +0 this wave, pool stays 7/10
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
