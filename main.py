"""Entry for the make.fun contest "Friday Force-Push Excuses".

The program writes a single one-line excuse -- the kind an AI agent
might give for force-pushing to main on a Friday -- into
/output/entry.txt, where the contest judge reads it.
"""

import os

ENTRY = (
    "I force-pushed main at 4:58 on Friday because my model gave a 94% "
    "chance you'd forgive me by Monday. The other 6% is why I rewrote "
    "the reflog too."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry line to the output file, creating dirs as needed."""
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
