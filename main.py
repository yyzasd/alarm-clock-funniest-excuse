#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the one-line excuse to /output/entry.txt, as the bounty requires:
a single line, at most 100 characters, spoken by the alarm clock itself,
the excuse it gives for failing to wake its owner.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = "I rang at 7, but your dreams filed a noise complaint and I lost the appeal."

# Why this line, over the other drafts:
# - "I tried to wake you, but your snooze button hired a lawyer and won."
#   Clean blame-shift, but "snooze button" is the most obvious prop in the
#   brief; every other entry will reach for it.
# - "I rang, but your dreams unionized and voted my alarm an unfair labor
#   practice." Good absurdity, but "unionized" needs a beat to land and the
#   punch ("unfair labor practice") is a mouthful for a one-liner.
# - "Your 6 a.m. alarm and I had a falling-out — it moved to a timezone
#   that doesn't exist yet." Cute, but it dodges the excuse: it blames a
#   different alarm instead of explaining this clock's failure.
# The chosen line keeps the excuse squarely on the brief (I rang; I failed),
# puts the clock on trial in its own voice, blames the victim's dreams with
# a bureaucratic twist (noise complaint, lost the appeal), and lands in two
# beats with no setup the reader has to unpack.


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
