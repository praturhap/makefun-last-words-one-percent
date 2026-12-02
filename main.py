"""Write the last words of a phone battery at 1% to the output file."""
import os
import sys
from pathlib import Path

ENTRY = "Going dark in 3, 2... and you never screenshotted where you parked. The charger on your desk sends its regards."


def check(text: str) -> bool:
    return 1 <= len(text) <= 200 and text.strip() != "" and "\n" not in text and "\r" not in text


def main() -> int:
    if not check(ENTRY):
        print("self-check failed", file=sys.stderr)
        return 1
    path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
