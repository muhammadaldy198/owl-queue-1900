import os
import shutil
from pathlib import Path

# Owl barista contingency: sleepy owl, question-mark latte art,
# spilled cup, and a queue of woodland animals losing patience.
# Thumbnail-readable: owl, latte, angry queue, one glance,
# and the crooked foam art is the punchline, not perfection.
def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "cartoon.jpg"
    if not src.exists():
        raise FileNotFoundError("cartoon.jpg missing beside main.py")
    if src.stat().st_size > 1024 * 1024:
        raise ValueError("image must stay under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
