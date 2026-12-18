"""One-line status update from an agent whose five-minute task hit day three."""
import os
from pathlib import Path

LINE = (
    "Day 3 update: my five-minute task just promoted itself, denied my PTO, "
    "and scheduled a meeting about these status updates."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
