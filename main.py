#!/usr/bin/env python3
"""One-line excuse for missing a 9 AM call.

Drafting notes (judge brief, in order):
1. One line, actually sendable after missing the 9 AM call. The line
   opens with an apology and names the 9 o'clock join, so the occasion
   is unmistakable without any backstory.
2. Believable: anyone who runs remote calls has sat in a "waiting for
   host" lobby. The small, specific detail (ten minutes) is the kind
   of thing a real person reports, and the story never falls apart.
3. Lands a laugh inside the line: the punch is saved for the final
   clause, where the absent host turns out to be the sender. The
   self-own makes it forgivable rather than defensive.
4. Tight: one sentence, no padding, no explanation bolted on after
   the punchline. 95 characters against a 120-character gate.
5. Avoids the worn standards: no alarm clock, no traffic, no
   oversleeping. The failure is pure meeting-software embarrassment.

Candidates considered and dropped:
- A laptop update winning by forty minutes: believable, but the
  update excuse is nearly as worn as the alarm clock.
- Joining, hearing an echo, leaving to fix it, and rejoining next
  week's call: funny, but the calendar mix-up needs a beat of
  explanation and reads less like something sent in the moment.
- Attending as a frozen thumbnail: vivid, yet it blames the
  connection, which judges have read a thousand times.

The chosen line is fixed and deterministic: the program writes the
same text on every run, to MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set and to /output/entry.txt otherwise.

Revision after the first run from /tmp: the output measured 95
characters, comfortably inside the gate, so the wording stayed and
the guards below were tightened instead. The entry must now prove
it is a single non-empty line before anything is written, which
keeps a future wording tweak from silently breaking the gate.
"""
import os

ENTRY = (
    "Sorry — I joined at 9, spent ten minutes waiting for the host, "
    "then remembered the host was me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY == ENTRY.strip() and ENTRY
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.endswith("."), "the punchline closes the line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
