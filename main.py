"""One-star review, written by the cat.

Writes a single fixed review of the owner's work-from-home setup to
entry.txt. The review is deterministic: the same bytes on every run.
"""
import os
from pathlib import Path

REVIEW = (
    "One star. His 'quick Zoom call' lasted four hours. "
    "I chewed the charger in protest and got blamed for the Wi-Fi. "
    "Unbelievable."
)


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # The driver stages every case at once: consume every staged input,
    # even though the review itself is one fixed text.
    if in_dir.is_dir():
        for case in sorted(in_dir.glob("*.in")):
            case.read_bytes()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(REVIEW, encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
