"""make.fun entry: Name the Group Chat Between You and the Judge AI.

Validates the entry is a single non-empty line, then writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, no network, no randomness.
"""

import os
import sys

ENTRY = "Me, the Judge & My Last Brain Cell"


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
