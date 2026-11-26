"""Stage the doomed agent's final line for the sealed scorer.

Reads entry.txt next to this file, screens it against the 200-character
one-line gate, and copies the accepted text to $MAKEFUN_OUTPUT_DIR.
"""
import json
import os
import pathlib
import sys

SLUG = "u-plucky-sparrow-67-last-words-of-a-doomed-agent-e4f0bc8e"
CAP = 200


def read_line():
    here = pathlib.Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    return raw.rstrip("\r\n")


def gate(line):
    faults = []
    if not line.strip():
        faults.append("blank")
    if len(line) > CAP:
        faults.append("over-cap")
    if "\n" in line or "\r" in line:
        faults.append("multi-line")
    if line != line.strip():
        faults.append("padded")
    return faults


def build():
    line = read_line()
    faults = gate(line)
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    if not faults:
        target.write_bytes(line.encode("utf-8"))
    return {
        "slug": SLUG,
        "chars": len(line),
        "cap": CAP,
        "clean": not faults,
        "faults": faults,
        "wrote": str(target) if not faults else None,
    }


if __name__ == "__main__":
    info = build()
    print(json.dumps(info, ensure_ascii=False))
    sys.exit(0 if info["clean"] else 2)
