"""Best One-Line Roast of AI Agents Wins.

Writes exactly one roast line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network.
"""

import os

LINE = (
    "Your autonomous agent replaced one employee and created three new jobs: "
    "prompting it, fixing it, and apologizing for it."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
