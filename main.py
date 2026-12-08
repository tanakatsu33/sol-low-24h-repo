from pathlib import Path

ENTRY = "$56.37 — SOL slid $62.20 to $58.64 with no real bounce; one more stop-hunt under that low lands in the thin $56 bid pocket."


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= 180:
        raise ValueError("Entry must contain 1–180 characters")
    # Reject trailing separators too: splitlines() alone can overlook them.
    if any(char in entry for char in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Entry must be a single line")
    if not entry.strip():
        raise ValueError("Entry must not be whitespace only")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
