"""One line about daily life with AI assistants (140 characters max)."""

import os

LINE = (
    "My AI assistant finishes my sentences, my emails, and lately my "
    "arguments. I've been cc'd on my own life."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
