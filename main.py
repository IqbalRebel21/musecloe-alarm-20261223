#!/usr/bin/env python3
"""Pick one guilty-alarm excuse by judge-aligned scoring and pairwise play.

Judge brief, in order: alarm-clock voice excusing itself; funny on first
read with a sharp twist, concrete detail, wit, quotability, originality;
sounds like it hit snooze on itself; one English line, no links.

Craft notes applied from prior one-liner study: kill the generic first
ideas ("I snoozed myself" alone), use a specific clock time and owner
detail, stack reversal with an escalating consequence, and land the
punch in the final word.
"""

import os
import re
from pathlib import Path

# Each candidate carries hand scores (0-10) for the judge's own criteria:
# voice, first-read laugh, twist, guilt, concrete detail, quotability,
# originality, and punch-in-the-last-word.
CANDIDATES = [
    ("I snoozed myself and overslept.", (8, 3, 2, 8, 1, 3, 1, 2)),
    ("Sorry, I hit snooze on myself this morning.", (8, 3, 2, 9, 1, 3, 1, 3)),
    ("I was tired too, so I decided we both deserved more sleep.",
     (7, 4, 3, 6, 1, 4, 2, 3)),
    ("At 6:30 you looked so peaceful that I snoozed myself for nine minutes.",
     (9, 5, 4, 9, 7, 5, 3, 4)),
    ("After 214 snoozes, I tried your nine-minute trick on myself at 6:30. "
     "It worked for an hour.", (9, 7, 7, 9, 9, 7, 6, 8)),
    ("At 6:30 I snoozed myself, dreamed I rang perfectly, and woke at 7:42 "
     "still taking credit.", (9, 7, 8, 8, 8, 7, 7, 8)),
    ("At 6:30 I snoozed myself, dreamed you thanked me for ringing, and woke "
     "at 7:42 accepting the compliment.", (9, 8, 8, 8, 8, 7, 8, 8)),
    ("Your 6:29 snore sounded like 'five more minutes,' so I snoozed myself "
     "and woke at 7:42 fluent in excuses.", (9, 7, 7, 8, 9, 8, 7, 7)),
    ("Sorry, your snore outranked me at 6:30, so I snoozed myself; it ran "
     "the morning until 7:42.", (9, 7, 7, 8, 8, 7, 7, 5)),
    ("At 6:30 I snoozed myself for nine minutes, but my nine minutes have "
     "been learning from yours.", (9, 7, 7, 9, 7, 8, 6, 7)),
    ("I set a backup alarm for myself; he snoozed us both at 6:39, so now "
     "we're unemployed.", (9, 8, 8, 7, 8, 9, 7, 9)),
    ("At 6:30 I snoozed myself, set a backup alarm, and he snoozed us "
     "both\u2014now we're unemployed.", (10, 8, 8, 10, 8, 9, 7, 9)),
    ("Sorry, I snoozed myself at 6:30; my backup alarm copied me, and HR "
     "is now waking us both.", (9, 7, 8, 10, 8, 7, 7, 6)),
    ("At 6:30 I snoozed myself, my 6:39 backup snoozed himself, and your "
     "boss's third call did our job.", (10, 9, 9, 10, 10, 9, 8, 10)),
    ("I snoozed myself at 6:30, my backup alarm snoozed himself, and your "
     "boss's third call woke us all.", (10, 8, 9, 10, 9, 8, 8, 6)),
    ("You drooled through 6:30 like the pillow owed you money, so I snoozed "
     "myself and joined the debt.", (9, 7, 7, 8, 9, 7, 8, 7)),
]

WEIGHTS = (3.0, 3.0, 3.0, 2.5, 2.0, 1.5, 2.0, 1.5)
GENERIC = ("overslept", "more sleep", "this morning")


def validate(line: str) -> bool:
    """Gate mirror: 1-160 chars, one line, English-looking, no links."""
    if not 1 <= len(line) <= 160:
        return False
    if line != line.strip() or "\n" in line or "\r" in line:
        return False
    if "http" in line.lower() or "www." in line.lower():
        return False
    if not re.search(r"\bI\b", line):  # alarm speaks in first person
        return False
    if "snooz" not in line.lower():  # guilty snooze-on-itself voice
        return False
    return all(ord(ch) < 128 or ch == "\u2014" for ch in line)


def score(candidate) -> float:
    line, marks = candidate
    total = sum(w * m for w, m in zip(WEIGHTS, marks))
    total -= 0.04 * max(0, len(line) - 100)  # economy of words
    total -= 4.0 * sum(p in line.lower() for p in GENERIC)
    if not re.search(r"\d:\d\d", line):  # concrete clock detail wins
        total -= 3.0
    return total


def pairwise_winner(candidates):
    """Round-robin: every line plays every other, as the judge pairs them."""
    wins = {line: 0.0 for line, _ in candidates}
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            diff = score(a) - score(b)
            share = 0.5 + max(-0.5, min(0.5, diff / 40.0))
            wins[a[0]] += share
            wins[b[0]] += 1.0 - share
    return max(candidates, key=lambda c: (wins[c[0]], score(c), -len(c[0])))


def main() -> None:
    pool = [c for c in CANDIDATES if validate(c[0])]
    assert len(pool) >= 10, "candidate pool too small after validation"
    line = pairwise_winner(pool)[0]
    assert validate(line), f"winner failed validation: {line!r}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        target = out / "entry.txt"
        target.write_text(line, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
