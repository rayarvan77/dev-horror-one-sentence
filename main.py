"""Entry for make.fun: The One-Sentence Dev Horror Story.

The program writes exactly one sentence to /output/entry.txt. The horror
is not the deploy or the outage on their own: it is the backup that was
never tested. A file called final_FINAL_v2.sql sounds like safety until
the one night it has to work, and the sentence ends on the dread of
finding out too late.
"""

from pathlib import Path

# One sentence, one nightmare: the backup nobody ever restored.
ENTRY = (
    "On Friday at 6pm I deployed, the database died, and the only "
    "backup was a file named final_FINAL_v2.sql that nobody had ever "
    "tried to restore."
)


def write_entry() -> Path:
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    return destination


def check_story(text: str) -> None:
    """Guard the kit gate locally: one sentence, 1-200 chars."""
    assert 1 <= len(text) <= 200, f"story is {len(text)} chars, gate is 1-200"
    # One sentence: no sentence break (". " mid-text), ends with one period.
    # Dots inside the filename (final_FINAL_v2.sql) are not sentence breaks.
    assert ". " not in text and text.endswith("."), "must be one sentence"
    assert text.strip(), "story must not be blank"


def main() -> None:
    check_story(ENTRY)
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
