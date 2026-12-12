"""Write one original excuse for being late.

One mechanism only: a small antagonist with leverage. No traffic,
no alarm clock, no navigation app doing what navigation apps do.
"""

import os
from pathlib import Path

ENTRY = (
    "My toddler hid my left shoe in the washer at 7:36, "
    "then charged me one biscuit to say which cycle it was enjoying."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
