#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — writes the call to /output/entry.txt."""
import os

ENTRY = "BTC runs to $49,800 tomorrow as dip-buyers defend the reclaimed $46,500 after the Dec 5 washout to $40,800, and a break above the Dec 7 high at $48,766 opens the $50,000 magnet. The call is dead if BTC breaks below $46,400."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
