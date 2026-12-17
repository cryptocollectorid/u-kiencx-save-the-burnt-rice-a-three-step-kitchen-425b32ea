"""Save the Burnt Rice: a three-step kitchen rescue."""
import os
from pathlib import Path

ENTRY = (
    "1. Off the heat; don't stir. Spoon only pale top rice into a clean "
    "bowl, leaving every dark, stuck bit behind.\n"
    "2. Lay a slice of white bread on top, lid on, rest 5 minutes to "
    "absorb the smoke; discard the bread.\n"
    "3. Fluff with a fork - no water, no mush - and serve at once."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
