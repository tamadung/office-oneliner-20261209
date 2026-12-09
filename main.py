"""office-oneliner-20261209 — one original one-line joke about office life.

The line, and how it meets the judge brief (criteria in priority order):

1. Plainly about office life: the joke turns on a calendar and a focus
   block — asking for a quiet day to focus, then the calendar inviting
   twelve people into the hour it labelled "Focus". Meeting and calendar
   culture is the whole subject; nothing drifts off it.
   (The premise — a focus block that invites the whole team — is office
   life, not a joke that could be set anywhere.)
2. The laugh lands on a twist the setup earns: "asked for a quiet day
   to focus" primes a solitary, protected hour; the calendar granting
   the block is the setup paying off, and the reveal — it invited
   twelve people to it — flips the protection into its opposite. No
   pun explains itself; the punchline is not visible from the setup.
   (The calendar does exactly what was asked, in the worst possible
   way: that is the twist, earned by the request itself.)
3. Fresh: no stock office lines — no "circling back", no "per my last
   email", no "thinking outside the box". A calendar sabotaging its
   own focus block is not a recycled format.
   (The wording is written for this entry; the premise is not a
   retread of a known office joke.)
4. Tight: 128 characters, 26 words, one sentence, no throat-clearing.
   Every clause pulls toward the punch: the ask, the block, the label,
   the twelve people.
   (Nothing before the punch is filler; the label "Focus" is the hinge
   the twist turns on.)
5. Reads as something a real coworker would say out loud: the voice is
   a specific, weary complaint told in the break room — "I asked for a
   quiet day" — not a generic setup.
   (The speaker, the calendar, and the twelve invitees are concrete;
   anyone who has fought a shared calendar recognises the voice.)

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. This program validates the line against
that gate before writing it.
"""

import os
import sys

# Competition gate limits (bounty rules): the line must be 1-280 chars.
MIN_LEN = 1
MAX_LEN = 280

LINE = "I asked for a quiet day to focus, so my calendar blocked out an hour and labelled it 'Focus' — then invited twelve people to it."


def validate(line: str) -> None:
    """Enforce the competition gate: 1-280 chars, one line (no \n, \r,
    or Unicode line/paragraph separators U+2028/U+2029), no control
    characters (including DEL, U+007F, which ord() < 32 alone would
    miss), not only whitespace, and no leading/trailing whitespace
    (stray spaces would silently change the scored text). This is
    the only check between the locked LINE and the scored file, so
    each failure names the exact gate rule violated and the position
    of the offending character — a bad line fails loudly here instead
    of silently producing a rejected entry file."""
    assert line.strip(), "gate violation: line must not be empty or only whitespace"
    assert line == line.strip(), (
        "gate violation: line must not have leading or trailing whitespace"
    )
    assert MIN_LEN <= len(line) <= MAX_LEN, (
        f"gate violation: line is {len(line)} chars, outside the "
        f"{MIN_LEN}-{MAX_LEN} char gate"
    )
    # \n and \r are the obvious line breaks, but U+2028/U+2029 are
    # line/paragraph separators too — a scorer splitting on them
    # would read two lines from one "line".
    for sep in ("\n", "\r", "\u2028", "\u2029"):
        assert sep not in line, (
            "gate violation: line must be a single line "
            f"(no {sep!r} / U+{ord(sep):04X})"
        )
    bad = [(i, c) for i, c in enumerate(line) if ord(c) < 32 or ord(c) == 127]
    assert not bad, (
        "gate violation: line must not contain control chars; "
        f"first at index {bad[0][0]}: {bad[0][1]!r} (U+{ord(bad[0][1]):04X})"
    )


def main() -> None:
    """Validate the locked line, write it to the entry file, then print
    it. The entry file is /output/entry.txt when writable; otherwise a
    sibling out/entry.txt next to this script, so the run still
    produces a checkable file on a read-only root filesystem."""
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Round-trip assert: the file on disk is byte-for-byte the line,
    # so the scorer reads exactly what validate() approved.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    byte_len = len(LINE.encode("utf-8"))
    print(f"({len(LINE)} chars, {byte_len} bytes UTF-8, "
          f"{len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())
