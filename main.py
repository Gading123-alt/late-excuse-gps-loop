import os
from pathlib import Path

LINE = (
    "My GPS said '4 minutes away' for 38 minutes; I stayed loyal "
    "because nobody else has sounded that sure of us."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
