# Board and Queue Plan

## Board

- **Name:** ZenPixelWalls | Phone Wallpapers
- **Description:** Calm, pixel-perfect phone wallpapers — instant download on Etsy.
- **Privacy:** Public after Standard approval. Trial board/Pins remain sandbox-visible only.

## Queues

### Production queue — ready

`~/workspace/pinterest-promo/pin_queue_batch1.json`

- 30 Pins: 10 exact product images from each live pack:
  - L23 Zen Minimal → Etsy listing 4646256549
  - L24 Zen Animals → Etsy listing 4646633781
  - L25 Zen Landscapes → Etsy listing 4646611784
- URLs were extracted from the Etsy API `url` field in the 2026-12-22/23 stats snapshots.
- Regenerate with `python3 ~/workspace/pinterest-automation/build_pin_queue.py`.
- Audit with `python3 ~/workspace/pinterest-automation/post_pins.py --dry-run --count 3`.

### Champion-pool staged queue — HOLD

`~/workspace/pinterest-promo/pin_queue_champions_hold.json`

- 45 champion-pool images mapped to the nearest live category pack for later use.
- **Do not post yet:** these images are not currently contents of the linked live packs. Release an item only after that exact image is added to a live listing or a live listing is created for its completed pack.
- `post_pins.py` rejects queue items whose `asset_status` is not `in_listing` as a guardrail.

## Cadence and measurement

- Standard go-live: three Pins/day from the production queue.
- Record Pin ID, listing ID and timestamp in `posted_pins.json`.
- Pull impressions, saves and outbound clicks through `analytics.py` after Pins exist.
- Judge Pinterest by outbound clicks and Etsy orders, not impressions alone.
