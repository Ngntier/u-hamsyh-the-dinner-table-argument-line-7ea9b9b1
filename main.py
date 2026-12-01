"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Cutting your spaghetti is a confession you never learned to twirl, "
    "and the children's table kept a seat warm for you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
