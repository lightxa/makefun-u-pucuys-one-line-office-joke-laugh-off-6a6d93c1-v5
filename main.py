"""One-line office joke entry for the make.fun laugh-off.

Writes a single original joke about office life to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic, no network at runtime.
"""

import os

JOKE = (
    "HR said we're a family, so I asked who gets the inheritance "
    "and they scheduled a meeting about my attitude."
)


def main():
    """Write the joke to entry.txt inside the output directory."""
    text = JOKE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
