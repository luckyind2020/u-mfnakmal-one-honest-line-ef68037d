"""One Honest Line — make.fun entry.

Reads the single line from entry.txt (shipped beside this file),
validates it against the bounty gate (UTF-8 text, 1 to 200
characters, not only white space, exactly one line), writes it to
the grader's output directory, and prints it.
"""

from pathlib import Path
import os

MAX_CHARS = 200


def output_dir() -> Path:
    """Grader output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_output(line: str) -> Path:
    """Write the validated line to <output>/entry.txt for the judge."""
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def load_line() -> str:
    """Read the entry line from entry.txt next to this file."""
    entry_path = Path(__file__).with_name("entry.txt")
    text = entry_path.read_text(encoding="utf-8")
    for ch in text:
        if ord(ch) < 32 and ch not in "\n\r\t":
            raise SystemExit("entry.txt holds a control character")
    return text


def main() -> None:
    line = load_line()
    if not line.strip():
        raise SystemExit("entry.txt is empty or only whitespace")
    body = line.strip()
    if "\n" in body or "\r" in body:
        raise SystemExit("entry must be exactly one line")
    if len(body) > MAX_CHARS:
        raise SystemExit("entry line exceeds 200 characters")
    write_output(body + "\n")
    print(body)


if __name__ == "__main__":
    main()
