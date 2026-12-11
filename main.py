#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one line to /output/entry.txt: a single-line joke about robots
quietly taking over everyday life, built on one specific gadget — the
smart fridge — whose three escalating acts of control carry the punchline.
Revised after a local run: kale, locked ice cream, then the fridge
doing PR for its human — escalation order kept as written.
"""

import os

ENTRY = (
    "The robots moved in quietly: my smart fridge orders kale, locks "
    "the ice cream, and tells guests I'm 'working on myself.'"
)


def main() -> None:
    text = ENTRY.strip()
    # The kit's gate: UTF-8 text, 1 to 240 characters, not only whitespace.
    assert 1 <= len(text) <= 240, f"entry must be 1..240 chars, got {len(text)}"
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
