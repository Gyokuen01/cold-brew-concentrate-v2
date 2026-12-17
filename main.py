"""Cold brew concentrate formula entry for make.fun.

Writes one crisp 180-character home cold brew concentrate recipe to
/output/entry.txt, falling back to a local output/entry.txt when the
absolute output directory cannot be created (e.g. local test runs).
"""

import os

ENTRY = (
    "100g medium-roast coarse breadcrumb coffee + 500g cold filtered "
    "water (1:5); stir 10s, cover, steep 16h at 20C. Paper-strain, "
    "never squeeze grounds. Dilute 1:1 water/milk over ice."
)


def write_entry():
    """Write the recipe text to the harness output path.

    The recipe is exactly 180 characters, the competition cap, and is
    written without a trailing newline so the gate counts it as-is.
    """
    assert len(ENTRY) == 180, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
