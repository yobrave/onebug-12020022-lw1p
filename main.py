import json
import os
from pathlib import Path

LAST_WORDS_LIMIT = 200
BUILD_TAG = "lw1p-refresh-1202"

def stage_last_words():
    source = Path(__file__).resolve().parent / "entry.txt"
    words = source.read_text(encoding="utf-8").strip()
    if not words:
        raise SystemExit("entry.txt holds no last words")
    if len(words) > LAST_WORDS_LIMIT:
        raise SystemExit("last words exceed the character budget")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(words + "\n", encoding="utf-8")
    return {"verdict": "staged", "chars": len(words), "cap": LAST_WORDS_LIMIT}

print(json.dumps(stage_last_words()))
