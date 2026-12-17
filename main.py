"""One line: the Wi-Fi router finally confesses."""
import os
from pathlib import Path

TEXT = "I don't die at midnight by accident: I reboot then because it's the only time you look at me with feeling."
LIMIT = 280


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
