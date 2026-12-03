#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse (v3) — make.fun entry.

Writes the one-line excuse to /output/entry.txt, as the bounty requires:
a single line, at most 100 characters, spoken by the alarm clock itself,
the excuse it gives for failing to wake its owner.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = "I rang at 7, but you sleep-mumbled 'shut up' and I obeyed."

# Why this line, over the other drafts:
# - "I rang at 7, but I dreamed I was a sundial and slept in too."
#   Absurd and very clock-voiced, but the joke needs a beat to parse the
#   sundial dream, and "slept in too" is a softer punch than a twist.
# - "I rang at 7, but the snooze button winked and I caved."
#   Short and cute, but "I caved" is a shrug, not a twist — the laugh
#   ends before it lands.
# - "I rang at 7, but I rang in Morse code and you don't speak beep."
#   "You don't speak beep" is a great punchline, but the Morse setup is
#   a longer wind-up and the laugh is wordplay, not a situation twist.
# - "I rang at 7, but your phone alarm is younger and prettier, so I quit."
#   Fresh jealousy angle, but it hands the excuse to the phone (the same
#   flaw as a v2 rejected draft) and "so I quit" lands flat.
# The chosen line is a fresh angle v1 (dreams complained) and v2 (cat sat
# on the clock) never touched: the owner defeated the alarm while asleep,
# and the clock — an obedient, literal servant — simply obeyed. One beat,
# no setup to unpack: setup, "shut up", punch. The twist is the owner
# themself, the personality is the clock's blind obedience, and it lands
# on the first read.


def main() -> None:
    # Guard the bounty gate: one line, 1-100 chars, exactly one sentence,
    # first-person clock voice, no newline, no second sentence. The gate
    # counts characters, so validate on the str itself (all ASCII here),
    # then confirm the file round-trips byte-identical to the entry.
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    assert ". " not in ENTRY and ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "!" not in ENTRY and "?" not in ENTRY and "#" not in ENTRY
    assert ENTRY.startswith("I rang")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
