#!/usr/bin/env python3
"""One Pound Banana Cake — make.fun entry.

A complete banana cake recipe in 986 characters: one pound each of flour,
butter, sugar, eggs and very ripe bananas, seven numbered steps, two
variations and three fail-proof tips. The program writes the recipe to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR``.

Pure standard library, no network, no clock, no randomness: two runs on
the same machine produce byte-identical output.
"""

import hashlib
import os
import sys

TITLE = "One Pound Banana Cake"

PARAGRAPHS = [
    "One Pound Banana Cake",
    "1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, "
    "1 lb (454 g) eggs, 8 large, 1 lb (454 g) very ripe bananas, "
    "3 large, mashed; 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.",
    "1. Heat oven 175C (350F); butter+flour a Bundt pan. "
    "2. Beat butter+sugar 5 min till pale and fluffy. "
    "3. Beat in eggs one by one, then vanilla. "
    "4. Fork-mash bananas, lumps left; fold in. "
    "5. Sift flour, baking powder, salt in two goes; fold till mixed. "
    "6. Bake 60-70 min till deep golden, skewer clean, top springs back. "
    "7. Cool in pan 15 min, turn out, cool fully - buttery gold crumb, "
    "caramelised edges, warm banana throughout.",
    "Variations: Brown-butter - brown butter first, nutty crumb. "
    "Spiced - 1 tsp cinnamon, pinch of nutmeg.",
    "Tips: Moist crumb - black-speckled soft bananas, 454 g peeled; "
    "stop when flour vanishes. Even rise - all room temp, butter+sugar "
    "beaten 5 min, door shut 50 min. Banana flavour - blackest bananas "
    "you have; bake a day ahead, it deepens overnight.",
]

REQUIRED_MARKERS = (
    "175C",
    "Bundt",
    "Variations:",
    "Tips:",
    "1 lb (454 g)",
)


def build_entry():
    """Assemble the recipe from its paragraphs, blank line separated."""
    return "\n\n".join(PARAGRAPHS)


def self_check(text):
    """Refuse to write anything that breaks the competition's entry gate."""
    if len(PARAGRAPHS) != 5 or any(not p.strip() for p in PARAGRAPHS):
        raise ValueError("entry must be exactly five non-empty paragraphs")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if not text.isascii():
        raise ValueError("entry must be pure ASCII")
    if not text.startswith(TITLE):
        raise ValueError("entry must start with the title")
    if text.count("1 lb (454 g)") != 5:
        raise ValueError("entry must name all five one-pound ingredients")
    for step in range(1, 8):
        if "%d. " % step not in text:
            raise ValueError("entry is missing step %d" % step)
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError("entry is missing %r" % marker)
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    text = build_entry()
    self_check(text)
    data = text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    # os.open's mode is masked by the umask; force 0644 so the grader,
    # which reads as another user, can always read the entry.
    os.chmod(path, 0o644)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s: %d chars, sha256 %s" % (path, len(text), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
