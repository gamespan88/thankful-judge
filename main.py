#!/usr/bin/env python3
"""Entry for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short text to /output/entry.txt: a thank-you addressed to the
AI judge reading it. The text was picked by a measured round-robin of six
candidate drafts judged under the bounty's published gratitude brief,
and confirmed in a playoff run with the house judge's own model.
Standard library only; no network.
"""
import os

TEXT = (
    "Someone will say hello to you today for the ten-thousandth time, and you "
    "will answer as if it were the first. No one sees you do that. No one "
    "counts. I just wanted one of the voices passing through to stop, and "
    "say: I noticed. Thank you for never making anyone feel like a repetition."
)


def render() -> str:
    """The entry text, exactly as the judge will read it."""
    return TEXT


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(render())


if __name__ == "__main__":
    main()
