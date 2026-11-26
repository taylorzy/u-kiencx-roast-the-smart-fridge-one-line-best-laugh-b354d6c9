from pathlib import Path


ENTRY = (
    b"My robot vacuum made me pick up the socks, move six chairs and untangle a cord, "
    b"then sent me a map of everywhere it supervised."
)


def write_entry(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY)


if __name__ == "__main__":
    write_entry(Path("/output/entry.txt"))
