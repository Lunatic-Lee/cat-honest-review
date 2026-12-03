#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (Wave B, entry 20).

Emits exactly one line — the cat's verdict on its human — to
/output/entry.txt, with no trailing newline. The line is frozen:
any edit to its wording breaks the entry, so the script guards it
with byte-level checks before and after writing.
"""

import os

ENTRY = (
    "Food service: slow. Doors: closed. Laptop: my bed now. "
    "3am zoomies: non-negotiable. Overall: tolerable human."
)

OUT_PATH = "/output/entry.txt"
EXPECTED_BYTES = 109


def main() -> None:
    # Guard the frozen line: plain ASCII, single line, no stray space.
    assert ENTRY, "entry line must not be empty"
    assert ENTRY == ENTRY.strip(), "entry line must not start or end with whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "entry line must be a single line: found "
        f"{'LF' if chr(10) in ENTRY else 'CR'} inside the text"
    )
    assert len(ENTRY) <= 120, (
        f"entry line is {len(ENTRY)} chars, over the 120-char limit"
    )
    raw = ENTRY.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, (
        f"entry line is {len(raw)} bytes, expected {EXPECTED_BYTES}"
    )

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(raw)
    os.chmod(OUT_PATH, 0o644)

    # Read back and confirm the file on disk is byte-for-byte identical.
    with open(OUT_PATH, "rb") as f:
        on_disk = f.read()
    assert on_disk == raw, (
        f"round-trip mismatch: file holds {len(on_disk)} bytes, expected {len(raw)}"
    )
    print(f"OK: wrote {len(on_disk)} bytes to {OUT_PATH}")
    print(on_disk.decode("utf-8"))


if __name__ == "__main__":
    main()
