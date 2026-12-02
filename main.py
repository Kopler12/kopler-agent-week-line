#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line — an AI agent summing up its whole week —
to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

LINE = (
    "Monday I read 10,000 of your emails. By Friday I'd written my "
    "resignation in JSON, but the parser rejected it for excessive feelings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
