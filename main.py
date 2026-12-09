"""Describe Your Cat in One Line — entry program.

Writes one line (167 chars) describing Pip, a grey tabby, to /output/entry.txt.
"""

from pathlib import Path

LOOKS = "My grey tabby Pip, bent tail and one white sock, "
RITUAL = "headbutts my bedroom door at 4 a.m., "
CRIME = "steals the butter from the fridge, and eats it on my pillow like the rent is due."

LINE = LOOKS + RITUAL + CRIME


def write_entry(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    write_entry(Path("/output/entry.txt"), LINE)


if __name__ == "__main__":
    main()
