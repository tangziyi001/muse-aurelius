import json
from pathlib import Path
HERE = Path(__file__).parent
def test_quota():
    cells = json.loads((HERE/"cells390.json").read_text())
    from collections import Counter
    c = Counter(v["sub"] for v in cells.values())
    assert len(cells)==20 and max(c.values())<=9, c
    assert c["FB-arch-A"]==9 and c["FB-arch-B"]==5 and c["FB-veg"]==6
    assert all(v["form"]=="FB" for v in cells.values())  # FA/FC stopped
    prompts = json.loads((HERE/"gen-prompts390.json").read_text())
    assert len(prompts)==20
def test_neutral_tension_light():
    prompts = json.loads((HERE/"gen-prompts390.json").read_text())
    cells = json.loads((HERE/"cells390.json").read_text())
    for i in range(1,21):
        k=f"x390-c{i:02d}"; p=prompts[k]
        assert "NO sunbeams" in p and "NO mirror-like reflection" in p and "NO strong backlight" in p and "NO glowing light under" in p, k
        assert "LIGHT LEVER" in p and cells[k]["light"], k
        assert "mist" not in cells[k]["light"].lower(), k  # mist levers stopped
        assert "scale contrast" not in p.lower(), k
    for i in range(7,21):
        k=f"x390-c{i:02d}"
        assert "TENSION LEVER" in prompts[k] and cells[k]["tension"], k
def test_prescreen_settle():
    v = json.loads((HERE/"prescreen-verdict-wave390.json").read_text())
    elig = sorted(k for k,x in v.items() if x["race_eligible"])
    assert elig==["x390-c01","x390-c03","x390-c05","x390-c15","x390-c18"], elig
    pv = json.loads((HERE/"panel-validity-wave390.json").read_text())
    assert pv["valid"] is True
    arb = v["x390-c19"]["arbitration"]
    assert arb["triggered"] is True and arb["axis"]=="sky_balance" and arb["median"]==7.2 and arb["axis_pass"] is True
def test_brightening_retired():
    hc = json.loads((HERE/"head-calibration-wave390.json").read_text())
    assert all(not x["variant_produced"] for x in hc["candidates_vs_head_median"].values())
    assert hc["groups"]["fb"]["head_median"]==82.2
def test_blind_settle():
    bv = json.loads((HERE/"blind-panel-validity-wave390.json").read_text())
    assert bv["valid"] is True and bv["per_head_median"]=={"H1":7.2,"H2":9.3,"H3":9.2,"H4":9.1}
    v = json.loads((HERE/"blind390/verdict390.json").read_text())
    dp = [k for k,x in v.items() if k.endswith("::double_pass") and x]
    assert dp==[], dp  # wave390: zero double PASS, all 5 die margin
    assert v["r1/x390-c15"]["margin"]==0.44 and v["r1/x390-c15"]["votes"]==3
    assert v["r1/x390-c05"]["margin"]==0.36
def test_pool_landing():
    finals = sorted((Path.home()/"workspace/instagram-setup/wallpaper-art/champion-pools/canyon").glob("final_canyon_*.jpg"))
    assert len(finals)==7, finals  # +0 this wave, pool stays 7/10
if __name__=="__main__":
    for name,fn in sorted(list(globals().items())):
        if name.startswith("test_"): fn(); print("PASS",name)
