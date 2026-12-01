"""make.fun contest entry: "The One-Liner Room: Funniest Programmer Joke".

When run, this program writes the entry's one-line joke into
/output/entry.txt, creating the /output directory if needed.
Only the Python 3 standard library is used.
"""

import os

JOKE = "Why do programmers prefer dark mode? Because light attracts bugs."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()
