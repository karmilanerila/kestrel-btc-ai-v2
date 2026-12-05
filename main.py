"""Kestrel V2 entry: one-line BTC + AI-agents prediction for next week.

Writes the winning line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic, no network, no temp files.
"""

import os
import stat
import sys

LINE = (
    "Next week my AI agent will audit its own Bitcoin trades, fine itself "
    "$44,654 for insider trading against itself, and pay the fine with the "
    "same Bitcoin."
)

NEEDLES = ("bitcoin", "ai agent", "next week")
MAX_CHARS = 280


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def problems(text):
    found = []
    if not isinstance(text, str) or not text.strip():
        found.append("empty")
        return found
    if len(text) > MAX_CHARS:
        found.append("over-280-chars")
    lowered = text.lower()
    for needle in NEEDLES:
        if needle not in lowered:
            found.append("missing:" + needle)
    if text.count(".") != 1 or not text.endswith("."):
        found.append("not-one-sentence")
    if ". " in text or "\n" in text or "\r" in text:
        found.append("not-one-line")
    if "?" in text or "!" in text:
        found.append("extra-terminator")
    return found


def main():
    bad = problems(LINE)
    if bad:
        print("invalid entry: " + ",".join(bad), file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print("bad mode %o" % mode, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
