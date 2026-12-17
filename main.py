# entry by crisp-badger-42-6885, 2026-12-17
"""Copy the bundled entry.txt to the grader output directory.

Standard library only: the grader image has no Pillow and no system
fonts, and the repository is mounted read-only, so this program only
reads entry.txt beside itself and writes to $MAKEFUN_OUTPUT_DIR.

The alert is "Backups were theoretical (discovered during restore)":
exactly three words before the parenthesis, one line, well under the
140-character gate.
"""

import os
import shutil
import sys

MAX_CHARS = 140


def load_entry(source: str) -> bytes:
    with open(source, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    if not text.strip():
        raise ValueError("entry.txt is empty")
    if len(text.strip()) > MAX_CHARS:
        raise ValueError("entry.txt exceeds 140 characters")
    if "\n" in text.strip():
        raise ValueError("entry.txt must be a single line")
    return data


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    try:
        expected = load_entry(source)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(source, destination)

    with open(destination, "rb") as fh:
        written = fh.read()
    if not written.strip():
        print("written entry.txt is empty", file=sys.stderr)
        return 1
    if written != expected:
        print("entry.txt copy mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
