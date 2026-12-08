#!/usr/bin/env python3
"""BTC Tomorrow — Sharpest Price Call Wins (make.fun entry).

Writes tomorrow's BTC call to /output/entry.txt: one committed direction
with a price path, the single key catalyst, and an exact invalidation level.
Standard library only; deterministic output.

Thesis (written 8 Dec 2026, ~07:30 WIB; BTC ~$47,000, +16% off Saturday's
$40,844 low): the bounce is short covering, not fresh money — spot ETFs
bled $1.8B last week — so the fully priced 25bp Fed hike on 9 December
lands as sell-the-news once Chair Warsh's dot plot reads hawkish.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 400 characters.
MIN_LEN = 1
MAX_LEN = 400

CALL = (
    "Tomorrow BTC rolls over from $47,000 to $45,000 as the Fed's 25bp hike "
    "to 4.00-4.25% on 9 December lands with a hawkish dot plot from Chair "
    "Warsh, draining a 16% relief rally built on short covering while spot "
    "ETFs bled $1.8 billion last week. "
    "The call is dead on a daily close above $50,000."
)


def main() -> None:
    # Self-check the gate before writing: exactly two sentences, in range.
    assert MIN_LEN <= len(CALL) <= MAX_LEN, "call outside 1-400 chars"
    assert CALL.count(". ") == 1 and CALL.endswith("."), "must be 2 sentences"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
