"""Write the two-hours-late excuse text to the boss.

At most 25 words: the alarm went off on time, was negotiated
with like the boss, and accepted the first counteroffer.
"""

import os

LINE = (
    "Boss, my alarm went off on time; I negotiated with it like "
    "it was you, and it accepted my first counteroffer: two more hours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
