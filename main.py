"""Five seconds to explain the glass.

Entry for the make.fun bounty
u-po-pu-five-seconds-to-explain-the-glass-934d9949.

The line: in the five seconds after sweeping a glass off the
table, the house cat does not apologise — it reframes the whole
thing. The glass was not knocked off; it was auditioned for
flight, and it failed. Pure cat logic: denial, the blame shifted
onto the glass, zero remorse, and a verdict delivered in one
breath. No gravity excuse, no slippery edge, no confession.

The program writes the single sentence to /output/entry.txt.
"""

import os

ENTRY = (
    "I did not knock it off — I auditioned it for flight, "
    "and it failed."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
