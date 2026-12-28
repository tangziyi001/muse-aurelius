"""wave391 blind-review settlement assertions (direct-run, no pytest)."""
import json
from pathlib import Path

HERE = Path.home() / "workspace/instagram-setup/wallpaper-art/factory/2026-12-26-wave391"
WAVES = Path.home() / "workspace/wallpaper-factory/waves"
ENTRANTS = ["x391-c04", "x391-c06", "x391-c07", "x391-c08", "x391-c09",
            "x391-c11", "x391-c12", "x391-c13", "x391-c17", "x391-c19"]


def test_three_independent_judges():
    judges = [json.loads((HERE / f"blind391-review/judge{i}.json").read_text())
              for i in (1, 2, 3)]
    for j in judges:
        for rnd in ("r1", "swap"):
            assert sorted(j[rnd]) == ENTRANTS, sorted(j[rnd])
            for s in j[rnd].values():
                assert len(s["scores"]) == 5 and s["vote"] in s["scores"]
    # independence: the three panels are not copies of each other
    assert judges[0] != judges[1] and judges[1] != judges[2] and judges[0] != judges[2]


def test_panel_valid_before_verdict():
    rec = json.loads((HERE / "blind-panel-validity-wave391-review.json").read_text())
    assert rec["valid"] is True and rec["triggers"] == []
    assert rec["per_head_median"] == {"H1": 7.2, "H2": 9.2, "H3": 9.2, "H4": 9.1}
    assert all(v is None for v in rec["per_head_out"].values())


def test_review_double_pass_zero_maintains():
    new = json.loads((HERE / "blind391-review/verdict391-review.json").read_text())
    old = json.loads((HERE / "blind391/verdict391.json").read_text())
    assert not any(v for k, v in new.items() if "::double_pass" in k)
    assert not any(v for k, v in old.items() if "::double_pass" in k)
    for name in ENTRANTS:
        n, o = new[f"r1/{name}"], old[f"r1/{name}"]
        assert n["pass"] is False and o["pass"] is False
        assert n["margin"] < 0.5  # margin gate 0.50 unchanged, all fail it
        assert n["cand"]["light"] < 7.0  # review adds light-floor death
    best = max(new[f"r1/{n}"]["margin"] for n in ENTRANTS)
    assert best == 0.22 and new["r1/x391-c08"]["margin"] == 0.22


def test_history_recorded_review_panel():
    hist = json.loads((Path.home() / "workspace/instagram-setup/wallpaper-art/"
                      "blind-test/blind_panel_history.json").read_text())
    ids = [p["panel_id"] for p in hist["panels"]]
    assert "canyon-391-fb-review" in ids and "canyon-391-fb" in ids


def test_no_pool_side_effects():
    finals = list((Path.home() / "workspace/instagram-setup/wallpaper-art/"
                   "champion-pools/canyon").glob("*.jpg"))
    assert len(finals) == 7  # maintain-0: finals untouched


def test_report_exists():
    assert (WAVES / "wave-2026-12-26-391-review.md").exists()


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"{len(fns)}/{len(fns)} direct-run passed (no pytest in this env)")
