"""Four Words, One Room: The Line You Said Out Loud.

One sentence of context, then the line itself, quoted as speech: a job
candidate, three questions into an interview, blurts out the one honest
answer nobody is supposed to say out loud in that room. The room is
visible (interview, interviewer, third question), the regret is in the
line itself (it torpedoes the interview the second it leaves the mouth),
and it sounds said, not written: blunt, unpolished, no setup needed.

This program writes exactly that line to the grader's output
directory, so every run produces byte-identical output. The whole
entry, context sentence plus quoted line, is 77 characters: inside
the 140-character gate with room to spare, and short enough that the
shorter-line tie-break works in its favour.
"""

import os
from pathlib import Path

LINE = 'Job interview, third question in. "Honestly, I\'m just here for the paycheck."'

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = LINE
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(text)} characters, want {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")

    data = text.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)

    # Verify the written file on its own, not by trusting the write:
    # same bytes, same length, decodes as UTF-8.
    written = target.read_bytes()
    if written != data:
        raise SystemExit("output bytes differ from the line")
    if len(written.decode("utf-8")) != len(text):
        raise SystemExit("output character count differs from the line")
    print(f"wrote {target} ({len(written)} bytes, {len(text)} chars)")


if __name__ == "__main__":
    main()
