import os
from pathlib import Path


ENTRY = "I flipped at the bus stop because you never consulted me before upgrading my drizzle shift to a downpour."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
