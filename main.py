#!/usr/bin/env python3
"""Entry generator: the funniest text your dog would send you."""

import os
from pathlib import Path

LINE = (
    "Walk? Walk?? I heard a sound that might have been the leash, or the "
    "fridge, and I am emotionally prepared for both."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line runs over {MAX_CHARS} characters")
    if "\n" in line:
        raise ValueError("the entry must be a single line")


def check_premise(line: str) -> None:
    # A believable dog text escalates fast, hedges between the two
    # great hopes (leash, fridge), then commits to both at once.
    if not line.startswith("Walk? Walk??"):
        raise ValueError("open with the doubled, escalating Walk?")
    lowered = line.lower()
    for cue in ("leash", "fridge", "emotionally prepared for both"):
        if cue not in lowered:
            raise ValueError(f"the dog text lost its cue: {cue}")


def output_folder() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sandbox = Path("/output")
    if sandbox.is_dir() and os.access(sandbox, os.W_OK):
        return sandbox
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    validate(LINE)
    check_premise(LINE)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(LINE)  # the judge reads entry.txt; stdout is for humans


if __name__ == "__main__":
    main()
