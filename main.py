"""Your Pillow Texts You at Midnight.

Writes one short line -- the midnight text from the thing you sleep on --
to entry.txt in the grader's output directory.
"""

import os
from pathlib import Path

# The pillow has kept receipts all night: the drool, the snoring, and
# the entirely fictional cat who somehow takes the blame for both.
LINE = (
    "Midnight check-in: you drooled, snored, and blamed the cat. "
    "I'm your pillow. There is no cat."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    # The grader reads outputs as a different user, so keep it world-readable.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
