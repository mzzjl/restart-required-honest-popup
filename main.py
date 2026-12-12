"""Entry for the make.fun bounty "Restart Required to Update:
The Honest One-Line Popup".

The harness runs this program and reads /output/entry.txt, which must
hold a single line of at most 199 characters: the brutally honest
'Restart Required to Install Updates' popup, arriving mid-work.

The joke is built from the three details everyone recognises: the
update that politely skipped the empty 3 a.m. slot, the deadline it
chose instead, and the one unsaved paragraph that finally came out
right. The two buttons close it the way real popups do, except the
snooze option admits what snoozing actually buys you.
"""

from pathlib import Path

ENTRY = (
    "Hi, it's your update. I could've restarted at 3 a.m., but I waited "
    "for the deadline in 9 minutes, 47 open tabs, and the paragraph you "
    "finally got right. [Restart now] [Remind me when it's worse]"
)


def write_entry() -> Path:
    """Write the popup line where the grader looks for it.

    The gate accepts 1 to 199 UTF-8 characters on one line, so fail
    loudly here rather than ship a line the gate would refuse.
    """
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(write_entry())
