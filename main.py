"""Entry for the make.fun bounty 'What Your Empty Mug Texts You at 3 PM'.

The program writes one short text message, in the mug's own first-person
voice, to /output/entry.txt. The mug has sat empty since morning; at 3pm it finally
texts its drinker, pointing at the email they keep rereading and begging
for a refill before that email goes to the wrong Sarah. The output is a
single line of UTF-8 text with no trailing newline, inside the 160-char cap.
"""

import os

ENTRY = (
    "hi, it's me, your mug. 3pm, still empty, and you've reread that email "
    "four times. refill me before you send it to the wrong Sarah."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
