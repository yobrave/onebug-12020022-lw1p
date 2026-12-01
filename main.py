"""Stage the one-line phone farewell for the Last Words at 1 Percent bounty."""
import json
import os
from pathlib import Path

BASE = Path(os.path.abspath(__file__)).parent
CAP = 200


def load_line():
    src = BASE.joinpath("entry.txt")
    return src.read_bytes().decode("utf-8")


def keep_line(text, out_dir):
    payload = text.rstrip("\r\n").encode("utf-8")
    root = Path(out_dir)
    root.mkdir(parents=True, exist_ok=True)
    leaf = root / "entry.txt"
    leaf.write_bytes(payload)
    return leaf


def measure(text, stored):
    plain = text.strip()
    return {
        "chars": len(plain),
        "bytes": stored,
        "fits": 1 <= len(plain) <= CAP and len(plain) > 0,
        "spoken": plain[:60],
    }


def main():
    line = load_line()
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "staged_out"
    leaf = keep_line(line, target)
    if leaf.read_bytes() != line.rstrip("\r\n").encode("utf-8"):
        raise SystemExit("staged bytes diverge from the farewell line")
    report = measure(line, leaf.stat().st_size)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
