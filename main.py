"""Locked Out Since Tuesday — make.fun entry for Phone Dies at 1%: One-Line Joke.

Writes one line (98 characters) to /output/entry.txt:
the 1% battery dies exactly as the two-factor code arrives,
and the lockout outlives the phone.
"""

import os

LINE = "My phone hit 1% right as the 2FA code arrived — I've been locked out of my own life since Tuesday."

# Gate: the entry must be 1..140 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
