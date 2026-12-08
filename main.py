"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Grounding (checked live 8 Dec 2026, 21:15 WIB, CoinGecko): SOL $59.89,
sitting just under the $60 psychological level. The call: a break of $58
support after repeated rejections at $60 flushes leveraged longs, so the
24-hour low prints at $57.42 before dip buyers step back in.
"""

import os

LINE = (
    "Lowest $57.42: SOL loses $58 support after three rejections at $60, "
    "leveraged longs flush out before dip buyers step in."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Mission gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space, on a single line.
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
