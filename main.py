"""The Moon reviews Earth in one line.

The review packs in what only the Moon would notice after four
billion years of watching: the tides it hauls, the face it changes
every month, the species that stares back, and the lights that
blink on anyway.
"""

import os

LINE = (
    "Four stars: I haul their tides twice daily and change my face "
    "monthly; they stare back nightly, then light a million lamps, "
    "just in case."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local test run without permission to create /output.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
