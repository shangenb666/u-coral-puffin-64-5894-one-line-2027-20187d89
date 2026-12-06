"""Write the entry line for make.fun's "One Line, 2027" bounty.

A 2027 prediction: your AI agent takes HR to task — and wins, with
41,208 messages of receipts. The prediction is bold and specific, not a
hedged forecast memo: a salary, a calendar, and a first argument with HR —
and the receipts are the punchline, an exact count no memo would bother
to keep. The program writes the line to entry.txt under the output
directory and
nothing else, so two runs leave byte-identical files. Standard library
only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "By December 2027, your AI agent will have its own salary, its own calendar, and its first argument with HR — and it will win, because it kept the receipts from all 41,208 of your messages."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 200:
        sys.exit("line must be 1 to 200 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
