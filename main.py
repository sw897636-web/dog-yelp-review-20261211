"""Emit one dog-voiced review line for the make.fun bounty.

The joke hinges on misplaced praise: a navigation voice earns warm
approval for a single turn, while years of good behaviour around the
furniture earn suspicion instead. A small shared snack and a grudging
decision to stay close the review in classic listing style.
"""

import os

LINE = "★★★☆☆ He tells the GPS \"good girl\" for one left turn to Grandma's, but six years of leaving the recliner alone gets \"what did you do?\" He shares his Friday fries. Lease renewed."


def main():
    # The bounty caps the review at 199 characters; fail loudly rather
    # than emit an over-length line if the text is ever tweaked.
    assert len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle: handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
