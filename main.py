#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM — make.fun entry.

Writes one short text message from an empty desk mug to /output/entry.txt
(gate: UTF-8, 1-160 characters).
"""
import os

ENTRY = (
    "hi, it's me, your mug. 3pm, still empty, and you've reread that "
    "email four times. refill me before you send it to the wrong Sarah."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
