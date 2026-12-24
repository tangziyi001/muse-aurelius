"""Delete the 11 legacy Etsy shop sections for ZenPixelWalls (2026-12-25).

User-confirmed cleanup: Etsy section deletion only unassigns listings,
it never deletes them. Safety rules:
- Match live sections by EXACT title AND expected shop_section_id.
- Refuse if any target is missing, has active listings, or collides with
  the protected new sections (Realistic / Illustration / Surreal).
- Record member (inactive) listing IDs before deleting; verify afterwards
  that every recorded listing still exists, inactive, section cleared.
"""
import json
import sys

SHOP_ID = 68131115

PROTECTED = {
    "Realistic": 62225487,
    "Illustration": 62225489,
    "Surreal": 62225491,
}

# title -> (expected shop_section_id, expected inactive member listing IDs)
# Source: etsy-sections-2026-12-25.md (verified 2026-12-25 reorganization).
TARGETS = {
    "Y2K Chrome Wallpapers": (60447638, [4579050273, 4579067138, 4579067526]),
    "Gradient Wallpapers": (60464041, [4579050669, 4579051433, 4579068400]),
    "Cream Korean Aesthetic": (60447640, [4579052787, 4579069690, 4579070012]),
    "Wabi-Sabi Ink Wash": (60464047, [4579049515, 4579049853, 4579050001, 4579053157]),
    "Dark Moody Wallpapers": (60447642, [4579069278, 4579069416, 4579069538]),
    "Botanical Boho": (60447646, [4579051827, 4579053411]),
    "Bauhaus Geometric": (60464051, [4579068788, 4579069134]),
    "Dark Living Beings": (60464053, [4579085569, 4579102814, 4579103244,
                                      4579103378, 4579103548, 4579103724, 4579130904]),
    "Oriental Ink Wash": (60464055, [4579086467, 4579086983, 4579103852,
                                     4579104152, 4579104312, 4579104614, 4579131164]),
    "Liquid Chrome Objects": (60464057, [4579087393, 4579087547, 4579087835,
                                         4579104744, 4579105134, 4579105428, 4579113617]),
    "Christmas & Winter": (61035483, [4599851177, 4599876044, 4646091307]),
}

# Active listings whose section assignment must survive untouched.
EXPECTED_ACTIVE = {lid: PROTECTED["Realistic"] for lid in [
    4646256549, 4646633781, 4646611784, 4647436371, 4647464162, 4647517202,
    4647540278, 4647688041, 4647752549, 4647775922, 4647836309, 4647897739]}
EXPECTED_ACTIVE[4647505300] = PROTECTED["Illustration"]


def plan_deletions(live_sections, targets=TARGETS, protected=PROTECTED):
    """Return [(title, section_id)] to delete, or raise ValueError.

    live_sections: iterable of dicts with title / shop_section_id /
    active_listing_count keys (Etsy getShopSections shape).
    """
    by_title = {s["title"]: s for s in live_sections}
    problems = []
    plan = []
    for title, (expected_id, _members) in targets.items():
        if title in protected:
            problems.append(f"target {title!r} collides with a protected section")
            continue
        live = by_title.get(title)
        if live is None:
            problems.append(f"target section not found live: {title!r}")
            continue
        if live["shop_section_id"] != expected_id:
            problems.append(
                f"id mismatch for {title!r}: live {live['shop_section_id']} "
                f"!= expected {expected_id}")
            continue
        if live["shop_section_id"] in protected.values():
            problems.append(f"target {title!r} resolves to a protected id")
            continue
        if live.get("active_listing_count", 0) != 0:
            problems.append(
                f"{title!r} has {live['active_listing_count']} active listings")
            continue
        plan.append((title, expected_id))
    if problems:
        raise ValueError("REFUSING TO DELETE: " + "; ".join(problems))
    return plan


def _results(resp):
    if isinstance(resp, dict):
        return resp.get("results", [])
    return resp


def fetch_all(client, state):
    out, offset = [], 0
    while True:
        page = _results(client.get_shop_listings(
            SHOP_ID, state=state, limit=100, offset=offset))
        out.extend(page)
        if len(page) < 100:
            return out
        offset += len(page)


def main(execute=False):
    sys.path.insert(0, "/home/hatch/workspace/etsy-automation")
    from client import EtsyClient
    client = EtsyClient()

    live_sections = _results(client.get_shop_sections(SHOP_ID))
    plan = plan_deletions(live_sections)
    print(f"plan OK: {len(plan)} sections to delete")

    inactive = fetch_all(client, "inactive")
    members_live = {}
    for title, sid in plan:
        members_live[title] = sorted(
            l["listing_id"] for l in inactive
            if l.get("shop_section_id") == sid)
    diffs = {}
    for title, (_sid, expected) in TARGETS.items():
        if members_live.get(title, []) != sorted(expected):
            diffs[title] = {"live": members_live.get(title, []),
                            "report": sorted(expected)}
    print(f"inactive members recorded; diffs vs report: {json.dumps(diffs)}")

    if not execute:
        print("DRY RUN — nothing deleted")
        return {"plan": plan, "members_live": members_live, "diffs": diffs}

    deleted = []
    for title, sid in plan:
        client.delete_shop_section(SHOP_ID, sid)
        deleted.append(title)
        print(f"deleted: {title} ({sid})")

    after = _results(client.get_shop_sections(SHOP_ID))
    after_map = {s["title"]: (s["shop_section_id"],
                              s.get("active_listing_count")) for s in after}
    print(f"sections after: {json.dumps(after_map)}")

    # Verify every recorded member listing still exists, inactive, unsectioned.
    all_members = sorted({lid for ids in members_live.values() for lid in ids})
    member_check = {}
    for lid in all_members:
        try:
            l = client.get_listing(lid, includes=())
            member_check[lid] = {"state": l.get("state"),
                                 "shop_section_id": l.get("shop_section_id")}
        except Exception as e:  # noqa: BLE001 - record and report, never hide
            member_check[lid] = {"error": str(e)}
    bad = {k: v for k, v in member_check.items()
           if v.get("state") != "inactive" or v.get("shop_section_id")}
    print(f"member check: {len(member_check)} listings, bad: {json.dumps(bad)}")

    active = fetch_all(client, "active")
    active_map = {l["listing_id"]: l.get("shop_section_id") for l in active}
    active_bad = {lid: (active_map.get(lid), sid)
                  for lid, sid in EXPECTED_ACTIVE.items()
                  if active_map.get(lid) != sid}
    print(f"active check: {len(active_map)} active, mismatches: "
          f"{json.dumps(active_bad)}")

    result = {"deleted": deleted, "members_live": members_live,
              "diffs_vs_report": diffs, "sections_after": after_map,
              "member_check": member_check, "member_bad": bad,
              "active_map": active_map, "active_bad": active_bad}
    with open("/tmp/section_cleanup_result.json", "w") as f:
        json.dump(result, f, indent=1)
    return result


if __name__ == "__main__":
    main(execute="--execute" in sys.argv)
