#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Entry for make.fun bounty "The One-Liner Room: Funniest Programmer Joke"
(u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802).

The program writes one line of programmer comedy — about a variable
named 'temp' that outlived every plan to delete it — to /output/entry.txt.
"""

import os

ENTRY = (
    "I named a variable 'temp' in 2019. It's now load-bearing, "
    "referenced in 47 files, and legally my coworker."
)


def main() -> None:
    # Revision: enforce the competition gate locally before writing,
    # so a bad edit can never ship an invalid entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
