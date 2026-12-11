"""Restart Required to Update: The Honest One-Line Popup (<=199 chars).

The popup line is built from four beats: the restart demand, the triumph
(the code finally compiled after six hours of work), the worst-moment
timing (the update closes it the very second it worked), and the losses
(the unsaved tabs and the one error message the user actually
understood). Two fake buttons close it: restart, or mourn first.
"""

from pathlib import Path

GATE_MAX_CHARS = 199

# One beat per judge criterion, in the brief's order: the popup demand
# (on-subject), the triumph (wit), the worst-moment timing, the concrete
# losses (painful realism + vivid specificity), then the fake buttons
# that make it read as a popup rather than a sentence about one.
BEATS = (
    "Restart required.",
    "Your code finally compiled after six hours,",
    "and this update closes it the second it worked,",
    "40 unsaved tabs,",
    "and the tab with the error you actually understood.",
    "[Restart] [Mourn]",
)


def build_line() -> str:
    for beat in BEATS:
        if beat != beat.strip() or "\n" in beat:
            raise ValueError(f"beat has stray whitespace: {beat!r}")
    return " ".join(BEATS)


def main() -> None:
    line = build_line()
    if "\n" in line:
        raise ValueError("the popup must be exactly one line")
    if line != line.strip():
        raise ValueError("the popup has stray surrounding whitespace")
    if not 1 <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is {GATE_MAX_CHARS}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
