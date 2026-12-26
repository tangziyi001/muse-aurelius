import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build_pin_queue as q


class BuildPinQueueTests(unittest.TestCase):
    def test_extract_listing_urls_uses_latest_snapshot(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "etsy_2026-01-01.jsonl")
            records = [
                {"type": "snapshot", "listings": [
                    {"listing_id": 4646256549,
                     "url": "https://www.etsy.com/listing/4646256549/old"}]},
                {"type": "snapshot", "listings": [
                    {"listing_id": 4646256549,
                     "url": "https://www.etsy.com/listing/4646256549/new"}]},
            ]
            with open(path, "w") as f:
                for record in records:
                    f.write(json.dumps(record) + "\n")
            urls = q.extract_listing_urls(td, [4646256549])
            self.assertTrue(urls[4646256549].endswith("/new"))

    def test_validate_queue_rejects_duplicate_and_mismatched_url(self):
        item = {
            "listing_key": "L23-01",
            "listing_id": 4646256549,
            "image_path": "/tmp/example.jpg",
            "title": "Example",
            "description": "Description",
            "link": "https://www.etsy.com/listing/4646256549/example",
            "alt_text": "Example",
            "board": "Zen Minimal Wallpapers",
        }
        self.assertTrue(q.validate_queue([item], require_files=False))
        with self.assertRaises(ValueError):
            q.validate_queue([item, item], require_files=False)
        bad = dict(item, link="https://www.etsy.com/listing/123/example")
        with self.assertRaises(ValueError):
            q.validate_queue([bad], require_files=False)

    def test_packs_cover_all_live_listings(self):
        # Regression (2026-12-24): wave reports claimed the pin queue grew
        # 40->70 while PACKS still held only L23-L25, so rebuilds silently
        # produced a 30-item queue missing every pack listed after L25.
        # Extended 2026-12-25: PACKS must cover all 13 live packs, and every
        # queue item must carry an explicit target board (the Zen Animal
        # board sat empty because items had no board assignment at all).
        # Extended again 2026-12-25 (S1): the innovation-line Surreal pack
        # joined as a 14th live pack with its own board.
        # Extended 2026-12-26 (L38): the Mist Forest pack went live that
        # morning and its items were hand-added to the on-disk queues
        # before PACKS knew it — a rebuild would have failed the live
        # reconcile (or dropped the pack). PACKS now covers all 16.
        expected = {"L23", "L24", "L25", "L27", "L28", "L29", "L30", "L31",
                    "L32", "L33", "L34", "L35", "L36", "L37", "L38", "S1"}
        self.assertEqual(set(q.PACKS), expected)
        ids = [cfg["listing_id"] for cfg in q.PACKS.values()]
        self.assertEqual(len(ids), len(set(ids)))
        for key, cfg in q.PACKS.items():
            self.assertEqual(len(cfg["designs"]), 10, key)
        urls = {cfg["listing_id"]:
                f"https://www.etsy.com/listing/{cfg['listing_id']}/x"
                for cfg in q.PACKS.values()}
        items = q.collect_pack_items("/nonexistent", urls)
        self.assertEqual(len(items), 160)
        boards = {"Zen Minimal Wallpapers", "Zen Animal Wallpapers",
                  "Zen Landscape Wallpapers", "Zen Surreal Wallpapers"}
        for item in items:
            self.assertIn(item["board"], boards, item["listing_key"])
        by_pack = {}
        for item in items:
            by_pack.setdefault(item["source_pack"], set()).add(item["board"])
        # Animal packs route to the animal board; L28 is landscapes, not
        # animals (2026-12-25 analytics-fix: brief's "l28 animal" was wrong).
        for pack in ("L24", "L27", "L29"):
            self.assertEqual(by_pack[pack], {"Zen Animal Wallpapers"}, pack)
        self.assertEqual(by_pack["L28"], {"Zen Landscape Wallpapers"})
        self.assertEqual(by_pack["L38"], {"Zen Landscape Wallpapers"})
        self.assertEqual(by_pack["L23"], {"Zen Minimal Wallpapers"})
        self.assertEqual(by_pack["L31"], {"Zen Minimal Wallpapers"})
        self.assertEqual(by_pack["S1"], {"Zen Surreal Wallpapers"})
        self.assertEqual(by_pack["L37"], {"Zen Landscape Wallpapers"})
        per_pack = {}
        for item in items:
            per_pack[item["source_pack"]] = per_pack.get(item["source_pack"], 0) + 1
            self.assertIn(f"/listing/{item['listing_id']}/", item["link"])
        self.assertEqual(per_pack, {key: 10 for key in expected})

    def _live_urls(self, ids=None):
        if ids is None:
            ids = [cfg["listing_id"] for cfg in q.PACKS.values()]
        return {lid: f"https://www.etsy.com/listing/{lid}/x" for lid in ids}

    def test_reconcile_accepts_exact_live_set(self):
        urls = q.reconcile_packs_with_live(self._live_urls())
        self.assertEqual(len(urls), 16)

    def test_reconcile_fails_loudly_when_pack_missing_from_live(self):
        # Regression (2026-12-25): a stale stats snapshot showing only 13
        # active listings silently excluded the live S1 Surreal pack from
        # the pin queue. Reconciliation against the live set must raise,
        # never silently drop a pack.
        s1_id = q.PACKS["S1"]["listing_id"]
        live = self._live_urls()
        del live[s1_id]
        with self.assertRaises(ValueError) as ctx:
            q.reconcile_packs_with_live(live)
        self.assertIn("S1", str(ctx.exception))

    def test_reconcile_fails_when_live_listing_has_no_pack(self):
        live = self._live_urls()
        live[9999999999] = "https://www.etsy.com/listing/9999999999/x"
        with self.assertRaises(ValueError):
            q.reconcile_packs_with_live(live)

    def test_fetch_live_active_listings_pages_and_maps_urls(self):
        class FakeClient:
            def __init__(self):
                self.calls = []

            def get_shop_id(self):
                return 123

            def get_shop_listings(self, shop_id, state=None, limit=100,
                                  offset=0):
                self.calls.append((state, limit, offset))
                if offset == 0:
                    results = [
                        {"listing_id": 1000 + i,
                         "url": f"https://www.etsy.com/listing/{1000 + i}/x"}
                        for i in range(100)
                    ]
                else:
                    results = [{"listing_id": 2000,
                                "url": "https://www.etsy.com/listing/2000/x"}]
                return {"results": results}

        client = FakeClient()
        urls = q.fetch_live_active_listings(client)
        self.assertEqual(len(urls), 101)
        self.assertEqual(urls[2000],
                         "https://www.etsy.com/listing/2000/x")
        self.assertTrue(all(c[0] == "active" for c in client.calls))
        self.assertEqual([c[2] for c in client.calls], [0, 100])

    def test_pending_queue_is_130_after_three_posted_packs(self):
        # Regression (2026-12-25): the day's run reported a 100-pin pending
        # list that omitted L37 entirely and excluded S1 on stale-snapshot
        # grounds. With L23/L24/L32 posted, pending must be the other
        # packs x 10 pins, S1 and L37 included, boards intact.
        # Extended 2026-12-26: L38 joined PACKS, so 13 packs x 10 = 130.
        urls = self._live_urls()
        items = q.collect_pack_items("/nonexistent", urls)
        pending = q.pending_items(items, {"L23", "L24", "L32"})
        self.assertEqual(len(pending), 130)
        by_pack = {}
        for item in pending:
            by_pack.setdefault(item["source_pack"], []).append(item)
        self.assertEqual(
            set(by_pack),
            {"L25", "L27", "L28", "L29", "L30", "L31", "L33", "L34",
             "L35", "L36", "L37", "L38", "S1"})
        self.assertTrue(all(len(v) == 10 for v in by_pack.values()))
        self.assertEqual({i["board"] for i in by_pack["S1"]},
                         {"Zen Surreal Wallpapers"})
        self.assertEqual({i["board"] for i in by_pack["L37"]},
                         {"Zen Landscape Wallpapers"})

    def test_titles_carry_iphone_wallpaper_core_term(self):
        # Regression (2026-12-25): Pinterest learning scan found the head
        # term is "iPhone Wallpaper" verbatim, while every queued title used
        # "Phone Wallpaper" and none contained "iPhone" at all. All pack
        # titles must carry the iPhone core term and stay within 100 chars.
        urls = self._live_urls()
        items = q.collect_pack_items("/nonexistent", urls)
        self.assertEqual(len(items), 160)
        for item in items:
            self.assertIn("iPhone Wallpaper", item["title"],
                          item["listing_key"])
            self.assertNotIn(
                " Phone Wallpaper",
                item["title"].replace("iPhone Wallpaper", ""),
                item["listing_key"])
            self.assertLessEqual(len(item["title"]), 100,
                                 item["listing_key"])

    def test_clean_title_truncates_on_word_boundary(self):
        # Regression (2026-12-26): L38's two longest design names push the
        # generated title past 100 chars; the old hard [:100] cut left it
        # ending mid-word ("...Lockscreen P"). Titles must stay <=100 and
        # end on a whole word.
        title = q._clean_title(
            "Originally, Not A Single Thing iPhone Wallpaper | "
            "Mist Forest Wallpapers | Misty Forest Lockscreen Pack")
        self.assertLessEqual(len(title), 100)
        self.assertTrue(title.endswith("Lockscreen"), title)
        short = q._clean_title("Short  Title")
        self.assertEqual(short, "Short Title")

    def test_humanize_image_name(self):
        self.assertEqual(
            q.humanize_image_name("champions_r3_landscape_lone-peak-sunrise.jpg"),
            "Landscape Lone Peak Sunrise",
        )


if __name__ == "__main__":
    unittest.main()
