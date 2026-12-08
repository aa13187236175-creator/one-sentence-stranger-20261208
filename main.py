"""One sentence that makes a stranger smile — make.fun entry.

This program writes exactly one sentence, the kind that would make a
complete stranger smile, to /output/entry.txt (or the folder named by
$MAKEFUN_OUTPUT_DIR). The sealed gate checks the file is UTF-8 text of
1 to 280 characters, not only white space.
"""

import os
from pathlib import Path

SENTENCE = (
    "You have the exact energy of someone whose plants are thriving, "
    "whose group chat actually replies, and whose dog is convinced "
    "you hung the moon."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"sentence is {len(text)} chars, outside the 1-280 gate")
    target.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
