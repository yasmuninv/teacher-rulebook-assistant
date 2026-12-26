"""Write manifest.jsonl: one line for each file that was downloaded from Udir."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

LANDING = Path("data/landing/grep")


def describe(path):
    content = path.read_bytes()
    saved_at = datetime.fromtimestamp(path.stat().st_mtime, UTC)
    return {
        "source": "grep",
        "url": json.loads(content).get("url-data"),
        "path": f"grep/{path.parent.name}/{path.name}",
        "fetched_at": saved_at.isoformat(timespec="seconds"),
        "bytes": len(content),
        "sha256": hashlib.sha256(content).hexdigest(),
        "login_required": False,
    }


def main():
    folder = max(LANDING.iterdir())  # the newest date
    lines = [json.dumps(describe(path)) for path in sorted(folder.glob("*.json"))]
    (folder / "manifest.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("saved", len(lines), "lines in", folder / "manifest.jsonl")


if __name__ == "__main__":
    main()
