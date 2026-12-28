"""holdout-canyon-run 结算断言：赛件完整、面板有效先于 verdict、
逐张结算 tally、去重、history 新史、对比板、总表回写。
直跑：python3 test_holdout_canyon_run.py（本环境无 pytest，如实披露）。"""
import csv, json, os
BASE = os.path.expanduser("~/workspace")
SESS = os.path.join(BASE, "instagram-setup/wallpaper-art/factory/2026-12-29-holdout-canyon")
FINALS = os.path.join(BASE, "instagram-setup/wallpaper-art/champion-pools/canyon")
TAGS = ["364-c15","373-c13","376-c07","379-c08","382-c11","386-c13",
        "387-c18","392-c03","392-c09","393-c08","393-c19"]
NEW_IDS = ["68a71550000000001d02a9f2","69b2cd040000000015021258",
           "6911c30000000000050124ae","69ed91f70000000022028256"]
USED_IDS = ["68cf256400000000110159d6","6a8c546d000000002202c826",
            "69635cb6000000002103c1c1"]

def test_finals_11():
    fs = [f for f in os.listdir(FINALS) if f.startswith("final_canyon_wave")]
    assert len(fs) == 11
    for t in TAGS: assert any(t in f for f in fs), t

def test_dedup_new_ids_disjoint():
    assert not set(NEW_IDS) & set(USED_IDS)
    src = open(os.path.join(BASE, "instagram-setup/wallpaper-art/factory/blind-test/refs-2026-12-29-canyon-holdout/SOURCES.md")).read()
    for i in NEW_IDS: assert i in src, i

def test_judge_files_complete():
    for n in (1,2,3):
        d = json.load(open(os.path.join(SESS, f"blind-holdout/judge{n}.json")))
        assert set(d) == {"r1","swap"}
        for rnd in d:
            assert len(d[rnd]) == 11
            for s in d[rnd].values():
                assert len(s["scores"]) == 5 and s["vote"] in s["scores"]
                for sc in s["scores"].values():
                    assert len(sc) == 6

def test_panel_valid_before_verdict():
    rec = json.load(open(os.path.join(SESS, "blind-panel-validity-holdout.json")))
    assert rec["valid"] and rec["mode"] == "accumulation"
    assert rec["n_head_readings"] == 264 and 6.5 <= rec["head_ai_median"] <= 9.8
    assert rec["head_ai_median"] == 9.25

def test_verdict_tally_zero_pass():
    v = json.load(open(os.path.join(SESS, "blind-holdout/verdict-holdout.json")))
    dp = [t for t in TAGS if v[f"h{t}::double_pass"]]
    assert dp == [], dp
    exp_margin = {"393-c19":0.47,"392-c03":0.42,"364-c15":0.39,"392-c09":0.38,
                  "373-c13":0.37,"379-c08":0.37,"376-c07":0.36,"382-c11":0.29,
                  "387-c18":0.23,"393-c08":0.17,"386-c13":-0.22}
    for t, m in exp_margin.items():
        r = v[f"r1/h{t}"]
        assert r["margin"] == m and r["best_head_overall"] == 8.4, (t, r)
        assert all(r["cand"][a] >= 7.0 for a in
                   ("composition","texture","ai","clock","light","premium"))
    gap_over = [t for t in TAGS if v[f"r1/h{t}"]["ai_gap"] > 1.0]
    assert len(gap_over) == 9, gap_over

def test_history_new_panel():
    h = json.load(open(os.path.join(BASE, "instagram-setup/wallpaper-art/blind-test/blind_panel_history.json")))
    rec = [p for p in h["panels"] if p["panel_id"] == "canyon-holdout"]
    assert len(rec) == 1 and rec[0]["per_head_median"] == {"H1":9.2,"H2":9.3,"H3":9.3,"H4":9.2}

def test_board_exists():
    p = os.path.join(BASE, "wallpaper-factory/waves/board-holdout-canyon-top-vs-heads.jpg")
    assert os.path.getsize(p) > 100_000

def test_tracker_writeback():
    rows = list(csv.reader(open(os.path.join(BASE, "goals/etsy-zenpixelwalls-30/files/zenpixelwalls-master-tracker.csv"))))
    assert len(rows) == 216, len(rows)  # header + 215
    hits = sum(1 for r in rows if any("holdout-canyon 复测" in c for c in r))
    assert hits == 11, hits

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns: fn(); print("PASS", fn.__name__)
    print(f"{len(fns)}/{len(fns)} passed")
