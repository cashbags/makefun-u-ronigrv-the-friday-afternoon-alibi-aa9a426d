"""The Friday Afternoon Alibi — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
Verified: two local runs write byte-identical entry.txt, sha256
fc826a329a45a44374b5a7af6234cf3102e011efaff2088e5df7fd2709006796 (114 bytes).
"""

import os

LINE = "I took a snapshot of the error at 4:56 so we can admire it on Monday. It is 2 GB. It is the only copy of anything."

# The gate allows 1-160 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 160, "entry line outside the 1-160 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
