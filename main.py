# SPDX-License-Identifier: MIT
# Revision: entry verified at 128 characters, under the 200 cap.
# Title: Emotional Support Dependencies.
import os
from pathlib import Path

ENTRY = "I swear it's just one tiny is-odd helper — node_modules was only 1.4GB, and the other 312 transitive deps are emotional support."


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
