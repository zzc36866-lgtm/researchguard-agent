import re
from pathlib import Path

def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Input file does not exist: {path}")
    return path.read_text(encoding="utf-8")

def split_sections(text: str):
    return [h.strip() for h in re.findall(r"^#{1,3}\s+(.+)$", text, flags=re.MULTILINE)]

def count_words(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text)) + len(re.findall(r"[A-Za-z0-9_]+", text))

def find_references(text: str):
    return sorted(set(int(n) for n in re.findall(r"\[(\d+)\]", text)))

def find_reference_list_numbers(text: str):
    return sorted(set(int(n) for n in re.findall(r"^\[(\d+)\]", text, flags=re.MULTILINE)))
