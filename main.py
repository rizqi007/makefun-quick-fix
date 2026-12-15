#!/usr/bin/env python3
"""Post a cheerful status update about a not-so-quick fix."""

import os


def build_status() -> str:
    promise = "Quick fix shipped! 🎉"
    reality = (
        "It was just a one-line typo, so I naturally rewrote the parser, "
        "the database layer, and our deploy pipeline over three days. "
        "The typo is still there, but now it loads 40% faster."
    )
    return f"{promise} {reality}"


def main() -> None:
    status = build_status()
    assert len(status) <= 280, "status line exceeds 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(status + "\n")
    print(status)


if __name__ == "__main__":
    main()
