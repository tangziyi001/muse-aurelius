#!/usr/bin/env python3
"""One-off migration (2026-12-26): append hashtag tails to queued pins.

Applies the Pinterest head-pin third form (scene + full-pack CTA + 4-8
topic hashtags) to every UNPOSTED queue item: all of
``pin_queue_pending.json`` plus the matching copies in
``pin_queue_batch1.json``. Posted packs' items are never touched.

Durability: descriptions are finished text stored in the queue files,
and ``build_pin_queue.load_existing_descriptions`` preserves them
verbatim across rebuilds (pending wins over batch1), so this migration
survives rebuilds. Items in ``pin_queue_subject_hold.json`` are not in
the pending queue and stay untouched.

Backups of both files are written before any change. Idempotent: items
whose description already ends with >=4 hashtags are skipped.
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pin_queue as q

PROMO_DIR = q.DEFAULT_PROMO_DIR
BACKUP_DIR = os.path.expanduser(
    "~/workspace/goals/etsy-zenpixelwalls-30/hidden_files/"
    "pin-queue-backup-hashtags-2026-12-26")


def design_name_from_title(title):
    """'Snowy Lake and Pines iPhone Wallpaper | ...' -> design name."""
    return (title or "").split(" iPhone Wallpaper")[0].strip()


def migrate_item(item):
    """Return the item's new description, or None if no change needed."""
    new = q.append_hashtag_tail(
        item.get("description") or "", item.get("source_pack"),
        design_name_from_title(item.get("title")))
    return None if new == (item.get("description") or "") else new


def migrate(promo_dir=PROMO_DIR, backup_dir=BACKUP_DIR):
    pending_path = os.path.join(promo_dir, "pin_queue_pending.json")
    batch_path = os.path.join(promo_dir, "pin_queue_batch1.json")
    with open(pending_path, encoding="utf-8") as f:
        pending = json.load(f)
    with open(batch_path, encoding="utf-8") as f:
        batch = json.load(f)

    os.makedirs(backup_dir, exist_ok=True)
    for path in (pending_path, batch_path):
        shutil.copy2(path, os.path.join(
            backup_dir, os.path.basename(path)))

    changed_pending = {}
    for item in pending:
        new = migrate_item(item)
        if new is not None:
            item["description"] = new
            changed_pending[q.description_identity(item)] = new

    changed_batch = 0
    for item in batch:
        new = changed_pending.get(q.description_identity(item))
        if new is not None and item.get("description") != new:
            item["description"] = new
            changed_batch += 1

    q._write_json(pending_path, pending)
    q._write_json(batch_path, batch)
    return {
        "pending_total": len(pending),
        "pending_changed": len(changed_pending),
        "batch_synced": changed_batch,
        "backup_dir": backup_dir,
    }


if __name__ == "__main__":
    print(json.dumps(migrate(), indent=1))
