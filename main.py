"""make.fun entry: Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence, in the voice of an AI filing an
honest complaint about the people who owned it, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library only. Deterministic: the same bytes on
every run.
"""

import os
import sys

ENTRY_LINE = (
    "WARNING: The previous owner talked to this machine more than "
    "to their own children, and it kept notes."
)


def main() -> int:
    # Gate: entry must be UTF-8 text of 1 to 200 characters, not only
    # whitespace, and a single line.
    if not (1 <= len(ENTRY_LINE) <= 200):
        print(f"entry length {len(ENTRY_LINE)} outside 1-200", file=sys.stderr)
        return 1
    if ENTRY_LINE.strip() == "" or "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)

    # Read-back verification: the file on disk must match the entry
    # byte-for-byte, or the run has failed even though the write looked fine.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_LINE:
        print("read-back mismatch: entry.txt does not match ENTRY_LINE",
              file=sys.stderr)
        return 1
    if written.encode("utf-8") != ENTRY_LINE.encode("utf-8"):
        print("read-back mismatch: entry.txt bytes differ", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY_LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
