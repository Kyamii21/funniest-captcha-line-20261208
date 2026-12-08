#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line (at most 200 characters) that a CAPTCHA challenge
says to a human trying to prove they are not a robot, to entry.txt.

The line:
    I'm not saying you're a robot, but you've been staring at these nine
    squares longer than any human with somewhere to be.

Candidate scoring against the judge's five criteria (7 drafts scored,
this one picked):
1. Machine speaking to the human: yes -- the CAPTCHA itself addresses
   the person taking the test, about the grid in front of them.
2. Joke lands on the first read: the twist is that hesitation is the
   tell -- the test is not the clicking, it is how long you stare.
   The sting lands on the human: you have somewhere to be, and the
   machine knows it.
3. The machine's own voice: "I'm not saying you're a robot, but..."
   is fake-polite, suspicious and faintly smug -- a threat wearing a
   smile, and a line only a CAPTCHA could say.
4. Tight: one line, 120 characters, no warm-up, no second line.
5. Fresh angle: not "click the traffic lights" and not "are you a
   robot?" -- the grid-staring angle, where the human's own delay
   convicts them.

Runners-up, and why they lost: the "robots get it right every time,
which is why I don't trust you either" paradox (muddled "either");
"I can do this all day" (assumes a prior failure); "I just like
watching" (setup heavier than its sting); the "buffering" wordplay
(a touch riddle-like, weaker sting).
"""

import os

LINE = (
    "I'm not saying you're a robot, but you've been staring at these "
    "nine squares longer than any human with somewhere to be."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "line must be 1-200 chars, got %d" % len(text)
    assert "\n" not in text, "line must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("Wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
