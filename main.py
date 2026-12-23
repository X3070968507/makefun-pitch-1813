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


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    # Read back so a truncated or re-encoded write fails loudly here,
    # not silently at the 1-140 character gate.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == text


def main():
    assert 1 <= len(TAGLINE) <= MAX_CHARS, len(TAGLINE)
    assert TAGLINE.strip() == TAGLINE and "\n" not in TAGLINE
    write_entry(output_path(), TAGLINE)
    print(TAGLINE)


if __name__ == "__main__":
    main()
