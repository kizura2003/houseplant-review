"""Your Houseplant's One-Line Review of You (max 199 characters)."""

import os

LINE = (
    "Two stars: waters me like a guilty ex — three weeks of silence, then "
    "a flood, a rotated pot, and a speech about how much I have grown. I have not; I am leaning toward the neighbour's window."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
