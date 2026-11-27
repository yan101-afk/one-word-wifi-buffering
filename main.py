"""One word for your Wi-Fi: Buffering.

Buffering is the funniest and truest word for home Wi-Fi: the spinning
wheel everyone knows, the pause before the video starts, the signal that
is there and then is not. This program writes that one word to
/output/entry.txt, exactly as the bounty requires: 1-20 UTF-8 characters.
"""

import os
from pathlib import Path

WORD = "Buffering"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
