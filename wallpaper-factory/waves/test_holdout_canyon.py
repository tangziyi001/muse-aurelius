"""holdout-canyon 前置断言：finals 在盘、已用头部清单完整、新头部缺口如实。
直跑：python3 test_holdout_canyon.py（本环境无 pytest，如实披露）。"""
import json, os

BASE = os.path.expanduser("~/workspace")
FINALS_DIR = os.path.join(BASE, "instagram-setup/wallpaper-art/champion-pools/canyon")
DEDUP = os.path.join(BASE, "wallpaper-factory/waves/holdout-canyon-heads-dedup-2026-12-29.json")
EXPECTED = ["364-c15", "373-c13", "376-c07", "379-c08", "382-c11", "386-c13",
            "387-c18", "392-c03", "392-c09", "393-c08", "393-c19"]

def test_finals_all_on_disk():
    files = os.listdir(FINALS_DIR)
    for tag in EXPECTED:
        assert any(tag in f for f in files), f"missing final {tag}"
    finals = [f for f in files if f.startswith("final_canyon_wave")]
    assert len(finals) == 11, f"expected 11 finals, got {len(finals)}"

def test_used_groups_cover_12_images():
    d = json.load(open(DEDUP))
    total = sum(len(g["images"]) for g in d["used_head_groups"].values())
    assert total == 12, total
    assert d["used_head_groups"]["canyon-fb"]["rejected"][0]["note_id"] == "69635cb6000000002103c1c1"

def test_gap_is_honest():
    d = json.load(open(DEDUP))
    assert d["new_heads_secured"] == 0 and d["new_heads_required"] == 4 and d["gap"] == 4
    assert d["unused_canyon_heads_on_disk"] == 0

def test_no_settlement_claimed():
    d = json.load(open(DEDUP))
    assert "BLOCKED" in d["verdict"]

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print(f"PASS {name}")
    print("4/4 passed")
