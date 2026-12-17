#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner entry program.

Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters, not
only white space. The task is a single line, at most 120 characters:
the funniest message a grandma would send. The draft keeps her
voice in three beats a real grandma text has. First the confession
that she joined Facebook only to spy on a cousin, which is exactly
why grandmas join Facebook. Then the escalation nobody asked for:
three widowers now want her casserole, so the surveillance mission
accidentally turned her into the most eligible woman in the church
directory. Then the sign-off that never changes no matter what
happened above it: eat more, love, Grandma. The casserole does the
double work here, it is both her love language and, apparently,
her dating profile. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "Honey, I joined Facebook to spy on your cousin, but now three "
    "widowers want my casserole. Eat more. Love, Grandma"
)
assert len(ENTRY) == 113, len(ENTRY)
assert 1 <= len(ENTRY) <= 120, len(ENTRY)
assert ENTRY.strip()
assert "\n" not in ENTRY
assert "http" not in ENTRY.lower()
assert ENTRY.startswith("Honey,")
assert ENTRY.endswith("Love, Grandma")
assert "casserole" in ENTRY
assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
