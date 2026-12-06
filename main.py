#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Line, 2027": Chosen over an all-three-assets savings-account/museum line (quotable, but no concrete stake, so weaker on boldness) and an AI-agent/haiku-firing line (funniest image, but the prediction is buried in the joke, which the brief penalises): a dated $250,000 Bitcoin call is a specific, falsifiable stake, gold demoted to jewellery with a nostalgia premium is the wit twist, and the analyst line lands the punch in the final words.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT_BODY = "By December 2027 Bitcoin tops $250,000, gold becomes jewellery with a nostalgia premium, and AI does the analyst's job better than the analyst ever did."
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 200
LINES = 1


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if len(body.split("\n")) != LINES:
        raise ValueError("entry line count out of range")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
