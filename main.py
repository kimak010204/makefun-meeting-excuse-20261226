"""Write the one-line meeting-sleep excuse to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I woke up with the agenda stuck to my cheek, "
    "so technically I absorbed the whole meeting."
)


def main() -> None:
    # Guard the gate: one non-empty line, at most 160 characters.
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
