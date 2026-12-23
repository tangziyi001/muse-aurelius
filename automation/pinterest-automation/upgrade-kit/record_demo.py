#!/usr/bin/env python3
"""Recordable Trial/Sandbox API demonstration for Pinterest Standard review.

This script intentionally bypasses post_pins.py's Standard-access gate because
its purpose is to demonstrate API use while the app is still on Trial. Trial
entities are sandbox-visible only. It creates one board and up to three pins
from the live-listing queue, then reads one pin back.

Safety:
- Requires PINTEREST_DEMO_CONFIRM=TRIAL_SANDBOX in the environment.
- Requires existing App ID/Secret env + OAuth tokens.
- Never prints credentials or token values.
- Records created demo pin IDs in demo_posted.json so reruns do not duplicate.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config  # noqa: E402
from client import PinterestClient, PinterestError  # noqa: E402
from post_pins import DEFAULT_BOARD, DEFAULT_QUEUE, load_queue  # noqa: E402

DEMO_POSTED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo_posted.json")


def main():
    if os.environ.get("PINTEREST_DEMO_CONFIRM") != "TRIAL_SANDBOX":
        print("Refusing to run: set PINTEREST_DEMO_CONFIRM=TRIAL_SANDBOX")
        return 2
    if config.load_tokens() is None:
        print("No OAuth tokens yet; complete the one-time OAuth flow first.")
        return 2

    queue = load_queue(DEFAULT_QUEUE)
    posted = {}
    if os.path.exists(DEMO_POSTED):
        posted = json.load(open(DEMO_POSTED, encoding="utf-8"))
    todo = [q for q in queue if q["listing_key"] not in posted][:3]

    client = PinterestClient()
    print("Step 1: list boards through Pinterest API v5")
    boards = client.list_boards().get("items", [])
    print(f"Boards returned: {len(boards)}")

    print("Step 2: ensure the ZenPixelWalls sandbox board")
    board = client.ensure_board(
        DEFAULT_BOARD,
        "Calm, pixel-perfect phone wallpapers — instant download on Etsy.")
    print(f"Board ready: {board.get('name')} ({board.get('id')})")

    print("Step 3: create up to three sandbox pins from the live-listing queue")
    for item in todo:
        pin = client.create_pin(
            board_id=board["id"],
            image_path=item["image_path"],
            title=item["title"],
            description=item["description"],
            link=item["link"],
            alt_text=item.get("alt_text", ""),
        )
        posted[item["listing_key"]] = {
            "pin_id": pin.get("id"),
            "listing_id": item["listing_id"],
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "sandbox": True,
        }
        with open(DEMO_POSTED, "w", encoding="utf-8") as f:
            json.dump(posted, f, indent=1)
        print(f"Created sandbox pin for {item['listing_key']}: {pin.get('id')}")
        time.sleep(5)

    if todo:
        print("Step 4: read the last created pin back through the API")
        last_key = todo[-1]["listing_key"]
        pin = client.get_pin(posted[last_key]["pin_id"])
        print(f"Read-back OK: {pin.get('id')} on board {pin.get('board_id')}")
    else:
        print("Demo pins already exist; no duplicate pins created.")
    print("Demo complete. Credentials and token values were not printed.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PinterestError as exc:
        print(f"Pinterest API error: {exc}")
        raise SystemExit(1)
