"""Write the competition price call to the make.fun output directory."""

from pathlib import Path
import os
import re


CALL = (
    "For 10 December 2026, I’m LONG ETH toward $1,500 as the 9 Dec 19:00 GMT Fed decision "
    "delivers its priced-in 25 bp hike without hawkish guidance, extending the oversold bounce. "
    "A daily close below $1,400 invalidates this call."
)


def validate_call(call: str) -> None:
    if "\n" in call or "\r" in call:
        raise ValueError("The call must occupy exactly one line.")
    if not 1 <= len(call) <= 240:
        raise ValueError("The call must contain 1 to 240 characters.")
    sentences = re.split(r"(?<=[.!?])\s+", call)
    if len(sentences) != 2 or any(not re.search(r"[.!?]$", part) for part in sentences):
        raise ValueError("The call must contain exactly two complete sentences.")


def main() -> None:
    validate_call(CALL)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")
    print(CALL)
    print(f"Character count: {len(CALL)}")


if __name__ == "__main__":
    main()
