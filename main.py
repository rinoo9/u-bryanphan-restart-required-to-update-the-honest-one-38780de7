"""One-line popup entry for the make.fun bounty
"Restart Required to Update: The Honest One-Line Popup".

Writes exactly one brutally honest restart popup line to entry.txt
in the output directory. Standard library only; absolute paths only.
The line is a single popup message, 173 characters, about the update
that arrives mid-work and politely lists everything it is about to
destroy, then offers a four-minute stay of execution before it
restarts anyway.
"""

import os

POPUP = "Restart Required to Install Updates. Closing now: your 40 unsaved tabs, the 3-hour spreadsheet, and the password you never wrote down. [Restart Now] [Remind Me in 4 Minutes]"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(POPUP)


if __name__ == "__main__":
    main()
