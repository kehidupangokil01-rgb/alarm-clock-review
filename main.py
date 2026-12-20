#!/usr/bin/env python3
"""One-star alarm review, printed and saved as entry.txt."""

import os
from pathlib import Path

REVIEW = "★☆☆☆☆ Screams at 6:30 like I owe it $47.83, snoozes like a hostage negotiator, and by 6:41 my boss thinks I'm 'in traffic.'"


def publish() -> Path:
    assert len(REVIEW) <= 140, "one bleary breath, no more"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(REVIEW + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(REVIEW)
