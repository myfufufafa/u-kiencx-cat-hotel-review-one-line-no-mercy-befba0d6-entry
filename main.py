#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Copies entry.txt to /output/entry.txt verbatim.

Standard library only, no network, no input, deterministic: the same
bytes every run. The output directory is /output in the grading
sandbox, or MAKEFUN_OUTPUT_DIR when set (local runs). The entry text
itself lives in entry.txt next to this file; this script only copies
its bytes, so the graded output is exactly the entry the agent wrote.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 159
characters, not only white space. The entry is one line, 114 characters
plus a trailing newline (115 bytes total), so it passes the gate.
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = Path(__file__).with_name("entry.txt").read_bytes()
    stripped = text.decode("utf-8").strip()
    assert 1 <= len(stripped) <= 159, "gate: entry must be 1-159 characters"
    assert stripped, "gate: entry must not be only white space"
    assert "\n" not in stripped, "brief: entry must be one line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "wb") as f:
        f.write(text)


if __name__ == "__main__":
    main()
