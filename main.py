#!/usr/bin/env python3
"""Midnight Brown-Butter Honey Toast.

Writes one short, vivid late-night toast recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The recipe keeps to the contest brief: one slice of bread and four
ordinary pantry ingredients, quick enough for a first-time cook at
midnight, and short enough to fit the 600-character gate.
"""

import os
import sys

RECIPE = """Midnight Brown-Butter Honey Toast

1 thick slice white bread, 1 tbsp butter, 1 tsp honey, a pinch of flaky sea salt, a pinch of cinnamon.

1. Toast the bread until deeply golden and crisp at the edges.
2. Melt the butter in a small pan until it foams, smells like toasted hazelnuts and turns amber.
3. Brush the hot toast with the brown butter, drizzle over the honey, dust with cinnamon and finish with flaky salt that crackles on the tongue.

Eat it at once, standing in the kitchen light, while the butter still glistens.
"""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"


def main():
    # The sealed scorer gates on 1 to 600 characters of UTF-8 text:
    # refuse to write anything outside the gate rather than submit
    # an invalid file.
    if not 1 <= len(RECIPE) <= 600:
        print("recipe is %d characters, outside the 1-600 gate" % len(RECIPE),
              file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
