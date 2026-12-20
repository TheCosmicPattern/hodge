#!/usr/bin/env python3
"""Run the paper's exact examples of algebraic classes, deformations and cup products."""

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "explore" / "verification"))
import verify_hodge_frames_and_weil as v


def main() -> None:
    print("=== Hodge: Dual Algebraic Frames, Trace Lens & Weil Classes Tour ===")
    print("1.", v.check_h1_cubic_fourfold_frame())
    print("2.", v.check_h2_fermat_tangent_rank9())
    print("3.", v.check_h3_weil_classes_exact_exterior())
    print("4.", v.check_h4_trace_lens_and_k3())
    print("5.", v.check_h5_griffiths_jacobian_and_cup_separation())
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
