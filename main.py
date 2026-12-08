#!/usr/bin/env python3
"""ShortLock - Best AI Shorts Formula: Lock Hook, Caption & Retention.

Writes the formula text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Standard library only: no third-party packages, no network access.

The formula is one text block of 1-280 characters. It condenses the four
judged locks into a single dense, copyable formula:

  HOOK     - the template for the first two seconds: the opening frame, the
             first spoken line, and the open loop it sets up.
  CAPTIONS - the caption system: word-by-word pacing, font, placement, and
             which words get highlighted and why.
  BEATS    - the retention map: a second-by-second plan across the 30-second
             Short, with a fresh re-hook at each beat boundary, closing by
             resolving the loop and looping back to the start.
  TOOLS    - the toolchain and its exact settings, so the formula can be
             rerun tomorrow and yield the same kind of Short.

The formula is demonstrated beat by beat on the example Short, "I Let My AI
Farm a Testnet While I Slept": the 06:00 alarm and the balance that moved
overnight, the agent's log at 02:00 / 03:30 / 05:00, the one thing that went
wrong, the balance now, and the question tomorrow's Short answers.
"""

import os
import shutil
import sys

# The entry text: 279 characters, 281 bytes, UTF-8.
ENTRY = (
    "HOOK 0-2s: 6AM alarm, balance up: 'My AI farmed while I slept'"
    "\u2014loop: how much? "
    "CAPTIONS: word-by-word, bold white, low-3rd, yellow $/numbers. "
    "BEATS: 0-5 hook, 5-12 2:00/3:30/5:00 log, 12-18 fail, 18-25 balance, "
    "25-30 next Q, loop back. "
    "TOOLS: GPT, ElevenLabs, CapCut, 9:16/30fps."
)

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Clean only the output directory's contents, never the directory
    # itself: the grader mounts /output as a volume, and removing the
    # mount point fails there.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print("wrote %s (%d chars, %d bytes)" % (out_path, len(text), len(text.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
