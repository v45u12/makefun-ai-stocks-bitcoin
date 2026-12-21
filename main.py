"""One-line call: AI stocks or Bitcoin, twelve months out."""

import os

ENTRY = (
    "Bitcoin wins the year: AI stocks are priced for perfection; "
    "Bitcoin only needs one more central bank to blink — "
    "and central banks always blink."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
