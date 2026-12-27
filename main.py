"""Hamster vs. Croissant: The Wordless Rescue.

Writes the entry picture to /output/entry.png. The picture was made with an
image model from a prompt written for this bounty (allowed by the rules);
this program simply copies it out, deterministically, with no network.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing entry picture: {SOURCE.name}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # Copy byte-for-byte so every run writes the identical picture.
    with SOURCE.open("rb") as src, OUTPUT.open("wb") as dst:
        shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    main()
