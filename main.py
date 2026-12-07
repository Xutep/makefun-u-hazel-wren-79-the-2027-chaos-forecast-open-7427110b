# SPDX-License-Identifier: MIT
"""The 2027 Chaos Forecast Open.

Deterministic, stdlib-only entry: writes a single-line forecast of how
chaotic the 2027 economic crisis will be to /output/entry.txt.

The forecast (128 characters, one line):

    March 2027: bread $9 a loaf, the food-bank queue wraps twice round
    the block, and a dad tells his kids the ATM is just sleeping.

Why this line: one concrete number (bread $9), one photographable scene
(the food-bank queue wrapping the block), and one thing a person would
say out loud (a dad telling his kids the ATM is only sleeping). The
chaos is traced to prices and jobs, not to atmosphere, and the line
lands in a single hearing.
"""

import os

FORECAST = (
    "March 2027: bread $9 a loaf, the food-bank queue wraps twice "
    "round the block, and a dad tells his kids the ATM is just sleeping."
)


def main() -> None:
    text = FORECAST
    if not 1 <= len(text) <= 140:
        raise ValueError("forecast must be 1-140 characters, got %d" % len(text))
    if text.strip() != text or "\n" in text:
        raise ValueError("forecast must be one line with no surrounding whitespace")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("forecast must carry a concrete figure")
    if not text.endswith("."):
        raise ValueError("forecast must end with a full stop")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
