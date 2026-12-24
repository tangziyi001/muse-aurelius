import pytest

from section_cleanup import TARGETS, PROTECTED, plan_deletions


def live_sections(**overrides):
    secs = [{"title": t, "shop_section_id": sid, "active_listing_count": 0}
            for t, (sid, _m) in TARGETS.items()]
    secs += [{"title": t, "shop_section_id": sid, "active_listing_count": n}
             for t, sid in PROTECTED.items()
             for n in ([12] if t == "Realistic" else [1] if t == "Illustration" else [0])]
    for title, changes in overrides.items():
        for s in secs:
            if s["title"] == title:
                s.update(changes)
    return secs


def test_happy_path_plans_all_11_and_never_protected():
    plan = plan_deletions(live_sections())
    assert len(plan) == 11
    planned_ids = {sid for _t, sid in plan}
    assert planned_ids.isdisjoint(PROTECTED.values())


def test_missing_section_refused():
    secs = [s for s in live_sections() if s["title"] != "Gradient Wallpapers"]
    with pytest.raises(ValueError, match="Gradient Wallpapers"):
        plan_deletions(secs)


def test_id_mismatch_refused():
    secs = live_sections(**{"Botanical Boho": {"shop_section_id": 99999999}})
    with pytest.raises(ValueError, match="id mismatch"):
        plan_deletions(secs)


def test_active_listings_refused():
    secs = live_sections(**{"Dark Moody Wallpapers": {"active_listing_count": 2}})
    with pytest.raises(ValueError, match="active listings"):
        plan_deletions(secs)


def test_renamed_section_not_matched_by_id_alone():
    # A section renamed away from its expected title must not be deleted
    # just because the id matches some other target.
    secs = live_sections(**{"Christmas & Winter": {"title": "Holiday 2026"}})
    with pytest.raises(ValueError, match="Christmas & Winter"):
        plan_deletions(secs)
