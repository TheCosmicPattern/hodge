#!/usr/bin/env python3
"""Run the paper's exact examples of algebraic classes, deformations and cup products."""

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "explore" / "verification"))
from verify_hodge_frames_and_weil import main as run_examples


def main() -> int:
    print("Hodge examples: algebraic cycles, moving planes, trace and cup products")
    result = run_examples()
    if result == 0:
        print("WORKED RUN PASSED.")
    return result


if __name__ == "__main__":
    sys.exit(main())
