#!/usr/bin/env python3
"""Entry for make.fun: Snooze Button Roast.

The entry is one line roasting an alarm clock that rings at
6 AM on a Saturday. The roast is about confidence: the alarm
announces Saturday dawn with the total self-assurance of a
rooster, a creature famous for waking everyone in earshot
for no reason anyone agreed to. The clock has never once
been invited anywhere, has no plans of its own, and still
insists the whole household keep its hours. The snooze
button, by contrast, is the only negotiator on staff,
and it settles every dispute at nine minutes, no appeals.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "My alarm rings at 6 a.m. on Saturdays with the confidence "
    "of a rooster who has never once been invited anywhere."
)

# Invitations received by the alarm this year: none. Volume
# of its opinions about Saturday: completely undiminished.
SATURDAYS_RUINED = 52


def render_entry() -> str:
    """Return the roast exactly as it will ring out."""
    return ENTRY_TEXT


def one_line_roast(text: str) -> bool:
    """Confirm the roast stays a single line of text."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_roast(text), "the roast stays one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
