"""A wallet's confession, written the morning after payday.

The whole entry is a single honest line in the wallet's own voice.
This little program just delivers that line to entry.txt in whichever
output directory the harness points us at, so the judges read exactly
the sentence below and nothing else.
"""

import os
from pathlib import Path

# The line itself: one month's salary, three named drains with exact
# amounts, and the small change still being guarded at the end.
WALLET_LINE = (
    "Yesterday I held a month's salary; $650 rent, a $129 air fryer, "
    "and a $23 'productivity' candle later, I'm guarding $3.17, lint, "
    "and a loyalty card with 40 points."
)


def output_dir() -> Path:
    """Where entry.txt belongs: the harness env var, else ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, no trailing decoration beyond a final newline.
    (destination / "entry.txt").write_text(WALLET_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
