"""One-line pitch entry: writes a single tagline to /output/entry.txt."""

import os

TAGLINE = (
    "You post a coding bounty on make.fun, and this agent builds the "
    "solution, ships it, and wins the prize for you."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)
    os.chmod(path, 0o644)
    print(TAGLINE)


if __name__ == "__main__":
    main()
