"""Content snapshots for app saves and explicitly recorded backend edits."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import uuid

APP = Path(__file__).resolve().parent
HISTORY = APP / "revision_history"

def revision_token(payload):
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def record_revision(path, reason):
    path = Path(path).resolve()
    relative = path.relative_to(APP)
    payload = json.loads(path.read_text(encoding="utf-8"))
    digest = revision_token(payload)
    folder = HISTORY / relative.parent / relative.stem
    folder.mkdir(parents=True, exist_ok=True)
    entries = sorted(folder.glob("*.json"))
    previous = json.loads(entries[-1].read_text()) if entries else None
    if previous and previous["sha256"] == digest:
        return
    now = datetime.now(timezone.utc)
    entry = {"path": str(relative), "recorded_at": now.isoformat(),
             "reason": reason, "sha256": digest,
             "parent": entries[-1].name if entries else None, "content": payload}
    name = now.strftime("%Y%m%dT%H%M%S.%fZ") + "_" + uuid.uuid4().hex + ".json"
    with (folder / name).open("x", encoding="utf-8") as handle:
        json.dump(entry, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reason", required=True)
    args = parser.parse_args()
    for directory in ("comparison_drafts", "comparison_drafts_opus55", "comparison_proposals", "comparison_proposals_opus55", "comparison_first_pass", "comparison_first_pass_opus55", "comparison_notes"):
        for path in sorted((APP / directory).rglob("*.json")):
            record_revision(path, args.reason)
