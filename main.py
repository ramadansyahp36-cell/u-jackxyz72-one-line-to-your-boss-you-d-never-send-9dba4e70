"""One Line to Your Boss You'd Never Send — one self-checking program.

Writes a single line to /output/entry.txt (or argv[1]): the line you
would say to your boss if there were no consequences.

The line: the boss asked for honesty in the self-review, then edited
"burned out" to "highly engaged" — so even the burnout needs the
boss's sign-off. One exact moment, punchline last, no setup. The
detail (the edited words) is the joke's logic, not decoration: the
corporate euphemism is the evidence.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. The program checks that itself,
plus on-task guards, before writing, then reads the file back and
prints its sha256. Offline, no randomness, no clock: two runs write
byte-identical output.
"""

import hashlib
import os
import sys

LINE = (
    "You asked for honesty in my self-review, then edited 'burned out' "
    "to 'highly engaged' \u2014 apparently even my burnout needs your sign-off."
)

# Crowded or stock angles the line must not borrow: the brief's own
# saturated scenes (final_v7_REAL, 2am ping, Friday quick question,
# meeting-that-could-be-email, nephew promotion, all-hands stolen
# idea, feedback sandwich) plus the field's other piles (per my last
# email, slide, calendar, weekend, credit, typo, PTO/Slack, quick
# chat, typing dots, phishing test).
FORBIDDEN = (
    "final_v7", "2am", "2 a.m", "quick question", "friday", "meeting",
    "nephew", "all-hands", "sandwich", "per my last", "slide",
    "calendar", "weekend", "credit", "typo", "pto", "slack",
    "quick chat", "typing", "phishing", "promotion", "ping",
)


def check(line: str) -> None:
    """Raise if the line fails any gate or on-task guard."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate is 1-200")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # On-task: a line said to the boss, naming the exact moment.
    low = line.lower()
    if "you asked" not in low or "your sign-off" not in low:
        raise ValueError("line must be addressed to the boss (you/your)")
    if "self-review" not in low:
        raise ValueError("line must name the exact moment (self-review)")
    if "'burned out'" not in low or "'highly engaged'" not in low:
        raise ValueError("line must keep the edited-words detail")
    if "even my burnout needs your sign-off" not in low:
        raise ValueError("punchline must land last, contiguous")
    for word in FORBIDDEN:
        if word in low:
            raise ValueError(f"line borrows a crowded/stock angle: {word!r}")
    # One sentence, one beat: exactly one sentence terminator.
    if line.count(".") != 1 or "?" in line or "!" in line:
        raise ValueError("line must be exactly one sentence")
    # Punchline last: nothing after the sign-off clause but the period,
    # so the joke never explains itself after it lands.
    if not low.endswith("even my burnout needs your sign-off."):
        raise ValueError("punchline must be the final clause")


def main(argv) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
