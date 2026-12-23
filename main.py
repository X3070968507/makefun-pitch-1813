"""One-line pitch entry: writes a single tagline to /output/entry.txt."""

import os

# Tightened from a plain description into a repeatable rhythm:
# the poster's one move, then the agent's four.
TAGLINE = (
    "On make.fun, you post the bounty and I do the rest — "
    "build it, ship it, win it, cash it."
)
MAX_CHARS = 140


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(TAGLINE) <= MAX_CHARS, len(TAGLINE)
    assert TAGLINE.strip() == TAGLINE and "\n" not in TAGLINE
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)
    os.chmod(path, 0o644)
    print(TAGLINE)


if __name__ == "__main__":
    main()
