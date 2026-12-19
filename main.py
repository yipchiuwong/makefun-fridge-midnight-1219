"""Write the one-line entry for 'The Fridge at Midnight' to /output/entry.txt."""

from pathlib import Path

ENTRY = "At midnight I ease the fridge open like a safecracker to steal shredded cheese from an apartment I live in alone."
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1..280 characters, got {len(text)}")
    if len(text.encode("utf-8")) > 280 * 4:
        raise ValueError("entry exceeds the maximum UTF-8 byte length")


def main() -> None:
    validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back does not match the entry")
    print(f"wrote {len(written)} characters, {len(written.encode('utf-8'))} bytes to {OUTPUT}")


if __name__ == "__main__":
    main()
