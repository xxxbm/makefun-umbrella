"""Umbrella's Excuse entry: one line, in the umbrella's own voice.

The umbrella did not vanish. It was abandoned in a taxi by someone
who only remembers it exists once the rain is already falling,
so it has retired there and is done being summoned by weather.
"""
from pathlib import Path

DENIAL = "I didn't vanish in the rain"
RETIREMENT = "I retired to the taxi you left me in"
GRIEVANCE = "because you only remember I exist once the sky is already falling on you"

LINE = f"{DENIAL} — {RETIREMENT}, {GRIEVANCE}."
LIMIT = 280


def check_excuse(text: str) -> str:
    """One funny line that only the umbrella could deliver."""
    if len(text) > LIMIT:
        raise ValueError(f"excuse is {len(text)} chars, limit {LIMIT}")
    if "\n" in text.strip():
        raise ValueError("the umbrella excuses itself in one line")
    if "taxi" not in text.lower():
        raise ValueError("the umbrella must say where it went")
    return text


def leave_note(text: str) -> Path:
    """Write the excuse to the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the umbrella's excuse")


if __name__ == "__main__":
    excuse = check_excuse(LINE)
    print(leave_note(excuse))
    print(excuse)
