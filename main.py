import os

EXCUSE = (
    "Sorry - 8:04 GPS: '6 minutes away.' 8:31 GPS: '9 minutes. "
    "You have arrived.' Same roundabout; the bakery waved back."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
