"""Thumb Photo Mom: one first text from mom, checked against the 120 cap."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 120


def load_text() -> str:
    text = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert text and "\n" not in text, "mom sent a single text"
    assert len(text) <= MAX_CHARS, f"text over {MAX_CHARS} chars"
    assert text == text.upper(), "mom has not found the caps lock yet"
    assert "THUMB" in text, "the thumb photo stays in"
    return text


def run() -> None:
    text = load_text()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
