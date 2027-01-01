#!/usr/bin/env python3
"""One-off migration (2027-01-01): land the Save call-to-action everywhere.

The four-part description template (scene sentence + Save call + full-pack
CTA + hashtag tail) was formalized by the 2026-12-28 evening Pinterest
learning session and applied to ``pin_queue_pending.json`` on 2026-12-30
(backup: pin_queue_pending_pre-save-cta-2026-12-30.json) — but the
matching copies in ``pin_queue_batch1.json`` were never synced, and
``build_pin_queue.build_fresh_description`` never learned the sentence.
batch1 matters: it is ``post_pins.py``'s DEFAULT_QUEUE and a preserve
source for rebuilds. This migration applies
``build_pin_queue.insert_save_cta`` to every pending item in BOTH files
(pending is already compliant, so it is a no-op there; batch1 gets all
70), after writing backups of both files. Posted packs' items are never
touched: only identities present in the pending queue are migrated.
Idempotent: items already carrying a Save sentence are skipped.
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
    "pin-queue-backup-save-cta-2027-01-01")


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

    pending_ids = {q.description_identity(item) for item in pending}

    changed_pending = 0
    for item in pending:
        new = q.insert_save_cta(item.get("description") or "")
        if new != item.get("description"):
            item["description"] = new
            changed_pending += 1

    changed_batch = 0
    for item in batch:
        if q.description_identity(item) not in pending_ids:
            continue
        new = q.insert_save_cta(item.get("description") or "")
        if new != item.get("description"):
            item["description"] = new
            changed_batch += 1

    q._write_json(pending_path, pending)
    q._write_json(batch_path, batch)
    return {
        "pending_total": len(pending),
        "pending_changed": changed_pending,
        "batch_pending_subset_changed": changed_batch,
        "backup_dir": backup_dir,
    }


if __name__ == "__main__":
    print(json.dumps(migrate(), indent=1))
