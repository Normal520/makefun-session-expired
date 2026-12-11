#!/usr/bin/env python3
"""Write the 'your session has expired' notice, rewritten to hurt.

Why the line works, beat by beat:
- "one click before Submit" puts the expiry at the worst possible
  instant — not during the work, but at the exact moment it was
  about to count. The timing is the cruelty.
- "the 47-minute form" makes the loss concrete and measured: not
  "your progress" in the abstract, but three quarters of an hour
  of somebody's life, unsaved.
- "the CAPTCHA asking if you're human" adds the final indignity
  already endured — the user even proved they were a person.
- "We are not." is the turn: three flat words where the system
  drops the polite corporate voice and admits what the timing
  already suggested.
- "Please log in and prove it again" restores the saccharine
  notice-speak and closes the loop: the punishment for surviving
  all of it is doing all of it again.
"""

import os

LINE = (
    "Your session expired one click before Submit — after the "
    "47-minute form and the CAPTCHA asking if you're human. "
    "We are not. Please log in and prove it again."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
