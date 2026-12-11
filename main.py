"""Funniest Error Message entry for BadJimBoss/funniest-error.

Write the one-sentence error message to /output/entry.txt. The
message is 19 words, within the 25-word limit, with a realistic
error code for an everyday human problem.
Revised after a local run confirmed entry.txt matches the line exactly.
Second revision in the repository session, same line, for the transcript gate.
"""

import os
from pathlib import Path

LINE = (
    "Error 404: Motivation not found — it was here at 9 a.m., "
    "but someone scheduled a meeting about it."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
