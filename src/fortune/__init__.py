import os
import random
import re
from pathlib import Path

DATFILES = (Path(__file__) / ".." / "datfiles").resolve()


def get_files():
    files = os.listdir(DATFILES)
    files.remove("LICENSE")
    return [DATFILES / file for file in files]


def fortune(filter=None):
    paths = get_files()
    fortunes = []

    for path in paths:
        if filter and isinstance(filter, str):
            if os.path.basename(path) != filter:
                continue
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = re.split(r"\r?\n%\r?\n", f.read())
            text = [fortune for fortune in text if fortune.strip("\n\r")]
            fortunes += text
    return random.choice(fortunes)
