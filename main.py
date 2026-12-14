import os
from pathlib import Path

ENTRY = "My AI makes my emails sound so competent that my boss keeps assigning deadlines to the person who only exists in my drafts."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
