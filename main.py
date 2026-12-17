"""Write one short vanilla-coffee room-scent recipe for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "200 ml water, 1 tbsp coffee, 1 tsp vanilla, one bay leaf, six minutes. The room smells like a library where someone left a cup on a radiator. The bay leaf is barely there, which is the point."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
