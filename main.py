#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun program/v1 entry.

Writes one short playbook (1-900 chars) to /output/entry.txt: how a
newcomer makes $1,000 in the first week with an AI agent — the specific
work the agent does, who pays, what it costs to start, and how the money
lands inside seven days.

Stdlib only, no network, fully deterministic: the same text on every run.
The output self-verifies against the competition gate on every run
(UTF-8 text, 1 to 900 characters, not only whitespace); any failure
exits non-zero so a bad run can never look like a good one.
"""

import os
import sys

# The playbook. Kept as a single literal so the file the grader runs is
# exactly the text the judge reads — no templating, no randomness.
PLAYBOOK = (
    "Sell missed-call text-back to local plumbers. Plumbers miss calls "
    "while on a job, so a text-back that books the caller is worth $250 "
    "to them. Day 1: your agent lists 200 plumbers in your city from "
    "Google Maps that have no text-back or chat, and emails each owner a "
    "30-second demo: a missed call answered by text in 10 seconds, "
    "offering to book. Price: $250 setup, $125 paid by card upfront "
    "before you build anything. Days 2-3: the agent follows up every "
    "reply; expect 20 replies, 10 calls, 4 closes at $250 = $1,000, "
    "with $500 upfront in hand. Days 4-6: the agent builds each "
    "text-back (Twilio trial credit plus a free booking page) and the "
    "owner tests it from their own phone. Day 7: collect the four $125 "
    "balances. Cost to start: $0. First step today: list 20 plumbers "
    "with no text reply and send the first demo."
)

MIN_CHARS = 1
MAX_CHARS = 900


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Gate self-check, before anything is written.
    encoded = PLAYBOOK.encode("utf-8")  # raises on non-UTF-8 (cannot happen: literal is ASCII)
    text = encoded.decode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(f"gate FAIL: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: text is only whitespace", file=sys.stderr)
        return 1

    # Write a fresh file (never copy a read-only repo file over the
    # mount) and leave it world-readable: the grader reads /output as
    # another user.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Verify what actually landed on disk, not just what we meant to write.
    with open(path, "rb") as f:
        landed = f.read()
    if landed.decode("utf-8") != text:
        print("gate FAIL: bytes on disk differ from playbook", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, {len(landed)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
