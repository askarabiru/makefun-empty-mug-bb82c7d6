"""Empty mug texts you at 3 PM entry for make.fun.

Pencil holder era.
"""

import os

ENTRY = (
    "3:00 PM. It's me, your mug. I've been empty since the standup and "
    "I'm starting to identify as a pencil holder."
)


def main() -> None:
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
