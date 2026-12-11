# SPDX-License-Identifier: MIT
"""Write the one-line recipe entry to /output/entry.txt.

The dish is milk-braised pork: three cheap ingredients, and the trick is
patience. Cooked low and slow, the milk splits into golden, nutty curds
that coat the shredded meat like a sauce from a much fancier kitchen.
"""

import os
from pathlib import Path

# Exactly three ingredients up front (pork shoulder, whole milk, fresh
# sage), then the elevating trick: a hard sear, a long gentle braise
# until the milk breaks into golden curds, and shredding the meat back
# through those curds so every strand is coated.
ENTRY_LINE = (
    "Pork shoulder, whole milk, fresh sage: sear hard, braise barely "
    "bubbling 3h until milk splits into golden curds; shred meat back "
    "— silky, nutty, bistro-rich."
)

MAX_CHARS = 160


def output_path() -> Path:
    """Return where the entry text belongs.

    The grader runs this program with cwd ``/`` and reads
    ``/output/entry.txt``, so the default is that absolute path. An
    ``OUTPUT_DIR`` environment override lets the same code be tested
    locally without touching the real output directory.
    """
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def validated_line(raw: str) -> str:
    """Return ``raw`` cleaned, refusing anything the gate would reject."""
    line = raw.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validated_line(ENTRY_LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
