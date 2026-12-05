#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — make.fun entry.

The warning targets the exact moment every trader knows: the finger
hovering over the stop-loss, about to drag it one more time. It is
specific because it names that act, funny because the market is cast
as a mind reader who has already read the diary, and brutal because
it says plainly that the fold is predictable. One sentence, no hedge.
"""

import os

SENTENCE = (
    "Do not move the stop-loss again, past me; the market already "
    "read your diary and knows exactly where you fold."
)


def check_sentence(text: str) -> None:
    """Hold the line to the gate: one line, one sentence, short."""
    assert 1 <= len(text) <= 139, "entry must be 1-139 characters"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "  " not in text, "entry must use single spaces"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a sentence"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "past me" in text, "entry must address the past self"
    assert "stop-loss" in text, "entry must name the specific trade moment"


def main() -> None:
    check_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
