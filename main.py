"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the in-quotes flag wherever it stands, except a
doubled double-quote inside quotes, which is one literal quote and leaves
the flag on. A comma counts as a field boundary only while the flag is
off, and the field count is one more than the boundary commas.

Equivalence used here: every doubled pair contributes two quote
characters and no toggle, every other quote contributes one of each, so
the flag at any point is exactly the parity of the quote characters
before it. Splitting a line at its quotes therefore alternates
outside/inside segments, and only commas in the outside (even-indexed)
segments are boundaries.

Work is done on raw bytes: the only meaningful bytes are quote (0x22),
comma (0x2C) and LF (0x0A), none of which can occur inside a multi-byte
UTF-8 sequence, so every other character (BOM, NUL, separators, other
scripts' commas and quotes) is inert by construction. Lines end at LF
and nowhere else.
"""

import os

# Pre-rendered counts for the common small cases.
_RENDERED = [str(i).encode() for i in range(1024)]


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; it does not start another.
        lines.pop()
    rendered = _RENDERED
    out = []
    append = out.append
    for line in lines:
        if b'"' not in line:
            count = line.count(b",") + 1
        else:
            count = 1
            for segment in line.split(b'"')[::2]:
                count += segment.count(b",")
        append(rendered[count] if count < 1024 else str(count).encode())
    return b"\n".join(out) + b"\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
