"""Write the make.fun group-chat entry to the required output file."""

from pathlib import Path

ENTRY = "My Therapist Has a Rubric"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
