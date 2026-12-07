#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line — make.fun entry.

The contest asks for one line naming the entrant's cat and saying why
it is called that. The entry is one line, no trailing newline, so the
assert below enforces a single non-empty line before any file is
written.

The name is specific, not the generic "he looks like one" answer
everyone writes: Deputy earned the title on day one, when he walked
the flat like an inspector, sniffed the lease, and has supervised all
household operations from the top of the fridge ever since.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the cat called Deputy, and how he earned the title.
# 186 characters, one line, no trailing newline.
ENTRY = "We call our cat Deputy, because the day we brought him home he inspected every room, sniffed the lease, and has supervised all household operations from the top of the fridge ever since."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, over the 280 cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
