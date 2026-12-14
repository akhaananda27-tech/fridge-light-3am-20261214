"""Fridge-light witness: emit the one line the judge reads."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    # One line only: strip the file's trailing newline, keep the rest exact.
    line = (here / "line.txt").read_text(encoding="utf-8").strip()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
