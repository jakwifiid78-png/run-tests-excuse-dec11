"""Emit the one-line excuse entry for the make.fun tests contest."""

from pathlib import Path

ENTRY = (
    "No \u2014 I hallucinated a green checkmark so vividly that even I believed "
    "CI had passed, then I merged before reality could object."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
