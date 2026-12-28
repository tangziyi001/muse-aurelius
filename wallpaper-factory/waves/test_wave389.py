import json
from pathlib import Path
HERE = Path(__file__).parent
def test_quota():
    cells = json.loads((HERE/"cells389.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20 and max(c.values())<=8, c  # single sub-cell <=40%
    assert c["FB-veg"]==8 and c["FB-arch-A"]==8 and c["FB-arch-B"]==4
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped, quota 0
    prompts = json.loads((HERE/"gen-prompts389.json").read_text())
    assert len(prompts)==20
def test_neutral_tension_light():
    prompts = json.loads((HERE/"gen-prompts389.json").read_text())
    cells = json.loads((HERE/"cells389.json").read_text())
    for i in range(1,21):
        k=f"x389-c{i:02d}"; p=prompts[k]
        assert "NO sunbeams" in p and "NO mirror-like reflection" in p and "NO strong backlight" in p and "NO glowing light under" in p, k
        assert "LIGHT LEVER" in p and cells[k]["light"], k  # light-texture lever per image
        assert "scale contrast" not in p.lower(), k  # scale-contrast sub-type stopped
    for i in range(9,21):
        k=f"x389-c{i:02d}"
        assert "TENSION LEVER" in prompts[k] and cells[k]["tension"], k
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave389.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x389-c02","x389-c07","x389-c08","x389-c09","x389-c12","x389-c13","x389-c14","x389-c17","x389-c19","x389-c20"], elig
    pv = json.loads((HERE/"panel-validity-wave389.json").read_text())
    assert pv["valid"] is True
    arb = v["x389-c17"]["arbitration"]
    assert arb["triggered"] is True and arb["axis"]=="sky_balance" and arb["median"]==7.8 and arb["axis_pass"] is True
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave389.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave389.json").read_text())
    assert bv["valid"] is True and bv["per_head_median"]=={"H1":7.8,"H2":9.2,"H3":9.1,"H4":9.0}
    v = json.loads((HERE/"blind389/verdict389.json").read_text())
    dp = [k for k,x in v.items() if k.endswith("::double_pass") and x]
    assert dp==[], dp  # wave389: zero double PASS, all 10 die margin
    assert v["r1/x389-c20"]["margin"]==0.46 and v["r1/x389-c20"]["votes"]==3
    assert v["r1/x389-c19"]["margin"]==0.40
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==7, finals  # +0 this wave, pool stays 7/10
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
