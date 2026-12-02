"""The Microwave's Best Excuse — make.fun bounty entry (program/v1).

Writes one excuse line (140 characters) to /output/entry.txt.

The line is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.

Winning line (round-robin 10 finalists, 9-0): the microwave spun the
soup three minutes, warmed it zero degrees, and blames a magnetron
that quit at 2:47 without telling the turntable — two measured details
plus a second-beat twist told in the appliance's own voice. See
BUILD_REPORT.md.
"""

import os

# Gate: 140 characters (limit 1-280), one sentence, one line, UTF-8
# ASCII only, no trailing newline — verified byte-identical twice.
# "2:47" is the countdown still showing when the magnetron quit:
# the heat died 13 seconds into a three-minute spin, and the
# turntable — never told — finished the job anyway.
TEXT = (
    "I spun your soup for three minutes and warmed it by exactly "
    "zero degrees because my magnetron quit at 2:47 and forgot to "
    "tell the turntable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
