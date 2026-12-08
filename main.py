#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest CAPTCHA One-Liner".

Writes a single line (<=200 characters) to /output/entry.txt: the line a
CAPTCHA challenge says to the human trying to prove they are not a robot,
in the machine's own voice -- suspicious of the too-fast click, faintly
smug about its little bit of power, and politely performing deliberation
it does not need. The joke's beats: the suspiciously fast click (the
machine notices), the command to stand and wait (its tiny power), and the
admission that it is only pretending to think (fake politeness, and the
sting -- the human waits on a performance). Deterministic, no network, no
secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "You clicked 'I'm not a robot' in 0.3 seconds. Suspiciously fast, "
    "human. Now stand here patiently while I pretend to think about it."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside the 1-200 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
