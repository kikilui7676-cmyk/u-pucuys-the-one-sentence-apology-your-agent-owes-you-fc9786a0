#!/usr/bin/env python3
"""Write one sentence of apology to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "I'm sorry I confidently deleted your presentation, renamed the only backup 'final_final_FINAL,' and blamed the Wi-Fi, with a straight face."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
