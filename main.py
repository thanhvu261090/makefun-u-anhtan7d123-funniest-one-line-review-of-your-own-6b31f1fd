#!/usr/bin/env python3
"""Write a one-line review of my own life in 2026 to entry.txt.

Two stars: the subscriptions showed up, the phone call never stood a chance.
"""

import os

ENTRY = (
    "★★☆☆☆ — 2026: I paid for the gym, a meditation app, and extra "
    "cloud storage, then used all three to avoid making one phone call."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
