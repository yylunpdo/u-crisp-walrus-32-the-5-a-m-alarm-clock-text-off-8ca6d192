#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the text an alarm clock
would send its owner at 5 A.M.

The joke is appliance diplomacy. This clock has not just
rung; it has already managed the whole morning socially --
told the bed the owner is leaving, told the coffee
machine the owner is coming -- so rolling over is no
longer a private decision. Both appliances have moved
on, and the owner is the last one to know. Cheerful,
faintly smug, and over before the snooze button even
enters the story.

Gate: UTF-8 text of 1 to 140 characters, not only
whitespace, ending with a period. Pure standard library,
deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "It's 5 A.M. I told your bed you're leaving and the "
    "coffee machine you're coming, so both appliances "
    "have already moved on."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what
    # we wrote -- one 5 A.M. text, two appliances already
    # informed, and a morning that moved on without you.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
