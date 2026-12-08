"""make.fun one-liner entry: 'The GPS Has No Idea Where You Are'.

Writes a single line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os


LINE = "We've passed this same petrol station four times now, so I've saved it as 'Home'."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
