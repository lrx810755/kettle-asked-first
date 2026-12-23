# Entry line: 159 characters, limit 160.
import os
from pathlib import Path

TEXT = (
    "3:07 p.m. — empty since your 9:14 coffee, I watched you refill "
    "the plant twice; please refill me too, because even the kettle "
    "has started asking if we're okay."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
