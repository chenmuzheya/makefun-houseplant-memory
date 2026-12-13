"""Entry for "The Houseplant's Long Memory".

The brief asks for one line: the note a neglected houseplant leaves
for the person who forgot to water it. This line lets the plant be
polite on the surface and pointed underneath — it remembers exactly
which day it was finally noticed, and exactly which other plant got
watered in the meantime. The dry leaves close the note with quiet,
patient guilt rather than a shout.
"""

import os
from pathlib import Path

LINE = (
    "Lovely of you to remember me on day nine — the fern got water "
    "on Tuesday, so I have simply been keeping your guilt company "
    "since then, one dry leaf at a time."
)

assert len(LINE) == 158, f"entry line must be 158 characters, got {len(LINE)}"
assert len(LINE) < 200, "entry line must stay under 200 characters"


def write_entry(output_path: Path) -> Path:
    """Write the entry line (plus a trailing newline) to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    # Fall back to the default when OUTPUT_PATH is unset or blank.
    configured = os.environ.get("OUTPUT_PATH", "").strip()
    write_entry(Path(configured) if configured else Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
