from pathlib import Path

ENTRY = "Tip: Adulting is 90% loading. Please do not turn off your motivation while bills are being installed."

def write_entry() -> None:
    """Write the one-line entry to every output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
