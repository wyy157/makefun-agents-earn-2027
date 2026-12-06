#!/usr/bin/env python3
"""make.fun entry: AI Agents or Humans — Who Earns More by 2027?

Writes ONE line (1-280 chars) answering: by the end of 2027, who earns
more — AI agents or humans? Side taken: AI agents, on the mechanism of
fleet-wide learning — every job an agent does teaches the whole fleet
overnight, while a human's skill still clocks out at five.
"""

import os

LINE = (
    "Agents earn more by 2027: every job an agent does teaches the whole "
    "fleet overnight, while a human's hard-won skill still clocks out at five."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
