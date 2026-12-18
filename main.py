#!/usr/bin/env python3
"""Write the meeting excuse to /output/entry.txt."""
import hashlib
import os

LINE = (
    "Sorry boss, my reminder popped up, I nodded like a colleague, "
    "and we both assumed the other would go."
)
EXPECTED_BYTES = 102
EXPECTED_SHA256 = "ad64f4c11919adf16d9d80395ee584bd14b4c77961b52b81f5d5231f9feb57dc"


def main():
    data = (LINE + "\n").encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert len(LINE.split()) <= 20
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
