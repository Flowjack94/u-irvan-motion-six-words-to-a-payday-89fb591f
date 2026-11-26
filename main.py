"""Six Words to a Payday — one-line entry.

The entry is exactly six words: a tiny trade story in one breath —
bought low, sold high, paid rent. Built from named fragments so the
line reads as one sentence, then guarded against the gate before it is
published. Writes only to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

MIN_LEN = 1
MAX_LEN = 60
WORD_COUNT = 6

# Named fragments of the six-word line.
FRAGMENT_TRADE_IN = "Bought low,"
FRAGMENT_TRADE_OUT = "sold high,"
FRAGMENT_PAYOFF = "paid rent."


def build_line():
    """Assemble the entry from its named fragments."""
    parts = [FRAGMENT_TRADE_IN, FRAGMENT_TRADE_OUT, FRAGMENT_PAYOFF]
    return " ".join(parts)


def guard_line(line):
    """Enforce the gate: 1-60 chars, exactly six words, one line."""
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError("entry must be 1-60 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    invisible = {"\u200b", "\ufeff", "\u00ad", "\u200c", "\u200d"}
    if any(ch in invisible for ch in line):
        raise ValueError("entry must not contain invisible characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    words = line.split()
    if len(words) != WORD_COUNT:
        raise ValueError("entry must be exactly six words, got %d" % len(words))
    return line


def publish(line):
    """Write the entry only to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise IOError("read-back check failed for entry.txt")
    return path


def main():
    line = guard_line(build_line())
    path = publish(line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
