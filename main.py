import os
from pathlib import Path

ENTRY = "2:12. I gave the snacks to Dad. He called me son. Sorry, Kevin."


def main():
    assert 1 <= len(ENTRY) <= 100, "Entry must contain 1 to 100 characters"
    assert ENTRY.splitlines() == [ENTRY], "Entry must contain no line breaks"
    assert len(ENTRY.split()) <= 15, "Entry must contain at most 15 words"

    path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    path.write_bytes(data)
    if path.read_bytes() != data:
        raise OSError(f"Written bytes differ from the entry at {path}")


if __name__ == "__main__":
    main()
