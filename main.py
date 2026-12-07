#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The 2027 Chaos Forecast Open — write one forecast line to /output/entry.txt."""
import os

LINE = (
    "By March 2027 eggs cost $14 a dozen in Ohio; the grocer chalks "
    "'ONE PER FAMILY' on the empty shelf, and nobody argues anymore."
)


def main() -> None:
    # The forecast: one concrete scene, one price, one sign on an empty shelf.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip() == text and "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
